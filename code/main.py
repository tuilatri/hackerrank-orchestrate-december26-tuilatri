"""HackerRank Orchestrate Dec-26 agent.

Phase 1 (this file so far): deterministic evidence loaders + metric engine.
Phase 2 adds the solver/writer; Phase 3 adds the LLM agent layer on top of
the evidence packets produced here. Entry point for the scored run will be
`python code/main.py` writing repo-root output.csv (Phase 2).

Semantics derived from the 37 worked samples (see docs/ai-context/):
- Evidence is usable only when reported_on <= case as_of.
- Multiple snapshots per (delivery, event/metric): the LATEST reported_on
  <= as_of wins (later rows state they replace the cumulative snapshot).
- A latest row with count/numerator NULL is pending (settles_on in future);
  the settled row only appears at/after settles_on. Pending -> JSON null,
  measured zero -> 0. Never conflate.
"""

from __future__ import annotations

import argparse
import csv
import json
import sqlite3
import sys
from pathlib import Path

import agent_layer
import writer

ROOT = Path(__file__).resolve().parent.parent
DATASET = ROOT / "dataset"


def connect(db_name: str) -> sqlite3.Connection:
    con = sqlite3.connect(f"file:{DATASET / db_name}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def load_requests(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def latest_row(con, table, order_col, delivery_id, key_col, key_value, as_of):
    return con.execute(
        f"SELECT * FROM {table} WHERE delivery_id=? AND {key_col}=?"
        f" AND reported_on<=? ORDER BY reported_on DESC, {order_col} DESC LIMIT 1",
        (delivery_id, key_value, as_of),
    ).fetchone()


def outcome_state(con, delivery_id, event, as_of):
    """Return (status, count|None, row|None) for one delivery+event at cutoff."""
    row = latest_row(con, "outcome_reports", "report_id", delivery_id, "event", event, as_of)
    if row is None:
        return "unavailable", None, None
    if row["count"] is None:
        return "pending", None, row
    return "confirmed", int(row["count"]), row


def secondary_state(con, delivery_id, metric, as_of):
    """Return (status, numerator|None, denominator|None, row|None)."""
    row = latest_row(con, "secondary_reports", "report_id", delivery_id, "metric", metric, as_of)
    if row is None:
        return "unavailable", None, None, None
    if row["numerator"] is None:
        return "pending", None, row["denominator"], row
    if not row["denominator"]:
        return "unavailable", None, row["denominator"], row
    return "confirmed", int(row["numerator"]), int(row["denominator"]), row


def _pool(states):
    """states: list of status strings -> pooled status per Phase-1 v1 rules."""
    if all(s == "confirmed" for s in states):
        return "confirmed"
    if any(s == "pending" for s in states):
        return "pending"
    return "unavailable"


def _f(value):
    return float(value) if value not in (None, "") else None


def compute_case_metrics(case: dict, cons: dict, eligible_only: bool = True) -> list[dict]:
    """Per-(scope, ad) primary/secondary metrics at the case as_of cutoff.

    eligible_only=True matches the worked samples exactly: decision_metrics
    entries exist only for scopes with eligible=1 (verified 37/37 cases).
    """
    as_of = case["as_of"]
    event = case["success_event"]
    objective = case["objective"]
    sec_metric = case["secondary_metric"]
    sec_op = case["secondary_operator"]
    sec_limit = _f(case["secondary_limit_pct"])
    unit_value = _f(case["outcome_value_usd"])
    incentive = _f(case["incentive_cost_usd"]) or 0.0

    scope_sql = "SELECT * FROM case_scopes WHERE case_id=?"
    if eligible_only:
        scope_sql += " AND eligible=1"
    scopes = cons["scopes"].execute(scope_sql + " ORDER BY scope_id", (case["case_id"],)).fetchall()

    results = []
    for scope in scopes:
        deliveries = cons["delivery"].execute(
            "SELECT * FROM delivery_report WHERE scope_id=? ORDER BY delivery_id",
            (scope["scope_id"],),
        ).fetchall()
        by_ad: dict[str, list] = {}
        for d in deliveries:
            by_ad.setdefault(d["ad_id"], []).append(d)
        for ad_id in sorted(by_ad):
            ds = by_ad[ad_id]
            spend = sum(float(d["spend_usd"]) for d in ds)

            oc_states, oc_rows = [], []
            evidence = []
            for d in ds:
                st, cnt, row = outcome_state(cons["outcomes"], d["delivery_id"], event, as_of)
                oc_states.append(st)
                oc_rows.append((cnt, row))
                if row is not None:
                    evidence.append((row["report_id"], "outcome"))
            oc_status = _pool(oc_states)
            outcomes = None
            if oc_status == "confirmed":
                outcomes = sum(cnt for cnt, _ in oc_rows)

            if objective == "cost_per_outcome":
                p_name, p_unit = "cost_per_outcome", "USD"
                if oc_status == "confirmed" and outcomes:
                    p_value = round(spend / outcomes, 2)
                    p_status = "confirmed"
                elif oc_status == "confirmed":
                    p_value, p_status = None, "unavailable"
                else:
                    p_value, p_status = None, oc_status
            elif objective == "max_confirmed_outcomes":
                p_name, p_unit = "max_confirmed_outcomes", "count"
                p_value, p_status = outcomes, oc_status
            elif objective == "net_value":
                p_name, p_unit = "net_value", "USD"
                if oc_status == "confirmed" and unit_value is not None:
                    p_value = round(outcomes * (unit_value - incentive) - spend, 2)
                    p_status = "confirmed"
                elif oc_status == "confirmed":
                    p_value, p_status = None, "unavailable"
                else:
                    p_value, p_status = None, oc_status
            else:  # pragma: no cover - unknown objective in kickoff data
                p_name, p_unit, p_value, p_status = objective, None, None, "unavailable"

            sec_states, nums, dens = [], 0, 0
            for d in ds:
                st, num, den, _row = secondary_state(
                    cons["secondary"], d["delivery_id"], sec_metric, as_of
                )
                sec_states.append(st)
                if _row is not None:
                    evidence.append((_row["report_id"], "secondary"))
                if st == "confirmed":
                    nums += num
                    dens += den
            sec_status = _pool(sec_states)
            if sec_status == "confirmed" and dens:
                sec_value = round(100.0 * nums / dens, 2)
                if sec_op == "<=":
                    meets = sec_value <= sec_limit
                elif sec_op == ">=":
                    meets = sec_value >= sec_limit
                else:
                    meets = None
            else:
                sec_value, meets = None, None
                if sec_status == "confirmed":
                    sec_status = "unavailable"

            entry = {
                "ad_variant_id": ad_id,
                "scope": {"scope_id": scope["scope_id"]},
                "primary": {"name": p_name, "value": p_value, "unit": p_unit, "status": p_status},
                "secondary": {
                    "name": sec_metric,
                    "value": sec_value,
                    "unit": "percent",
                    "status": sec_status,
                    "operator": sec_op,
                    "limit": sec_limit,
                    "meets_limit": meets,
                },
            }
            if objective == "net_value":
                entry["spend_usd"] = spend
                entry["qualifying_outcomes"] = outcomes
            entry["_evidence"] = list(dict.fromkeys(evidence))
            entry["_scope_evidence"] = scope["scope_id"]
            results.append(entry)
    return results


def get_cons() -> dict:
    return {
        "scopes": connect("case_scopes.sqlite"),
        "delivery": connect("delivery_report.sqlite"),
        "outcomes": connect("outcome_reports.sqlite"),
        "secondary": connect("secondary_reports.sqlite"),
        "limits": connect("ad_limits.sqlite"),
    }


def _ad_cap(con, scope_id, ad_id, as_of):
    row = con.execute(
        "SELECT max_spend_usd, limit_id FROM ad_limits WHERE scope_id=? AND ad_id=?"
        " AND effective_on<=? ORDER BY effective_on DESC, limit_id DESC LIMIT 1",
        (scope_id, ad_id, as_of),
    ).fetchone()
    return (float(row[0]), row[1]) if row else (None, None)


def _amount(value):
    value = round(float(value), 2)
    return int(value) if value == int(value) else value


def solve_case(case: dict, metrics: list[dict], cons: dict) -> dict:
    """Phase 2 greedy solver over Phase 1 metrics.

    Fundable = primary confirmed AND secondary confirmed AND meets_limit.
    Rank by primary (cost asc; net_value/max_confirmed desc), then fill each
    candidate up to min(scope cap, effective ad cap, remaining budget).
    Unsupported remainder stays unallocated.
    """
    budget = float(case["budget_usd"])
    as_of = case["as_of"]
    objective = case["objective"]
    scope_caps = {
        r["scope_id"]: (float(r["max_spend_usd"]) if r["max_spend_usd"] is not None else None)
        for r in cons["scopes"].execute(
            "SELECT scope_id, max_spend_usd FROM case_scopes WHERE case_id=?", (case["case_id"],)
        ).fetchall()
    }

    def rank_key(m):
        v = m["primary"]["value"]
        if objective == "cost_per_outcome":
            return (v, m["ad_variant_id"], m["scope"]["scope_id"])
        if objective == "net_value":
            # Rank by net contribution per observed spend dollar (ROI greedy);
            # validated against case_12 where total-net ranking picks wrong order.
            spend = m.get("spend_usd") or 0
            return (-(v / spend) if spend else float("-inf"), m["ad_variant_id"], m["scope"]["scope_id"])
        return (-v, m["ad_variant_id"], m["scope"]["scope_id"])

    candidates = [
        m for m in metrics
        if m["primary"]["status"] == "confirmed"
        and m["primary"]["value"] is not None
        and m["secondary"]["status"] == "confirmed"
        and m["secondary"]["meets_limit"] is True
    ]
    candidates.sort(key=rank_key)

    allocations, remaining = [], budget
    scope_left = dict(scope_caps)  # scope cap is SHARED across ads in the scope
    for m in candidates:
        if remaining <= 0:
            break
        scope_id = m["scope"]["scope_id"]
        caps = [remaining]
        if scope_left.get(scope_id) is not None:
            caps.append(scope_left[scope_id])
        ad_cap, _limit_id = _ad_cap(cons["limits"], scope_id, m["ad_variant_id"], as_of)
        if ad_cap is not None:
            caps.append(ad_cap)
        amount = min(caps)
        if amount <= 0:
            continue
        allocations.append({
            "ad_variant_id": m["ad_variant_id"],
            "scope": {"scope_id": scope_id},
            "allocation_usd": _amount(amount),
        })
        remaining = round(remaining - amount, 2)
        if scope_left.get(scope_id) is not None:
            scope_left[scope_id] = round(scope_left[scope_id] - amount, 2)
    return {"allocations": allocations, "unallocated_budget_usd": _amount(remaining)}


def validate_sample_allocations() -> int:
    """Compare solver allocations vs the 37 worked sample allocations."""
    reqs = {r["case_id"]: r for r in load_requests(DATASET / "sample_marketing_requests.csv")}
    expected = {}
    for row in load_requests(DATASET / "sample_output.csv"):
        expected[row["case_id"]] = (
            json.loads(row["allocations_json"]),
            float(row["unallocated_budget_usd"]),
        )
    cons = get_cons()
    exact = 0
    diffs = []
    try:
        for case_id in sorted(reqs):
            case = reqs[case_id]
            got = solve_case(case, compute_case_metrics(case, cons), cons)
            exp_allocs, exp_unalloc = expected[case_id]
            got_key = sorted(
                (a["ad_variant_id"], a["scope"]["scope_id"], float(a["allocation_usd"]))
                for a in got["allocations"]
            )
            exp_key = sorted(
                (a["ad_variant_id"], a["scope"]["scope_id"], float(a["allocation_usd"]))
                for a in exp_allocs
            )
            if got_key == exp_key and float(got["unallocated_budget_usd"]) == exp_unalloc:
                exact += 1
            else:
                diffs.append(
                    f"{case_id} obj={case['objective']} got={got_key} unalloc={got['unallocated_budget_usd']}"
                    f" exp={exp_key} unalloc={exp_unalloc}"
                )
    finally:
        _close(cons)
    print(f"cases=37 exact_allocations={exact} diff_cases={len(diffs)}")
    for d in diffs:
        print("DIFF", d)
    return 0 if exact == 37 else 1


def _close(cons):
    for con in cons.values():
        con.close()


def _close_enough(a, b) -> bool:
    if a is None or b is None:
        return a is b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(float(a) - float(b)) < 0.011
    return a == b


def build_row(case: dict, metrics: list[dict], solved: dict, narrative: dict | None = None) -> dict:
    """One output.csv row; narrative (Phase 3 LLM, verified) overrides skeleton fields."""
    decision_metrics = [
        {k: v for k, v in m.items() if not k.startswith("_")} for m in metrics
    ]
    refs, seen = [], set()
    for m in metrics:
        for source_id, kind in m.get("_evidence", []):
            if source_id in seen:
                continue
            seen.add(source_id)
            refs.append({
                "source_id": source_id,
                "detail": f"{kind} report supporting {m['ad_variant_id']} in {m['_scope_evidence']}",
            })
        sid = m["_scope_evidence"]
        if sid not in seen:
            seen.add(sid)
            refs.append({"source_id": sid, "detail": f"eligible scope {sid} for case {case['case_id']}"})
    if narrative:
        for extra in narrative.get("extra_refs") or []:
            if extra["source_id"] not in seen:
                seen.add(extra["source_id"])
                refs.append(extra)
    n = len(solved["allocations"])
    rationale = (
        f"Fund {n} placement(s) ranked by {case['objective']} among eligible scopes whose "
        f"primary and secondary metrics are confirmed at {case['as_of']} and pass the "
        f"{case['secondary_operator']} {case['secondary_limit_pct']} secondary limit, within "
        f"scope and ad caps; ${solved['unallocated_budget_usd']} remains unallocated."
    )
    if narrative and narrative.get("rationale"):
        rationale = narrative["rationale"]
    return {
        "case_id": case["case_id"],
        "allocations_json": solved["allocations"],
        "unallocated_budget_usd": solved["unallocated_budget_usd"],
        "decision_metrics_json": decision_metrics,
        "creative_recommendations_json": (narrative or {}).get("creative_recommendations") or [],
        "comparisons_json": (narrative or {}).get("comparisons") or [],
        "evidence_refs_json": refs,
        "rationale": rationale,
    }


def validate_sample_rows() -> int:
    """Build full sample rows; check allocations/unallocated/metrics round-trip."""
    reqs = {r["case_id"]: r for r in load_requests(DATASET / "sample_marketing_requests.csv")}
    expected = {}
    for row in load_requests(DATASET / "sample_output.csv"):
        expected[row["case_id"]] = row
    cons = get_cons()
    exact = 0
    diffs = []
    try:
        for case_id in sorted(reqs):
            case = reqs[case_id]
            metrics = compute_case_metrics(case, cons)
            built = build_row(case, metrics, solve_case(case, metrics, cons))
            exp = expected[case_id]
            def _key(allocs):
                return sorted(
                    (a["ad_variant_id"], a["scope"]["scope_id"], float(a["allocation_usd"]))
                    for a in allocs
                )

            ok = (
                _key(built["allocations_json"]) == _key(json.loads(exp["allocations_json"]))
                and float(built["unallocated_budget_usd"]) == float(exp["unallocated_budget_usd"])
                and len(built["decision_metrics_json"]) == len(json.loads(exp["decision_metrics_json"]))
            )
            if ok:
                exact += 1
            else:
                diffs.append(f"{case_id}: row mismatch")
    finally:
        _close(cons)
    print(f"cases=37 exact_rows(alloc+unalloc+metrics-count)={exact} diff_cases={len(diffs)}")
    for d in diffs:
        print("DIFF", d)
    return 0 if exact == 37 else 1


def validate_samples() -> int:
    """Compare computed metrics vs the 37 worked sample outputs."""
    reqs = {r["case_id"]: r for r in load_requests(DATASET / "sample_marketing_requests.csv")}
    expected = {}
    for row in load_requests(DATASET / "sample_output.csv"):
        expected[row["case_id"]] = {
            (m["ad_variant_id"], m["scope"]["scope_id"]): m
            for m in json.loads(row["decision_metrics_json"])
        }
    cons = get_cons()
    total = matched = p_ok = s_ok = 0
    diffs = []
    try:
        for case_id in sorted(reqs):
            got = {
                (m["ad_variant_id"], m["scope"]["scope_id"]): m
                for m in compute_case_metrics(reqs[case_id], cons)
            }
            exp = expected[case_id]
            for key in sorted(set(got) | set(exp)):
                total += 1
                if key not in got or key not in exp:
                    diffs.append(f"{case_id} {key}: presence got={key in got} exp={key in exp}")
                    continue
                matched += 1
                g, e = got[key], exp[key]
                if (
                    _close_enough(g["primary"]["value"], e["primary"].get("value"))
                    and g["primary"]["status"] == e["primary"].get("status")
                    and g["primary"]["name"] == e["primary"].get("name")
                ):
                    p_ok += 1
                else:
                    diffs.append(
                        f"{case_id} {key} PRIMARY got={g['primary']} exp={e['primary']}"
                    )
                gs, es = g["secondary"], e["secondary"]
                if (
                    _close_enough(gs["value"], es.get("value"))
                    and gs["status"] == es.get("status")
                    and gs["meets_limit"] == es.get("meets_limit")
                    and gs["name"] == es.get("name")
                ):
                    s_ok += 1
                else:
                    diffs.append(f"{case_id} {key} SECONDARY got={gs} exp={es}")
    finally:
        _close(cons)
    print(f"entries={total} both-present={matched} primary_ok={p_ok} secondary_ok={s_ok}")
    for d in diffs[:40]:
        print("DIFF", d)
    if len(diffs) > 40:
        print(f"... and {len(diffs) - 40} more diffs")
    return 0 if matched and p_ok == matched and s_ok == matched else 1


def _apply_net_units(metrics: list[dict], units: dict, incentive: float) -> int:
    applied = 0
    for m in metrics:
        if m["primary"]["name"] != "net_value":
            continue
        unit = units.get(m["ad_variant_id"])
        outcomes = m.get("qualifying_outcomes")
        spend = m.get("spend_usd")
        if unit is None or outcomes is None or spend is None:
            continue
        m["primary"] = {
            "name": "net_value",
            "value": round(outcomes * (unit - incentive) - spend, 2),
            "unit": "USD",
            "status": "confirmed",
        }
        applied += 1
    return applied


def run_case(case: dict, cons: dict, client=None, use_llm: bool = True):
    """Full per-case pipeline: metrics -> (optional net extraction) -> solver -> narrative -> row."""
    metrics = compute_case_metrics(case, cons)
    extracted: dict = {}
    calls0 = tokens0 = 0
    if client is not None:
        calls0, tokens0 = client.calls, client.tokens_in + client.tokens_out
    fallback = False
    if use_llm and client is not None and case["objective"] == "net_value" and not case.get("outcome_value_usd"):
        try:
            extracted = agent_layer.extract_net_unit(client, case)
            incentive = float(case["incentive_cost_usd"]) if case.get("incentive_cost_usd") else 0.0
            _apply_net_units(metrics, extracted, incentive)
        except Exception:
            extracted = {}
    solved = solve_case(case, metrics, cons)
    narrative = None
    if use_llm and client is not None:
        try:
            packet = agent_layer.build_packet(case, metrics, solved, cons)
            narrative = agent_layer.enrich_case(client, case, packet)
        except Exception:
            narrative = None
            fallback = True
    row = build_row(case, metrics, solved, narrative)
    trace = {
        "case_id": case["case_id"],
        "row": row,
        "fallback": fallback,
        "extracted_units": extracted,
        "model": client.model if client is not None else None,
        "calls_delta": (client.calls - calls0) if client is not None else 0,
        "tokens_delta": ((client.tokens_in + client.tokens_out) - tokens0) if client is not None else 0,
    }
    return row, trace


def validate_sample_e2e() -> int:
    reqs = {r["case_id"]: r for r in load_requests(DATASET / "sample_marketing_requests.csv")}
    expected = {}
    for row in load_requests(DATASET / "sample_output.csv"):
        expected[row["case_id"]] = row
    client = agent_layer.LLMClient(agent_layer.load_env())
    cons = get_cons()
    alloc_exact = 0
    narrative_diffs = []
    fallbacks = 0
    try:
        for case_id in sorted(reqs):
            row, trace = run_case(reqs[case_id], cons, client, use_llm=True)
            agent_layer.write_trace(case_id, trace, subdir="sample")
            fallbacks += int(trace["fallback"])
            exp = expected[case_id]

            def _key(allocs):
                return sorted(
                    (a["ad_variant_id"], a["scope"]["scope_id"], float(a["allocation_usd"]))
                    for a in allocs
                )

            if _key(row["allocations_json"]) == _key(json.loads(exp["allocations_json"])) and float(
                row["unallocated_budget_usd"]
            ) == float(exp["unallocated_budget_usd"]):
                alloc_exact += 1
            exp_creative = bool(json.loads(exp["creative_recommendations_json"]))
            exp_comp = bool(json.loads(exp["comparisons_json"]))
            got_creative = bool(row["creative_recommendations_json"])
            got_comp = bool(row["comparisons_json"])
            if (exp_creative, exp_comp) != (got_creative, got_comp):
                narrative_diffs.append(
                    f"{case_id}: creative exp={exp_creative} got={got_creative}; comparisons exp={exp_comp} got={got_comp}"
                )
    finally:
        _close(cons)
    print(f"cases=37 alloc_exact={alloc_exact} fallbacks={fallbacks} "
          f"calls={client.calls} tokens_in={client.tokens_in} tokens_out={client.tokens_out}")
    for d in narrative_diffs:
        print("NARRATIVE_DIFF", d)
    return 0 if alloc_exact == 37 else 1


def run_scored(limit: int | None = None) -> int:
    cases = load_requests(DATASET / "marketing_requests.csv")
    if limit:
        cases = cases[:limit]
    client = agent_layer.LLMClient(agent_layer.load_env())
    cons = get_cons()
    rows, resumed, fallbacks = [], 0, 0
    traces_dir = agent_layer.TRACES
    try:
        for i, case in enumerate(cases, 1):
            trace_path = traces_dir / f"{case['case_id']}.json"
            if trace_path.exists():
                traced = json.loads(trace_path.read_text(encoding="utf-8"))
                if "row" in traced:
                    rows.append(traced["row"])
                    resumed += 1
                    continue
            row, trace = run_case(case, cons, client, use_llm=True)
            agent_layer.write_trace(case["case_id"], trace)
            fallbacks += int(trace["fallback"])
            rows.append(row)
            if i % 25 == 0:
                print(f"progress {i}/{len(cases)} calls={client.calls} "
                      f"tokens={client.tokens_in + client.tokens_out} fallbacks={fallbacks}", flush=True)
    finally:
        _close(cons)
    out = ROOT / "output.csv"
    writer.write_rows(rows, out)
    print(f"wrote {out} rows={len(rows)} resumed={resumed} fallbacks={fallbacks} "
          f"calls={client.calls} tokens_in={client.tokens_in} tokens_out={client.tokens_out}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Orchestrate Dec-26 agent (Phase 1: metrics core)")
    parser.add_argument("--sample-metrics", action="store_true",
                        help="validate computed metrics against the 37 worked samples")
    parser.add_argument("--sample-alloc", action="store_true",
                        help="validate solver allocations against the 37 worked samples")
    parser.add_argument("--sample-rows", action="store_true",
                        help="build full sample rows and validate alloc/unalloc/metrics")
    parser.add_argument("--smoke-llm", action="store_true",
                        help="P3-0: single tiny NVIDIA call to verify key/model/usage")
    parser.add_argument("--sample-e2e", action="store_true",
                        help="Phase 3: 37 samples through packet+LLM+verifier (allocs must stay exact)")
    parser.add_argument("--run", action="store_true",
                        help="Phase 3: scored run over marketing_requests.csv -> root output.csv (resumable)")
    parser.add_argument("--limit", type=int, default=None,
                        help="with --run: only first N scored cases")
    args = parser.parse_args(argv)
    if args.sample_metrics:
        return validate_samples()
    if args.sample_alloc:
        return validate_sample_allocations()
    if args.sample_rows:
        return validate_sample_rows()
    if args.smoke_llm:
        client = agent_layer.LLMClient(agent_layer.load_env())
        print(json.dumps(client.smoke(), ensure_ascii=False))
        return 0
    if args.sample_e2e:
        return validate_sample_e2e()
    if args.run:
        return run_scored(limit=args.limit)
    print("Phase 3 ready: --sample-metrics/--sample-alloc/--sample-rows/--smoke-llm/--sample-e2e/--run.",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
