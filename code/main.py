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
import re
import sqlite3
import sys
from pathlib import Path

import agent_layer
import constraints
import test_feasibility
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
                    if cnt is None:
                        detail = f"{event}: pending (settles {row['settles_on']}), spend ${d['spend_usd']} in {scope['scope_id']}"
                    else:
                        detail = f"{event}: {cnt} qualifying outcomes reported {row['reported_on']} (spend ${d['spend_usd']} in {scope['scope_id']})"
                    evidence.append((row["report_id"], "outcome", detail))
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
                    if num is None:
                        sdetail = f"{sec_metric}: pending (settles {_row['settles_on']}) in {scope['scope_id']}"
                    elif den:
                        sdetail = f"{sec_metric}: {num}/{den} = {100.0 * num / den:.2f}% window {_row['window_days']}d reported {_row['reported_on']}"
                    else:
                        sdetail = f"{sec_metric}: unavailable denominator in {scope['scope_id']}"
                    evidence.append((_row["report_id"], "secondary", sdetail))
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
            entry["_scope_detail"] = (
                f"eligible scope {scope['scope_id']} ({scope['region']}, {scope['audience']}, "
                f"cap ${scope['max_spend_usd']})"
            )[:220]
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


def placement_required_ad(case: dict, metrics: list[dict]):
    """Ad id whose copy/media matches 'Placement approval requires ... to use X', else None."""
    req = constraints.parse_placement_requirement(case.get("question"))
    if not req:
        return None
    ad_ids = sorted({m["ad_variant_id"] for m in metrics})
    best, _scores = constraints.match_placement_ads(req, ad_ids)
    return best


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

    # Family-B reservation projection: at most one full-budget booking, only if positive.
    projected = [m for m in metrics if m["primary"]["status"] == "projected"]
    if projected:
        passers = [
            m for m in projected
            if m["primary"]["value"] is not None and m["primary"]["value"] > 0
            and m["secondary"]["status"] == "confirmed"
            and m["secondary"]["meets_limit"] is True
        ]
        if not passers:
            return {"allocations": [], "unallocated_budget_usd": _amount(budget)}
        best = sorted(passers, key=lambda m: (-m["primary"]["value"], m["ad_variant_id"], m["scope"]["scope_id"]))[0]
        amount = min(float(best.get("_reservation_usd") or budget), budget)
        return {
            "allocations": [{
                "ad_variant_id": best["ad_variant_id"],
                "scope": {"scope_id": best["scope"]["scope_id"]},
                "allocation_usd": _amount(amount),
            }],
            "unallocated_budget_usd": _amount(round(budget - amount, 2)),
        }

    candidates = [
        m for m in metrics
        if m["primary"]["status"] == "confirmed"
        and m["primary"]["value"] is not None
        and m["secondary"]["status"] == "confirmed"
        and m["secondary"]["meets_limit"] is True
    ]
    # Fix 2: placement approval names the creative that must ship; ads that do
    # not carry it are not fundable for this request.
    required_ad = placement_required_ad(case, metrics)
    if required_ad:
        candidates = [m for m in candidates if m["ad_variant_id"] == required_ad]
    candidates.sort(key=rank_key)
    # Fix 1: a request-level shared cap across two ads (latest dated value).
    shared = constraints.parse_shared_cap(case.get("question"), as_of)
    group_left = shared["cap_usd"] if shared else None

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
        in_group = bool(shared) and m["ad_variant_id"] in shared["ads"]
        if in_group:
            caps.append(group_left)
        amount = min(caps)
        if amount <= 0:
            continue
        if in_group:
            group_left = round(group_left - amount, 2)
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
        for ev in m.get("_evidence", []):
            source_id, kind = ev[0], ev[1]
            if source_id in seen:
                continue
            seen.add(source_id)
            detail = ev[2] if len(ev) > 2 else f"{kind} report supporting {m['ad_variant_id']} in {m['_scope_evidence']}"
            refs.append({"source_id": source_id, "detail": detail})
        sid = m["_scope_evidence"]
        if sid not in seen:
            seen.add(sid)
            refs.append({"source_id": sid, "detail": m.get("_scope_detail") or f"eligible scope {sid} for case {case['case_id']}"})
    if narrative:
        for extra in narrative.get("extra_refs") or []:
            if extra["source_id"] not in seen:
                seen.add(extra["source_id"])
                refs.append(extra)
    by_key = {(m["ad_variant_id"], m["scope"]["scope_id"]): m for m in metrics}
    parts = []
    for a in solved["allocations"]:
        m = by_key.get((a["ad_variant_id"], a["scope"]["scope_id"]))
        if m:
            p, sec = m["primary"], m["secondary"]
            parts.append(
                f"{a['ad_variant_id']} in {a['scope']['scope_id']} with ${a['allocation_usd']} "
                f"({p['name']} {p['value']}, {sec['name']} {sec['value']}% vs limit {sec['operator']} {sec['limit']})"
            )
    n_fail = sum(1 for m in metrics if m["secondary"]["meets_limit"] is not True)
    if parts:
        rationale = (
            f"Fund {'; '.join(parts)}. Chosen on {case['objective']} among eligible scopes whose primary and secondary "
            f"metrics are confirmed at {case['as_of']} and meet the secondary limit, within scope and ad caps; "
            f"{n_fail} candidate(s) failed or lacked a confirmed secondary result. "
            f"${solved['unallocated_budget_usd']} stays unallocated because no further placement has supported capacity."
        )
    else:
        rationale = (
            f"No placement is funded: none of the eligible candidates has a confirmed primary result and a confirmed secondary "
            f"result inside the {case['secondary_operator']} {case['secondary_limit_pct']} limit at {case['as_of']}. "
            f"The full ${solved['unallocated_budget_usd']} stays unallocated until a result settles."
        )
    if narrative and narrative.get("rationale"):
        rationale = narrative["rationale"]
    bench = constraints.check_reference(case)
    if bench:
        # Deterministic verdict wins over any model claim about the benchmark.
        if not bench["usable"]:
            rationale = " ".join(
                s for s in re.split(r"(?<=[.!?])\s+", rationale)
                if not re.search(r"\busable\b|\bbenchmark", s, re.I)
            ).strip()
        rationale = f"Benchmark verdict: {'usable' if bench['usable'] else 'not usable'}. {bench['reason']} {rationale}".strip()
        for ref in bench["refs"]:
            if ref["source_id"] not in seen:
                seen.add(ref["source_id"])
                refs.append(ref)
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


def _signed_net_terms(cons, scope_id, ad_id, as_of):
    """(unit_usd, reservation_usd, limit_id, effective_on) from signed terms, or None.

    Only rows whose reason says Signed and is not marked Not approved /
    Provisional count; latest effective_on <= as_of wins per (scope, ad).
    """
    rows = cons["limits"].execute(
        "SELECT limit_id,max_spend_usd,effective_on,reason FROM ad_limits"
        " WHERE scope_id=? AND ad_id=? AND effective_on<=?"
        " ORDER BY effective_on DESC, limit_id DESC",
        (scope_id, ad_id, as_of),
    ).fetchall()
    for row in rows:
        reason = row["reason"] or ""
        low = reason.lower()
        if "not approved" in low or "provisional" in low or "signed" not in low:
            continue
        m = (
            re.search(r"contribution is \$(\d+(?:\.\d+)?) per qualifying order", reason, re.I)
            or re.search(r"contribution \$(\d+(?:\.\d+)?) before incentive", reason, re.I)
        )
        if m and row["max_spend_usd"] is not None:
            return float(m.group(1)), float(row["max_spend_usd"]), row["limit_id"], row["effective_on"]
    return None


def _is_family_b(case: dict) -> bool:
    q = (case.get("question") or "").lower()
    return case.get("objective") == "net_value" and "project whole qualifying outcomes" in q


def apply_family_b(case: dict, metrics: list[dict], cons: dict) -> int:
    """Reservation-projection net_value (scored family B): deterministic, signed terms only."""
    import math as _math
    if not _is_family_b(case):
        return 0
    incentive = float(case["incentive_cost_usd"]) if case.get("incentive_cost_usd") else 0.0
    applied = 0
    for m in metrics:
        if m["primary"]["name"] != "net_value":
            continue
        terms = _signed_net_terms(cons, m["scope"]["scope_id"], m["ad_variant_id"], case["as_of"])
        outcomes, spend = m.get("qualifying_outcomes"), m.get("spend_usd")
        if not terms or outcomes is None or not spend:
            continue
        unit, reservation, limit_id, effective_on = terms
        projected_outcomes = _math.floor(reservation * outcomes / spend)
        projected_net = round(projected_outcomes * (unit - incentive) - reservation, 2)
        m["primary"] = {"name": "net_value", "value": projected_net, "unit": "USD", "status": "projected"}
        m["_reservation_usd"] = reservation
        m["_projected_outcomes"] = projected_outcomes
        m["_evidence"] = list(m.get("_evidence") or []) + [
            (limit_id, "ad limit",
             f"signed terms effective {effective_on}: contribution ${unit}/order, reservation ${reservation:g} for {m['ad_variant_id']} in {m['scope']['scope_id']}")
        ]
        applied += 1
    return applied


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


def _backfill_refs(items: list, packet: dict) -> list:
    """Evidence refs for backfilled creative items (segment / ad / peer ad ids)."""
    refs = []
    for it in items:
        sid = it.get("source_id")
        if not sid:
            continue
        detail = packet["evidence_registry"].get(sid)
        if not detail:
            detail = f"creative record {sid} cited for '{it.get('element')}' ({str(it.get('reference'))[:80]})"
        refs.append({"source_id": sid, "detail": detail})
    return refs


def evidence_log(case: dict, metrics: list, packet: dict | None) -> dict:
    """What the pipeline retrieved for this case (stored in the trace for the evaluator)."""
    log = {
        "brief_file": (packet or {}).get("brief_file"),
        "eligible_scopes": sorted({m["scope"]["scope_id"] for m in metrics}),
        "ads_in_metrics": sorted({m["ad_variant_id"] for m in metrics}),
        "metric_report_ids": sorted({ev[0] for m in metrics for ev in m.get("_evidence", [])}),
        "as_of": case["as_of"],
    }
    if packet:
        log["ab_tests_visible"] = sorted({a["comparison_id"] for a in packet["ab_tests_visible"]})
        log["video_segments_visible"] = [s["segment_report_id"] for s in packet["video_segments_visible"]]
        log["registry_size"] = len(packet["evidence_registry"])
    return log


def refinalize_row(case: dict, trace: dict, cons: dict) -> dict:
    """Idempotent final pass over a stored row: jargon scrub, creative backfill,
    fallback-rationale rebuild and (for old traces) a reconstructed evidence log.

    Used on resumed traces so one `--run` always yields the same final CSV.
    """
    row = agent_layer._scrubbed(trace["row"])
    metrics = compute_case_metrics(case, cons)
    apply_family_b(case, metrics, cons)
    solved = {"allocations": row["allocations_json"], "unallocated_budget_usd": row["unallocated_budget_usd"]}
    packet = agent_layer.build_packet(case, metrics, solved, cons)
    added = []
    if not row.get("creative_recommendations_json") and agent_layer.question_asks_creative(case):
        added = agent_layer.backfill_creative(case, packet)
        if added:
            row["creative_recommendations_json"] = added
            have = {r["source_id"] for r in row.get("evidence_refs_json") or []}
            for ref in _backfill_refs(added, packet):
                if ref["source_id"] not in have:
                    row["evidence_refs_json"].append(ref)
    if trace.get("fallback") and not row.get("comparisons_json"):
        row["comparisons_json"] = agent_layer.backfill_comparison(case, row.get("creative_recommendations_json") or [])
    if trace.get("fallback"):
        # model narrative failed: replace the old generic text with the data-built rationale
        narrative = {"creative_recommendations": row.get("creative_recommendations_json") or [],
                     "comparisons": row.get("comparisons_json") or [], "extra_refs": []}
        rebuilt = build_row(case, metrics, solved, narrative)
        row["rationale"] = rebuilt["rationale"]
        have = {r["source_id"] for r in row.get("evidence_refs_json") or []}
        row["evidence_refs_json"] += [r for r in rebuilt["evidence_refs_json"] if r["source_id"] not in have]
    if not trace.get("evidence_log"):
        trace["evidence_log"] = evidence_log(case, metrics, packet)
        trace["evidence_log_source"] = "reconstructed deterministically from the same loaders (trace predates retrieval logging)"
    trace["row"] = row
    trace["creative_backfilled"] = bool(added) or trace.get("creative_backfilled", False)
    return row


def run_case(case: dict, cons: dict, client=None, use_llm: bool = True):
    """Full per-case pipeline: metrics -> (optional net extraction) -> solver -> narrative -> row."""
    metrics = compute_case_metrics(case, cons)
    extracted: dict = {}
    calls0 = tokens0 = tokens_in0 = tokens_out0 = 0
    if client is not None:
        calls0, tokens_in0, tokens_out0 = client.thread_usage()
        tokens0 = tokens_in0 + tokens_out0
    fallback = False
    if use_llm and client is not None and case["objective"] == "net_value" and not case.get("outcome_value_usd"):
        incentive = float(case["incentive_cost_usd"]) if case.get("incentive_cost_usd") else 0.0
        if not apply_family_b(case, metrics, cons):
            ad_ids = sorted({m["ad_variant_id"] for m in metrics})
            brief_text = agent_layer.brief_map().get(case["campaign_id"], {}).get("text")
            for _attempt in range(2):
                try:
                    extracted = agent_layer.extract_net_unit(client, case, ad_ids=ad_ids, brief_text=brief_text)
                except Exception:
                    extracted = {}
                if extracted and _apply_net_units(metrics, extracted, incentive):
                    break
    solved = solve_case(case, metrics, cons)
    narrative = None
    if use_llm and client is not None:
        scope_ids = sorted({m["scope"]["scope_id"] for m in metrics})
        slot_eval = None
        terms = None
        try:
            packet = agent_layer.build_packet(case, metrics, solved, cons)
            # Feasibility BEFORE narrative: rationale must see the same cost/date
            # fields that code will inject, so text and structure cannot contradict.
            slot_eval = agent_layer.evaluate_slots(
                agent_layer.slot_reasons(cons["limits"], scope_ids, case["as_of"]),
                case.get("question") or "", solved["unallocated_budget_usd"], case["as_of"],
            )
            timed_signed = [
                t for t in agent_layer.signed_reasons(cons["limits"], scope_ids, case["as_of"])
                if "arm" in t.lower()
            ]
            if slot_eval:
                packet["test_feasibility_hint"] = slot_eval
            elif timed_signed:
                try:
                    terms = test_feasibility.extract_test_terms(
                        client, timed_signed, case.get("question") or "", case["as_of"]
                    )
                    if terms:
                        hint = {
                            k: (v.isoformat() if hasattr(v, "isoformat") else v)
                            for k, v in terms.items()
                        }
                        timeline = test_feasibility.compute_timeline(terms)
                        if timeline:
                            days, result = timeline
                            hint["delivery_days"] = days
                            hint["result_date"] = result.isoformat()
                            deadline = terms.get("result_deadline")
                            if deadline:
                                hint["fits_deadline"] = result <= deadline
                        packet["test_feasibility_hint"] = hint
                except Exception:
                    terms = None
            narrative = agent_layer.enrich_case(client, case, packet)
        except Exception:
            narrative = None
            fallback = True
        if narrative:
            agent_layer.apply_priced_fields(
                narrative.get("comparisons") or [], case.get("question") or "",
                solved["unallocated_budget_usd"],
                reason_texts=(
                    agent_layer.signed_reasons(cons["limits"], scope_ids, case["as_of"])
                    + agent_layer.slot_reasons(cons["limits"], scope_ids, case["as_of"])
                ),
            )
            # Recompute slot choice deterministically (already computed pre-narrative).
            if slot_eval:
                agent_layer.apply_slot_fields(
                    narrative.get("comparisons") or [], slot_eval, solved["unallocated_budget_usd"]
                )
            elif terms:
                test_feasibility.apply_feasibility(
                    narrative["comparisons"], terms, solved["unallocated_budget_usd"]
                )
    backfilled = []
    packet_for_log = locals().get("packet")
    if use_llm and client is not None and packet_for_log is not None and not ((narrative or {}).get("creative_recommendations")):
        backfilled = agent_layer.backfill_creative(case, packet_for_log)
        if backfilled:
            narrative = dict(narrative or {})
            narrative["creative_recommendations"] = backfilled
            narrative["extra_refs"] = list(narrative.get("extra_refs") or []) + _backfill_refs(backfilled, packet_for_log)
    row = build_row(case, metrics, solved, narrative)
    trace = {
        "evidence_log": evidence_log(case, metrics, packet_for_log),
        "creative_inspected": getattr(getattr(client, "_tl", None), "inspected", None) if client is not None else None,
        "raw_model_reply": (getattr(client._tl, "raw", None) or "")[:8000] if client is not None else None,
        "creative_backfilled": bool(backfilled),
    }
    trace.update({
        "case_id": case["case_id"],
        "row": row,
        "fallback": fallback,
        "extracted_units": extracted,
        "model": client.model if client is not None else None,
        "calls_delta": (client.thread_usage()[0] - calls0) if client is not None else 0,
        "tokens_delta": ((client.thread_usage()[1] + client.thread_usage()[2]) - tokens0) if client is not None else 0,
        "tokens_in_delta": (client.thread_usage()[1] - tokens_in0) if client is not None else 0,
        "tokens_out_delta": (client.thread_usage()[2] - tokens_out0) if client is not None else 0,
    })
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


def _fallback_row_trace(case: dict, cons: dict, client, exc: Exception):
    try:
        metrics = compute_case_metrics(case, cons)
        apply_family_b(case, metrics, cons)
        solved = solve_case(case, metrics, cons)
        row = build_row(case, metrics, solved)
    except Exception:
        row = {
            "case_id": case["case_id"], "allocations_json": [],
            "unallocated_budget_usd": float(case["budget_usd"]),
            "decision_metrics_json": [], "creative_recommendations_json": [],
            "comparisons_json": [], "evidence_refs_json": [],
            "rationale": "Deterministic fallback after per-case failure.",
        }
    trace = {"case_id": case["case_id"], "row": row, "fallback": True,
             "error": type(exc).__name__, "extracted_units": {}, "model": client.model,
             "calls_delta": 0, "tokens_delta": 0, "tokens_in_delta": 0, "tokens_out_delta": 0}
    return row, trace


def _run_one(case: dict, client):
    cons = get_cons()
    try:
        return run_case(case, cons, client, use_llm=True)
    except Exception as exc:  # one bad case must never kill the 500 run
        return _fallback_row_trace(case, cons, client, exc)
    finally:
        _close(cons)


def run_scored(limit: int | None = None, workers: int = 4, redo_fallbacks: bool = False) -> int:
    from concurrent.futures import ThreadPoolExecutor, as_completed
    import time as _time

    cases = load_requests(DATASET / "marketing_requests.csv")
    if limit:
        cases = cases[:limit]
    client = agent_layer.LLMClient(agent_layer.load_env())
    traces_dir = agent_layer.TRACES
    rows_by_idx: dict[int, dict] = {}
    tasks = []
    resumed = 0
    for idx, case in enumerate(cases):
        trace_path = traces_dir / f"{case['case_id']}.json"
        if trace_path.exists():
            traced = json.loads(trace_path.read_text(encoding="utf-8"))
            if redo_fallbacks and traced.get("fallback"):
                trace_path.unlink()
            elif "row" in traced:
                fcons = get_cons()
                try:
                    rows_by_idx[idx] = refinalize_row(case, traced, fcons)
                finally:
                    _close(fcons)
                trace_path.write_text(json.dumps(traced, ensure_ascii=False, indent=1), encoding="utf-8")
                resumed += 1
                continue
        tasks.append((idx, case))
    fallbacks, done = 0, 0
    started = _time.time()
    if tasks:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futs = {pool.submit(_run_one, case, client): idx for idx, case in tasks}
            for fut in as_completed(futs):
                idx = futs[fut]
                row, trace = fut.result()
                agent_layer.write_trace(trace["case_id"], trace)
                rows_by_idx[idx] = row
                fallbacks += int(trace["fallback"])
                done += 1
                if done % 25 == 0 or done == len(tasks):
                    elapsed = _time.time() - started
                    rate = done / elapsed if elapsed else 0
                    eta_min = (len(tasks) - done) / rate / 60 if rate else -1
                    print(f"progress {done}/{len(tasks)} new (resumed={resumed}) calls={client.calls} "
                          f"tokens={client.tokens_in + client.tokens_out} fallbacks={fallbacks} "
                          f"rate={rate:.2f} cases/s eta_remaining_min={eta_min:.1f}", flush=True)
    rows = [rows_by_idx[i] for i in range(len(cases))]
    out = ROOT / "output.csv"
    writer.write_rows(rows, out)
    print(f"wrote {out} rows={len(rows)} resumed={resumed} fallbacks={fallbacks} "
          f"calls={client.calls} tokens_in={client.tokens_in} tokens_out={client.tokens_out} "
          f"elapsed_s={_time.time() - started:.0f}")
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
    parser.add_argument("--redo-fallbacks", action="store_true",
                        help="with --run: delete fallback traces first so those cases call the model again (needs a key)")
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
        return run_scored(limit=args.limit, redo_fallbacks=args.redo_fallbacks)
    print("Phase 3 ready: --sample-metrics/--sample-alloc/--sample-rows/--smoke-llm/--sample-e2e/--run.",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
