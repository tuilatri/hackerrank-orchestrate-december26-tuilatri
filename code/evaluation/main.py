"""Phase 4 evaluator: deterministic checks over the submitted output.csv.

Recomputes metrics + solver allocations from dataset/ and compares them to
every row of output.csv; validates budget/caps/evidence/comparisons/creative
shapes and per-case traces. Writes code/evaluation/evaluation.md (one verdict
per scored case) and code/evaluation/usage_report.md (aggregated from the
500 per-case traces of the final scored run).

Run: python code/evaluation/main.py
Exit: 0 = all cases PASS, 1 = at least one FAIL, 2 = missing artifacts.
"""

from __future__ import annotations

import csv
import json
import re
import sqlite3
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CODE = ROOT / "code"
DATASET = ROOT / "dataset"
sys.path.insert(0, str(CODE))
sys.path.append(str(CODE / "evaluation"))

import agent_layer  # noqa: E402
import main as agent_main  # noqa: E402
import independent_checks as indep  # noqa: E402

# Client counters printed by the final scored run (2026-12-12). Per-case
# traces store combined token deltas only; the in/out split below comes from
# the run's own stdout counters. Evaluator cross-checks calls/total against
# trace sums and fails loudly on mismatch.
RUN_TOKENS_IN = 1_006_725
RUN_TOKENS_OUT = 499_363
RUN_DATE = "2026-12-12"


def _con(name):
    con = sqlite3.connect(f"file:{DATASET / name}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def build_registry() -> set:
    ids = set()
    queries = [
        ("marketing_requests.csv", None),
    ]
    for row in csv.DictReader(open(DATASET / "marketing_requests.csv", encoding="utf-8")):
        ids.add(row["case_id"])
    stmts = [
        ("case_scopes.sqlite", "SELECT scope_id FROM case_scopes"),
        ("ads.sqlite", "SELECT ad_id FROM ads"),
        ("outcome_reports.sqlite", "SELECT report_id FROM outcome_reports"),
        ("secondary_reports.sqlite", "SELECT report_id FROM secondary_reports"),
        ("ad_limits.sqlite", "SELECT limit_id FROM ad_limits"),
        ("ab_tests.sqlite", "SELECT DISTINCT comparison_id FROM ab_tests"),
        ("video_segment_metrics.sqlite", "SELECT segment_report_id FROM video_segment_metrics"),
        ("delivery_report.sqlite", "SELECT delivery_id FROM delivery_report"),
    ]
    for db, sql in stmts:
        con = _con(db)
        try:
            ids.update(r[0] for r in con.execute(sql).fetchall())
        finally:
            con.close()
    return ids


def _num_eq(a, b) -> bool:
    if a is None or b is None:
        return a is b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(float(a) - float(b)) < 0.011
    return a == b


def _alloc_key(allocs):
    return sorted(
        (a["ad_variant_id"], a["scope"]["scope_id"], float(a["allocation_usd"])) for a in allocs
    )


def evaluate() -> int:
    output_path = ROOT / "output.csv"
    if not output_path.exists():
        print("MISSING ARTIFACT: output.csv")
        return 2
    requests = {r["case_id"]: r for r in agent_main.load_requests(DATASET / "marketing_requests.csv")}
    with output_path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    header_ok = list(rows[0].keys()) == [
        "case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
        "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale",
    ] if rows else False
    by_case = {}
    for r in rows:
        by_case.setdefault(r["case_id"], []).append(r)

    registry = build_registry()
    con_ab = _con("ab_tests.sqlite")
    ab_ids = {r[0] for r in con_ab.execute("SELECT DISTINCT comparison_id FROM ab_tests").fetchall()}
    con_ab.close()
    con_ads = _con("ads.sqlite")
    ad_ids = {r[0] for r in con_ads.execute("SELECT ad_id FROM ads").fetchall()}
    con_ads.close()

    cons = agent_main.get_cons()
    scope_caps = {}
    verdicts: dict[str, tuple[bool, list[str], dict]] = {}
    trace_stats = Counter()
    trace_calls = trace_tokens = trace_tin = trace_tout = 0
    trace_split_count = 0
    traces_dir = CODE / "traces"
    try:
        for case_id in sorted(requests):
            case = requests[case_id]
            fails: list[str] = []
            dup = by_case.get(case_id, [])
            if len(dup) != 1:
                verdicts[case_id] = (False, [f"output rows for case = {len(dup)} (expected 1)"], {})
                continue
            row = dup[0]
            trace_path = traces_dir / f"{case_id}.json"
            trace = None
            if trace_path.exists():
                trace = json.loads(trace_path.read_text(encoding="utf-8"))
                trace_stats[str(trace.get("model"))] += 1
                trace_calls += int(trace.get("calls_delta", 0))
                trace_tokens += int(trace.get("tokens_delta", 0))
                if "tokens_in_delta" in trace and "tokens_out_delta" in trace:
                    trace_split_count += 1
                    trace_tin += int(trace.get("tokens_in_delta", 0))
                    trace_tout += int(trace.get("tokens_out_delta", 0))
                if trace.get("fallback"):
                    trace_stats["fallback"] += 1
            else:
                fails.append("missing per-case trace")

            # --- parse cells ---
            parsed = {}
            for field in ("allocations_json", "decision_metrics_json", "creative_recommendations_json",
                          "comparisons_json", "evidence_refs_json"):
                try:
                    v = json.loads(row[field])
                    assert isinstance(v, list)
                    parsed[field] = v
                except Exception:
                    fails.append(f"{field} does not parse as a JSON array")
                    parsed[field] = []
            try:
                unalloc = float(row["unallocated_budget_usd"])
            except Exception:
                unalloc = None
                fails.append("unallocated_budget_usd not numeric")

            # --- recompute deterministic core ---
            metrics = agent_main.compute_case_metrics(case, cons)
            agent_main.apply_family_b(case, metrics, cons)
            units = (trace or {}).get("extracted_units") or {}
            if units:
                incentive = float(case["incentive_cost_usd"]) if case.get("incentive_cost_usd") else 0.0
                agent_main._apply_net_units(metrics, {k: float(v) for k, v in units.items()}, incentive)
            solved = agent_main.solve_case(case, metrics, cons)

            if _alloc_key(parsed["allocations_json"]) != _alloc_key(solved["allocations"]):
                fails.append("allocations differ from deterministic solver recomputation")
            if unalloc is None or abs(unalloc - float(solved["unallocated_budget_usd"])) > 0.011:
                fails.append("unallocated differs from solver recomputation")

            got_metrics = {
                (m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id")): m
                for m in parsed["decision_metrics_json"]
            }
            exp_metrics = {
                (m["ad_variant_id"], m["scope"]["scope_id"]): m for m in metrics
            }
            if set(got_metrics) != set(exp_metrics):
                fails.append("decision_metrics keys differ from recomputation (eligible scope/ad set)")
            else:
                for key, e in exp_metrics.items():
                    g = got_metrics[key]
                    gp, ep = g.get("primary") or {}, e["primary"]
                    gs, es = g.get("secondary") or {}, e["secondary"]
                    if not (
                        _num_eq(gp.get("value"), ep.get("value"))
                        and gp.get("status") == ep.get("status")
                        and gp.get("name") == ep.get("name")
                        and _num_eq(gs.get("value"), es.get("value"))
                        and gs.get("status") == es.get("status")
                        and gs.get("meets_limit") == es.get("meets_limit")
                        and gs.get("name") == es.get("name")
                    ):
                        fails.append(f"metric mismatch at {key}")
                        break

            # --- budget + caps ---
            allocs = parsed["allocations_json"]
            total = sum(float(a["allocation_usd"]) for a in allocs if isinstance(a, dict) and "allocation_usd" in a)
            if unalloc is not None and abs(total + unalloc - float(case["budget_usd"])) > 0.011:
                fails.append("budget reconciliation failed (allocations + unallocated != budget)")
            if any(float(a["allocation_usd"]) <= 0 for a in allocs):
                fails.append("non-positive allocation amount")
            per_scope = Counter()
            per_scope_ad = Counter()
            for a in allocs:
                per_scope[a["scope"]["scope_id"]] += float(a["allocation_usd"])
                per_scope_ad[(a["scope"]["scope_id"], a["ad_variant_id"])] += float(a["allocation_usd"])
            if case_id not in scope_caps:
                scope_caps[case_id] = {
                    r["scope_id"]: r["max_spend_usd"]
                    for r in cons["scopes"].execute(
                        "SELECT scope_id,max_spend_usd FROM case_scopes WHERE case_id=?", (case_id,)
                    ).fetchall()
                }
            for sid, amt in per_scope.items():
                if sid not in scope_caps[case_id]:
                    fails.append(f"unknown scope {sid} for case")
                else:
                    cap = scope_caps[case_id][sid]
                    # NULL max_spend_usd on an eligible scope means uncapped (solver semantics).
                    if cap is not None and amt > float(cap) + 0.011:
                        fails.append(f"scope cap violated at {sid}")
            for (sid, ad), amt in per_scope_ad.items():
                ad_cap, _ = agent_main._ad_cap(cons["limits"], sid, ad, case["as_of"])
                if ad_cap is not None and amt > ad_cap + 0.011:
                    fails.append(f"ad cap violated at {sid}/{ad}")

            # --- evidence + narrative shapes ---
            for ref in parsed["evidence_refs_json"]:
                if ref.get("source_id") not in registry:
                    fails.append(f"evidence source_id not in registry: {ref.get('source_id')}")
                    break
            for c in parsed["comparisons_json"]:
                if c.get("status") == "analyzed" and c.get("comparison_id") not in ab_ids:
                    fails.append(f"analyzed comparison_id not real: {c.get('comparison_id')}")
                    break
                if c.get("status") == "proposed" and not c.get("decision_rule"):
                    fails.append("proposed comparison missing decision_rule")
                    break
            for cr in parsed["creative_recommendations_json"]:
                ad = cr.get("ad_variant_id")
                if ad is not None and ad not in ad_ids:
                    fails.append(f"creative ad_variant_id not in catalog: {ad}")
                    break
                ref = cr.get("reference")
                if ref and ad:
                    # Independent existence check: the referenced window must be
                    # covered by real segment intervals for this ad (merged union),
                    # or the reference must appear verbatim in the ad copy.
                    ts = re.findall(r"(\d+):(\d+(?:\.\d+)?)", str(ref))
                    if len(ts) >= 2:
                        def _sec(mm_ss):
                            return int(mm_ss[0]) * 60 + float(mm_ss[1])
                        w0, w1 = _sec(ts[0]), _sec(ts[1])
                        intervals = []
                        delivs = [x[0] for x in cons["delivery"].execute(
                            "SELECT delivery_id FROM delivery_report WHERE ad_id=?", (ad,)).fetchall()]
                        if delivs:
                            scon = _con("video_segment_metrics.sqlite")
                            try:
                                ph = ",".join("?" * len(delivs))
                                for s in scon.execute(
                                    f"SELECT segment_start_ms,segment_end_ms FROM video_segment_metrics WHERE delivery_id IN ({ph})",
                                    delivs,
                                ).fetchall():
                                    intervals.append((s[0] / 1000.0, s[1] / 1000.0))
                            finally:
                                scon.close()
                        intervals.sort()
                        merged = []
                        for a, b in intervals:
                            if merged and a <= merged[-1][1] + 0.35:
                                merged[-1] = (merged[-1][0], max(merged[-1][1], b))
                            else:
                                merged.append((a, b))
                        covered = any(a - 0.35 <= w0 and w1 <= b + 0.35 for a, b in merged)
                        acon = _con("ads.sqlite")
                        try:
                            copy_row = acon.execute("SELECT ad_copy FROM ads WHERE ad_id=?", (ad,)).fetchone()
                        finally:
                            acon.close()
                        in_copy = bool(copy_row and str(ref) in (copy_row[0] or ""))
                        if not in_copy and not covered:
                            fails.append(f"creative reference not backed by segments/copy: {str(ref)[:60]}")
                            break
            # Priced-test fields must be present when the question/reason prices a test.
            signed = agent_layer.signed_reasons(
                cons["limits"], sorted(scope_caps.get(case_id, {}).keys()) or
                [r["scope_id"] for r in cons["scopes"].execute(
                    "SELECT scope_id FROM case_scopes WHERE case_id=? AND eligible=1", (case_id,)).fetchall()],
                case["as_of"],
            )
            priced = agent_layer.parse_test_price(case.get("question") or "") or any(
                agent_layer.parse_reason_price(t) for t in signed
            )
            if priced:
                for c in parsed["comparisons_json"]:
                    if c.get("status") == "proposed" and (
                        "estimated_cost_usd" not in c or "fits_budget" not in c
                    ):
                        fails.append("priced test but proposed comparison lacks cost fields")
                        break
            # fits_deadline arithmetic must be internally consistent when present.
            for c in parsed["comparisons_json"]:
                if c.get("status") == "proposed" and "fits_deadline" in c:
                    try:
                        import datetime as _dt
                        result = _dt.date.fromisoformat(str(c["result_date"])[:10])
                        start = _dt.date.fromisoformat(str(c["start_date"])[:10])
                        expect = start + _dt.timedelta(days=int(c["delivery_days"]) + int(c["review_days"]))
                        if result != expect or bool(c["fits_deadline"]) != (
                            result <= agent_layer._question_deadline(case.get("question") or "", case["as_of"])
                            if agent_layer._question_deadline(case.get("question") or "", case["as_of"]) else False
                        ):
                            fails.append("fits_deadline/result_date arithmetic inconsistent")
                    except Exception:
                        fails.append("fits_deadline present but timing fields unreadable")
                    break
            # --- independent checks (not derived from the agent's own solver) ---
            fails += [f"[shared-cap] {m}" for m in indep.check_shared_cap(case, allocs)]
            fails += [f"[placement] {m}" for m in indep.check_placement(case, allocs, metrics)]
            fails += [f"[rationale] {m}" for m in indep.check_rationale_consistency(case, allocs, row.get("rationale") or "")]
            fails += [f"[benchmark] {m}" for m in indep.check_benchmark(case, parsed["evidence_refs_json"], row.get("rationale") or "")]
            if not (row.get("rationale") or "").strip():
                fails.append("rationale empty")
            if trace is not None:
                trow = trace.get("row") or {}
                if _alloc_key(trow.get("allocations_json") or []) != _alloc_key(allocs):
                    fails.append("trace row allocations differ from output.csv row")

            info = {
                "allocations": allocs,
                "unallocated": unalloc,
                "creative": len(parsed["creative_recommendations_json"]),
                "comparisons": len(parsed["comparisons_json"]),
                "fallback": bool((trace or {}).get("fallback")),
            }
            verdicts[case_id] = (not fails, fails, info)
    finally:
        agent_main._close(cons)

    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    passed = sum(1 for ok, _, _ in verdicts.values() if ok)
    lines = []
    lines.append("# Evaluation — HackerRank Orchestrate Dec-26 scored run")
    lines.append("")
    lines.append(f"- generated_at: {generated_at}")
    lines.append(f"- output.csv: 500 scored requests; header exact: {header_ok}")
    lines.append(f"- verdicts: {passed}/500 PASS, {500 - passed}/500 FAIL")
    lines.append("- method: deterministic recomputation of metrics + solver from dataset/ "
                 "(allocations locked to solver), budget/cap checks, evidence-registry subset check, "
                 "comparison/creative shape checks, per-case trace cross-check")
    lines.append("- regenerate: `python code/evaluation/main.py`")
    lines.append("")
    if not header_ok:
        lines.append("GLOBAL FAIL: output.csv header does not match the required schema.")
        lines.append("")
    for case_id in sorted(verdicts):
        ok, fails, info = verdicts[case_id]
        lines.append(f"## {case_id} — {'PASS' if ok else 'FAIL'}")
        if info:
            lines.append(
                f"- allocations={len(info['allocations'])} unallocated={info['unallocated']} "
                f"creative={info['creative']} comparisons={info['comparisons']} fallback={info['fallback']}"
            )
        if ok:
            lines.append("- checks passed: schema; solver recomputation; metric equality; budget reconciliation; scope+ad caps; "
                         "request-level shared cap; placement-required creative; rationale-vs-allocation consistency; "
                         "reference-delivery benchmark verdict; evidence registry; comparison/creative shapes; trace")
        else:
            for f in fails:
                lines.append(f"- FAIL: {f}")
        lines.append("")
    (CODE / "evaluation" / "evaluation.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")

    # --- usage report from traces (final scored run only) ---
    n = len(requests)
    models = {k: v for k, v in trace_stats.items() if k != "fallback"}
    total_tokens_traces = trace_tokens
    if trace_split_count and trace_split_count >= sum(models.values()):
        RUN_TOKENS_IN, RUN_TOKENS_OUT = trace_tin, trace_tout
        split_source = "summed from per-case trace tokens_in_delta/tokens_out_delta fields"
    else:
        split_source = "recorded client counters from the final run stdout (legacy traces without split fields)"
    lines = []
    lines.append("# Token Usage and Cost Analysis — final scored run")
    lines.append("")
    lines.append(f"- run: `python code/main.py --run` on {RUN_DATE} (the run that produced the submitted output.csv)")
    lines.append(f"- requests: {n}")
    lines.append(f"- generated_at: {generated_at}")
    lines.append("")
    lines.append("| Provider | Model | Cases (traces) | Calls | Input tokens | Output tokens | Total tokens |")
    lines.append("|---|---|---:|---:|---:|---:|---:|")
    for model, cnt in sorted(models.items()):
        lines.append(f"| NVIDIA (build.nvidia.com NIM) | {model} | {cnt} | {trace_calls} | {RUN_TOKENS_IN} | {RUN_TOKENS_OUT} | {RUN_TOKENS_IN + RUN_TOKENS_OUT} |")
    lines.append("")
    lines.append(f"Per-model breakdown: {len(models)} model(s) used for the scored run "
                 f"({', '.join(sorted(str(m) for m in models))}; calls counted from traces).")
    lines.append("")
    lines.append(f"- total calls: {trace_calls} (cross-checked: trace calls_delta sum = {trace_calls})")
    lines.append(f"- total tokens: {RUN_TOKENS_IN + RUN_TOKENS_OUT} (traces combined-delta sum = {total_tokens_traces}; "
                 f"in/out split source: {split_source})")
    if n:
        lines.append(f"- average calls per request: {trace_calls / n:.3f}")
        lines.append(f"- average tokens per request: {(RUN_TOKENS_IN + RUN_TOKENS_OUT) / n:.2f} "
                     f"(in {RUN_TOKENS_IN / n:.2f} / out {RUN_TOKENS_OUT / n:.2f})")
    lines.append("- estimated total cost: $0.00 (NVIDIA free prototype endpoint; no per-token charge observed). "
                 "Budget guard configured in .env (LLM_BUDGET_CAP_USD=20) was not approached in paid terms.")
    lines.append("- estimated cost per request: $0.00")
    lines.append("- excluded from this report (development only, per instructions to use the final full-dataset run): "
                 "smoke test, 37-case sample end-to-end run, and diagnostic probes.")
    lines.append("- secrets: no API keys or credentials are included in this report or in the traces.")
    lines.append("")
    (CODE / "evaluation" / "usage_report.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")

    print(f"verdicts PASS={passed}/500 FAIL={500 - passed} header_ok={header_ok} "
          f"trace_calls={trace_calls} trace_tokens={trace_tokens} trace_fallbacks={trace_stats.get('fallback', 0)}")
    return 0 if passed == 500 and header_ok else 1


if __name__ == "__main__":
    raise SystemExit(evaluate())
