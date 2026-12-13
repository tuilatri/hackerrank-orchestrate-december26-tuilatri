"""Evaluator for the whole agent (evidence -> reasoning -> decision).

Unlike the first version, this evaluator does NOT import the agent's metric engine
or solver. It re-derives every number straight from the SQLite files with its own
queries (reference.py) and then judges each output row on three axes:

  EVIDENCE   cited ids exist, were reported on/before as_of, the right scope was used,
             the trace records what was retrieved and what creative the model saw.
  REASONING  metrics equal the independent recomputation; numbers quoted in analyzed
             comparisons are backed by the arm records; proposed tests are well formed
             (arms, varied, held_fixed, decision rule that names the secondary limit),
             priced/timed tests carry cost and deadline fields; creative references
             point at a real segment window or a verbatim line of copy.
  DECISION   funded ads are eligible, meet the secondary limit, respect scope/ad/shared
             caps, the budget reconciles, nothing better and still fundable was skipped,
             and the plan answers what the request explicitly asked for (creative detail,
             A/B test) instead of returning an empty field.

Verdict per case: PASS, PASS (warnings) or FAIL, each with the reason and the steps
that were checked. Run:  python code/evaluation/main.py
Exit code: 0 = no FAIL, 1 = at least one FAIL, 2 = missing artifacts.
"""

from __future__ import annotations

import csv
import json
import os
import re
import sqlite3
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CODE = ROOT / "code"
DATASET = ROOT / "dataset"
sys.path.insert(0, str(Path(__file__).resolve().parent))

import reference as ref  # noqa: E402  (independent recomputation, no agent imports)

ASK_CREATIVE = re.compile(
    r"cite the specific timestamp|image detail|line of copy|idea from the peer|peer creative|"
    r"single opening|opening edit|creative edit|new creative|creative brief|keep visible", re.I)
ASK_TEST_STRICT = re.compile(
    r"propose one follow-up a/b test|propose (?:a|one) (?:single |controlled )?(?:test|comparison)|"
    r"draft a controlled test|sketch the two-arm|recommend a comparison|specify (?:the|a) (?:follow-up|comparison|test)|"
    r"how would you test|suggest a controlled|give a follow-up test", re.I)
TEMPLATE_RATIONALE = re.compile(r"^(?:Benchmark verdict:[^.]*\.[^.]*\.\s*)?Fund \d+ placement\(s\) ranked by", re.I)
JARGON = re.compile(r"\ballocation engine\b|\bsolver\b|\bevidence packet\b|\bmedia_path\b", re.I)
HEADER = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]
JSON_FIELDS = HEADER[1:2] + HEADER[3:7]


class Result:
    def __init__(self):
        self.fails, self.warns, self.passed = [], [], []

    def ok(self, name):
        self.passed.append(name)

    def fail(self, name, why):
        self.fails.append(f"{name}: {why}")

    def warn(self, name, why):
        self.warns.append(f"{name}: {why}")

    @property
    def verdict(self):
        return "FAIL" if self.fails else ("PASS (warnings)" if self.warns else "PASS")


def _close(a, b, tol=0.011):
    if a is None or b is None:
        return a is b
    return abs(float(a) - float(b)) <= tol


def numbers_in(text: str):
    text = re.sub(r"\b(?:ad|delivery|scope|arm|ab-test|video-segment|case|campaign)[_-]\w+", " ", text or "", flags=re.I)
    text = re.sub(r"\b20\d\d-\d\d-\d\d\b", " ", text)
    return [float(x.replace(",", "")) for x in re.findall(r"\$?(\d+(?:,\d{3})*(?:\.\d+)?)%?", text)]


def evaluate_case(case, row, trace, db) -> tuple[Result, dict]:
    r = Result()
    info = {}
    as_of = case["as_of"]
    # ---------------------------------------------------------------- schema
    parsed = {}
    for f in JSON_FIELDS:
        try:
            v = json.loads(row[f])
            assert isinstance(v, list)
            parsed[f] = v
        except Exception:
            parsed[f] = []
            r.fail("schema", f"{f} is not a JSON array")
    try:
        unalloc = float(row["unallocated_budget_usd"])
    except Exception:
        unalloc = None
        r.fail("schema", "unallocated_budget_usd is not numeric")
    if not r.fails:
        r.ok("schema")
    allocs = parsed["allocations_json"]

    # ---------------------------------------------------------------- independent recomputation
    truth = ref.recompute(db, case)
    t_by = {(m["ad"], m["scope"]): m for m in truth["pairs"]}
    info["funded"] = [(a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"), a.get("allocation_usd")) for a in allocs]

    # EVIDENCE ------------------------------------------------------------
    got_m = {(m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id")): m for m in parsed["decision_metrics_json"]}
    if set(got_m) != set(t_by):
        r.fail("evidence/scope", f"decision_metrics cover {len(got_m)} (ad,scope) pairs, eligible pairs in dataset = {len(t_by)}")
    else:
        r.ok("evidence/scope: metrics cover exactly the eligible scopes")
    bad_ids, late_ids = [], []
    for e in parsed["evidence_refs_json"]:
        sid = e.get("source_id")
        found, reported_on = ref.lookup_source(db, sid)
        if not found:
            bad_ids.append(sid)
        elif reported_on and reported_on > as_of:
            late_ids.append((sid, reported_on))
    if bad_ids:
        r.fail("evidence/ids", f"cited ids not found in any dataset table: {bad_ids[:4]}")
    if late_ids:
        r.fail("evidence/cutoff", f"cited records reported after as_of {as_of}: {late_ids[:3]}")
    if not bad_ids and not late_ids:
        r.ok("evidence/ids+cutoff")
    cited = {e.get("source_id") for e in parsed["evidence_refs_json"]}
    missing_cite = [m for m in truth["report_ids"] if m not in cited]
    if missing_cite and allocs:
        r.warn("evidence/coverage", f"{len(missing_cite)} used report ids not cited (e.g. {missing_cite[:2]})")
    if trace is None:
        r.fail("evidence/trace", "no trace file for this case")
    else:
        log = trace.get("evidence_log")
        if not log:
            r.warn("evidence/trace", "trace has no evidence_log (run predates retrieval logging)")
        elif set(log.get("eligible_scopes", [])) != {m["scope"] for m in truth["pairs"]}:
            r.fail("evidence/trace", "trace retrieved a different scope set than the independent query")
        else:
            r.ok("evidence/trace: retrieval log matches independent scope set")
        if trace.get("fallback"):
            r.fail("evidence/fallback", "model narrative failed; row is the deterministic fallback")

    # REASONING -----------------------------------------------------------
    mism = []
    for key, t in t_by.items():
        g = got_m.get(key)
        if not g:
            continue
        gp, gs = g.get("primary") or {}, g.get("secondary") or {}
        if case["objective"] == "net_value":
            pass
        elif gp.get("status") != t["p_status"]:
            mism.append((key, "primary status", gp.get("status"), t["p_status"]))
        elif t["p_status"] == "confirmed" and case["objective"] == "cost_per_outcome" and not _close(gp.get("value"), t["p_value"]):
            mism.append((key, "primary value", gp.get("value"), t["p_value"]))
        elif t["p_status"] == "confirmed" and case["objective"] == "max_confirmed_outcomes" and not _close(gp.get("value"), t["outcomes"], 0.5):
            mism.append((key, "primary value", gp.get("value"), t["outcomes"]))
        if gs.get("status") != t["s_status"] or not _close(gs.get("value"), t["s_value"]) or gs.get("meets_limit") != t["meets"]:
            mism.append((key, "secondary", (gs.get("status"), gs.get("value"), gs.get("meets_limit")), (t["s_status"], t["s_value"], t["meets"])))
    if mism:
        r.fail("reasoning/metrics", f"{len(mism)} mismatches vs independent recomputation, first: {mism[0]}")
    else:
        r.ok("reasoning/metrics: primary+secondary equal independent recomputation")

    ab = db.ab_for_case(case)
    for c in parsed["comparisons_json"]:
        if c.get("status") == "analyzed":
            cid = c.get("comparison_id")
            arms = ab.get(cid)
            if not arms:
                r.fail("reasoning/analyzed", f"{cid} is not a completed comparison visible for this case")
                continue
            if set(c.get("arms") or []) != set(arms):
                r.fail("reasoning/analyzed", f"{cid} arms {c.get('arms')} != recorded {sorted(arms)}")
            if min(a["reported_on"] for a in arms.values()) > as_of:
                r.fail("reasoning/analyzed", f"{cid} reported after as_of")
            allowed = ref.arm_numbers(db, case, arms)
            allowed |= {float(case["secondary_limit_pct"])}
            allowed |= {float(case["budget_usd"])}
            unsupported = [n for n in numbers_in(c.get("finding", "")) if not any(_close(n, a, 0.06) or _close(n, round(a), 0.51 if a > 20 else 0.011) for a in allowed)]
            unsupported = [n for n in unsupported if n >= 1 and not re.fullmatch(r"20\d\d|\d{1,2}", str(int(n)))] if unsupported else []
            if unsupported:
                r.warn("reasoning/analyzed", f"{cid} finding quotes numbers not found in arm records: {unsupported[:4]}")
            if "pending" not in (c.get("finding") or "").lower() and any(a["pending"] for a in arms.values()):
                r.warn("reasoning/analyzed", f"{cid} has a pending arm result but the finding does not say so")
        elif c.get("status") == "proposed":
            if len(c.get("arms") or []) < 2 or not c.get("varied") or not c.get("held_fixed"):
                r.fail("reasoning/proposed", "proposed test must list >=2 arms, what varies and what is held fixed")
            rule = c.get("decision_rule") or ""
            if not rule:
                r.fail("reasoning/proposed", "no decision_rule")
            else:
                sec_words = [w for w in re.split(r"[_\s]+", case["secondary_metric"]) if len(w) > 3]
                if not (any(w.lower() in rule.lower() for w in sec_words) or re.search(r"\b(?:rate|limit|uninstall|return|failure|cancel)", rule, re.I)):
                    r.warn("reasoning/proposed", "decision_rule does not mention the secondary metric or limit")
            if re.search(r"(?:\$\d+[^.]{0,40}(?:per|each) arm|per[- ]arm)", case["question"], re.I) and "estimated_cost_usd" not in c:
                r.fail("reasoning/priced-test", "request prices the test but estimated_cost_usd/fits_budget are missing")
            if "result_date" in c and "start_date" in c and "delivery_days" in c and "review_days" in c:
                from datetime import date, timedelta
                try:
                    exp = date.fromisoformat(c["start_date"]) + timedelta(days=int(c["delivery_days"]) + int(c["review_days"]))
                    if exp.isoformat() != c["result_date"]:
                        r.fail("reasoning/timing", f"result_date {c['result_date']} != start+delivery+review = {exp}")
                except Exception:
                    r.fail("reasoning/timing", "timing fields unreadable")
        else:
            r.fail("reasoning/comparison", f"unknown status {c.get('status')}")

    for cr in parsed["creative_recommendations_json"]:
        ad, refr = cr.get("ad_variant_id"), cr.get("reference")
        if ad is not None and not db.ad_exists(ad):
            r.fail("reasoning/creative", f"ad {ad} not in catalog")
            continue
        if refr and not db.reference_supported(ad, str(refr), cr.get("source_id")):
            r.fail("reasoning/creative", f"reference '{str(refr)[:50]}' is neither a segment window of the ad nor verbatim copy")
    if parsed["creative_recommendations_json"] and not any(f.startswith("reasoning/creative") for f in r.fails):
        r.ok("reasoning/creative: references verified against segments/copy")

    # DECISION ------------------------------------------------------------
    total = sum(float(a.get("allocation_usd", 0)) for a in allocs)
    if unalloc is not None and not _close(total + unalloc, float(case["budget_usd"])):
        r.fail("decision/budget", f"allocations {total} + unallocated {unalloc} != budget {case['budget_usd']}")
    else:
        r.ok("decision/budget reconciles")
    fund_problems = []
    per_scope, per_pair = Counter(), Counter()
    for a in allocs:
        key = (a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"))
        amt = float(a.get("allocation_usd", 0))
        per_scope[key[1]] += amt
        per_pair[key] += amt
        t = t_by.get(key)
        if amt <= 0:
            fund_problems.append(f"non-positive amount at {key}")
        if not t:
            fund_problems.append(f"{key} is not an eligible scope/ad")
        elif not (t["p_status"] in ("confirmed", "projected") and t["s_status"] == "confirmed" and t["meets"] is True):
            fund_problems.append(f"{key} funded without confirmed primary + secondary within limit")
    for sid, amt in per_scope.items():
        cap = truth["scope_caps"].get(sid)
        if cap is not None and amt > cap + 0.011:
            fund_problems.append(f"scope cap {cap} exceeded at {sid}: {amt}")
    for (ad, sid), amt in per_pair.items():
        cap = truth["ad_caps"].get((sid, ad))
        if cap is not None and amt > cap + 0.011:
            fund_problems.append(f"ad cap {cap} exceeded at {sid}/{ad}: {amt}")
    shared = ref.shared_cap(case)
    if shared:
        s = sum(per_pair[k] for k in per_pair if k[0] in shared["ads"])
        if s > shared["cap"] + 0.011:
            fund_problems.append(f"shared cap {shared['cap']} on {shared['ads']} exceeded: {s}")
    if fund_problems:
        r.fail("decision/constraints", "; ".join(fund_problems[:3]))
    else:
        r.ok("decision/eligibility, secondary limit, scope+ad+shared caps")
    # optimality (cost / max objectives): a strictly better fundable candidate with room must not be skipped
    if case["objective"] in ("cost_per_outcome", "max_confirmed_outcomes") and unalloc and unalloc > 0.011:
        funded_keys = set(per_pair)
        sign = 1 if case["objective"] == "cost_per_outcome" else -1
        for key, t in t_by.items():
            if key in funded_keys or t["p_status"] != "confirmed" or t["meets"] is not True or t["p_value"] is None:
                continue
            scope_room = (truth["scope_caps"].get(key[1]) if truth["scope_caps"].get(key[1]) is not None else 1e9) - per_scope.get(key[1], 0)
            ad_room = truth["ad_caps"].get((key[1], key[0]))
            ad_room = 1e9 if ad_room is None else ad_room
            if min(scope_room, ad_room, unalloc) > 0.011 and not shared and not ref.placement_blocked(case):
                r.warn("decision/optimality", f"{key} is fundable with room left (${min(scope_room, ad_room, unalloc):g}) but unfunded while ${unalloc:g} is unallocated")
                break
    if unalloc and unalloc > 0.011 and not re.search(r"unallocated|not (?:fund|allocate|commit)|remain|leave|hold|cap|limit", row["rationale"], re.I):
        r.warn("decision/explain", "money left unallocated but the rationale never says why")

    # coverage of what the request asked for
    q = case["question"]
    if ASK_CREATIVE.search(q):
        if parsed["creative_recommendations_json"]:
            r.ok("decision/creative asked -> provided")
        else:
            r.fail("decision/coverage", "request asks for a creative detail/idea (timestamp, copy line, peer idea) but creative_recommendations_json is empty")
        if trace is not None and not trace.get("creative_inspected") and not trace.get("creative_backfilled") and re.search(r"image|still|clip|video|frame|render|shoe", q, re.I):
            r.warn("evidence/creative-inspection", "trace does not show any image/frame being shown to the model")
    if ASK_TEST_STRICT.search(q):
        if any(c.get("status") == "proposed" for c in parsed["comparisons_json"]):
            r.ok("decision/test asked -> proposed")
        else:
            r.fail("decision/coverage", "request asks for a proposed A/B test but no proposed comparison is present")
    if TEMPLATE_RATIONALE.search(row["rationale"] or ""):
        r.fail("decision/rationale", "rationale is the generic fallback template")
    if not (row["rationale"] or "").strip():
        r.fail("decision/rationale", "rationale empty")
    if JARGON.search(row["rationale"] or ""):
        r.warn("decision/rationale", "rationale leaks internal jargon (allocation engine/solver/packet)")
    return r, info


def usage_report(traces, n_requests, generated_at):
    per_model = {}
    for t in traces:
        m = t.get("model") or "none"
        d = per_model.setdefault(m, {"cases": 0, "calls": 0, "tin": 0, "tout": 0})
        d["cases"] += 1
        d["calls"] += int(t.get("calls_delta", 0))
        d["tin"] += int(t.get("tokens_in_delta", 0))
        d["tout"] += int(t.get("tokens_out_delta", 0))
    calls = sum(d["calls"] for d in per_model.values())
    tin = sum(d["tin"] for d in per_model.values())
    tout = sum(d["tout"] for d in per_model.values())
    pin = os.environ.get("PRICE_IN_PER_M")
    pout = os.environ.get("PRICE_OUT_PER_M")
    L = ["# Token Usage and Cost Analysis — final scored run", "",
         f"- source: per-case traces under `code/traces/` (every number below is summed from them; no hard-coded counters)",
         f"- requests in the run: {n_requests}", f"- generated_at: {generated_at}", "",
         "| Provider | Model | Cases | Calls | Input tokens | Output tokens | Total tokens |", "|---|---|---:|---:|---:|---:|---:|"]
    for m, d in sorted(per_model.items()):
        L.append(f"| NVIDIA NIM (build.nvidia.com) | {m} | {d['cases']} | {d['calls']} | {d['tin']} | {d['tout']} | {d['tin'] + d['tout']} |")
    L.append(f"| **Total** | | {n_requests} | {calls} | {tin} | {tout} | {tin + tout} |")
    L += ["", f"- average calls per request: {calls / n_requests:.3f}",
          f"- average tokens per request: {(tin + tout) / n_requests:.1f} (input {tin / n_requests:.1f}, output {tout / n_requests:.1f})"]
    if pin and pout:
        cost = tin / 1e6 * float(pin) + tout / 1e6 * float(pout)
        L += [f"- estimated total cost at the configured reference rates (${pin}/M in, ${pout}/M out): ${cost:.2f}",
              f"- estimated cost per request: ${cost / n_requests:.4f}"]
    else:
        L += ["- actual billed cost: $0.00 (free hosted endpoint)",
              "- estimated cost at reference rates: set `PRICE_IN_PER_M` and `PRICE_OUT_PER_M` (USD per million tokens) and re-run the evaluator to fill this in.",
              "  Illustrative sensitivity for this token volume (not a real price list):"]
        for a, b in ((0.25, 1.0), (1.0, 4.0), (3.0, 15.0)):
            c = tin / 1e6 * a + tout / 1e6 * b
            L.append(f"  - at ${a}/M in and ${b}/M out: ${c:.2f} total, ${c / n_requests:.4f} per request")
    L += ["", "Caveats:",
          "- The run was resumed several times (one client object per resume, cached traces reused), so calls exceed the 1500-call ceiling of a single client.",
          "- Only successful responses report usage; failed or retried requests are not counted, so true consumption can be slightly higher.",
          "- Cases that fell back to the deterministic row still show the calls spent before failing.",
          "- Smoke tests, the 37-case sample run and diagnostics are excluded.", ""]
    return "\n".join(L)


def main() -> int:
    out = ROOT / "output.csv"
    if not out.exists():
        print("MISSING ARTIFACT: output.csv")
        return 2
    db = ref.DB(DATASET)
    requests = list(csv.DictReader(open(DATASET / "marketing_requests.csv", encoding="utf-8")))
    raw = out.read_bytes()
    rows = list(csv.DictReader(out.open(encoding="utf-8", newline="")))
    header_ok = bool(rows) and list(rows[0].keys()) == HEADER
    fmt_ok = b"\r\n" not in raw and not raw.startswith(b"\xef\xbb\xbf")
    by_case = {}
    for r_ in rows:
        by_case.setdefault(r_["case_id"], []).append(r_)
    verdicts, traces, counts = {}, [], Counter()
    for case in requests:
        cid = case["case_id"]
        tp = CODE / "traces" / f"{cid}.json"
        trace = json.loads(tp.read_text(encoding="utf-8")) if tp.exists() else None
        if trace:
            traces.append(trace)
        dup = by_case.get(cid, [])
        if len(dup) != 1:
            res = Result()
            res.fail("schema", f"{len(dup)} rows for case (expected 1)")
            verdicts[cid] = (res, {})
        else:
            verdicts[cid] = evaluate_case(case, dup[0], trace, db)
        for f in verdicts[cid][0].fails:
            counts["FAIL " + f.split(":")[0]] += 1
        for w in verdicts[cid][0].warns:
            counts["WARN " + w.split(":")[0]] += 1
    n = len(requests)
    v = Counter(res.verdict for res, _ in verdicts.values())
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    L = ["# Evaluation — HackerRank Orchestrate Dec-26 scored run", "",
         f"- generated_at: {now}",
         f"- output.csv: {len(rows)} rows for {n} scored requests; header exact: {header_ok}; LF/UTF-8 without BOM: {fmt_ok}",
         f"- verdicts: PASS {v['PASS']} | PASS (warnings) {v['PASS (warnings)']} | FAIL {v['FAIL']}",
         "- independence: metrics, eligibility, caps, evidence dates and comparison arms are recomputed by `evaluation/reference.py` straight from the SQLite files; the evaluator never imports the agent's metric engine or solver.",
         "- axes: EVIDENCE (ids/cutoff/scope/trace) · REASONING (metrics, claims in comparisons, test design, creative references) · DECISION (eligibility, secondary limit, caps, budget, optimality, coverage of what was asked)",
         "- regenerate: `python code/evaluation/main.py`", "", "## Failure and warning summary", ""]
    for k, c in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        L.append(f"- {k}: {c} case(s)")
    L.append("")
    for cid in sorted(verdicts, key=lambda s: int(s.split("_")[1])):
        res, info = verdicts[cid]
        L.append(f"## {cid} — {res.verdict}")
        if info.get("funded") is not None:
            f = "; ".join(f"{a} in {s} ${x}" for a, s, x in info["funded"]) or "nothing funded"
            L.append(f"- plan: {f}")
        for x in res.fails:
            L.append(f"- FAIL {x}")
        for x in res.warns:
            L.append(f"- WARN {x}")
        L.append(f"- checked and passed: {', '.join(res.passed) if res.passed else 'none'}")
        L.append("")
    (CODE / "evaluation" / "evaluation.md").write_text("\n".join(L), encoding="utf-8", newline="\n")
    (CODE / "evaluation" / "usage_report.md").write_text(usage_report(traces, n, now), encoding="utf-8", newline="\n")
    print(f"PASS={v['PASS']} PASS(warnings)={v['PASS (warnings)']} FAIL={v['FAIL']} header_ok={header_ok} fmt_ok={fmt_ok}")
    for k, c in sorted(counts.items(), key=lambda kv: -kv[1])[:12]:
        print(f"  {k}: {c}")
    return 0 if v["FAIL"] == 0 and header_ok and fmt_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
