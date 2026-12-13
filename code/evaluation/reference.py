"""Independent reference implementation used only by the evaluator.

It re-reads the SQLite files and re-derives metrics, caps and comparison arms with
its own queries (window functions, not the agent's loaders). Rules, from the
published problem statement:
  * only records with reported_on <= as_of exist for the decision;
  * the latest snapshot per (delivery, event / metric) replaces earlier cumulative ones;
  * NULL count/numerator = pending, a measured 0 stays 0, zero denominator = unavailable;
  * a (scope, ad) pair pools all its deliveries; cost = spend / confirmed outcomes;
  * secondary rate = pooled numerator / pooled denominator.
"""
from __future__ import annotations

import re
import sqlite3
from pathlib import Path


class DB:
    def __init__(self, dataset: Path):
        self.dir = Path(dataset)
        self._c = {}

    def con(self, name):
        if name not in self._c:
            c = sqlite3.connect(f"file:{self.dir / name}?mode=ro", uri=True, check_same_thread=False)
            c.row_factory = sqlite3.Row
            self._c[name] = c
        return self._c[name]

    def q(self, name, sql, args=()):
        return self.con(name).execute(sql, args).fetchall()

    # ------------------------------------------------------------------ lookups
    def ad_exists(self, ad_id):
        return bool(self.q("ads.sqlite", "SELECT 1 FROM ads WHERE ad_id=?", (ad_id,)))

    def ad_copy(self, ad_id):
        r = self.q("ads.sqlite", "SELECT ad_copy FROM ads WHERE ad_id=?", (ad_id,))
        return (r[0][0] or "") if r else ""

    def ab_for_case(self, case):
        scopes = [r[0] for r in self.q("case_scopes.sqlite", "SELECT scope_id FROM case_scopes WHERE case_id=?", (case["case_id"],))]
        if not scopes:
            return {}
        ph = ",".join("?" * len(scopes))
        dels = [r[0] for r in self.q("delivery_report.sqlite", f"SELECT delivery_id FROM delivery_report WHERE scope_id IN ({ph})", scopes)]
        if not dels:
            return {}
        ph = ",".join("?" * len(dels))
        out = {}
        for r in self.q("ab_tests.sqlite", f"SELECT * FROM ab_tests WHERE delivery_id IN ({ph}) ORDER BY comparison_id, arm_id", dels):
            arm = out.setdefault(r["comparison_id"], {}).setdefault(r["arm_id"], {"deliveries": [], "reported_on": r["reported_on"], "pending": False})
            arm["deliveries"].append(r["delivery_id"])
            arm["reported_on"] = min(arm["reported_on"], r["reported_on"])
        # an arm may span deliveries outside the case scopes: pull all rows of each visible comparison
        for cid in list(out):
            for r in self.q("ab_tests.sqlite", "SELECT * FROM ab_tests WHERE comparison_id=?", (cid,)):
                arm = out[cid].setdefault(r["arm_id"], {"deliveries": [], "reported_on": r["reported_on"], "pending": False})
                if r["delivery_id"] not in arm["deliveries"]:
                    arm["deliveries"].append(r["delivery_id"])
        for cid, arms in out.items():
            for a in arms.values():
                for d in a["deliveries"]:
                    row = self.q("outcome_reports.sqlite",
                                 "SELECT count FROM outcome_reports WHERE delivery_id=? AND event=? AND reported_on<=? "
                                 "ORDER BY reported_on DESC, report_id DESC LIMIT 1", (d, case["success_event"], case["as_of"]))
                    if row and row[0][0] is None:
                        a["pending"] = True
        return out


_TABLE_IDS = [
    ("outcome_reports.sqlite", "SELECT reported_on FROM outcome_reports WHERE report_id=?"),
    ("secondary_reports.sqlite", "SELECT reported_on FROM secondary_reports WHERE report_id=?"),
    ("ad_limits.sqlite", "SELECT reported_on FROM ad_limits WHERE limit_id=?"),
    ("video_segment_metrics.sqlite", "SELECT reported_on FROM video_segment_metrics WHERE segment_report_id=?"),
    ("ab_tests.sqlite", "SELECT MIN(reported_on) FROM ab_tests WHERE comparison_id=?"),
    ("delivery_report.sqlite", "SELECT delivery_date FROM delivery_report WHERE delivery_id=?"),
    ("case_scopes.sqlite", "SELECT NULL FROM case_scopes WHERE scope_id=?"),
    ("ads.sqlite", "SELECT NULL FROM ads WHERE ad_id=?"),
]


def lookup_source(db: DB, sid):
    """(found, reported_on|None). Request ids (case_N) count as found."""
    if not isinstance(sid, str) or not sid:
        return False, None
    if re.fullmatch(r"case_\d+", sid):
        return True, None
    for name, sql in _TABLE_IDS:
        rows = db.q(name, sql, (sid,))
        if rows and (rows[0][0] is not None or "NULL" in sql or "MIN(" not in sql):
            return True, (rows[0][0] if rows[0][0] and name != "delivery_report.sqlite" else None)
    return False, None


# ---------------------------------------------------------------------- recompute
def recompute(db: DB, case: dict) -> dict:
    as_of, event, metric = case["as_of"], case["success_event"], case["secondary_metric"]
    op = case["secondary_operator"]
    limit = float(case["secondary_limit_pct"])
    scopes = db.q("case_scopes.sqlite", "SELECT * FROM case_scopes WHERE case_id=?", (case["case_id"],))
    scope_caps = {s["scope_id"]: (None if s["max_spend_usd"] is None else float(s["max_spend_usd"])) for s in scopes}
    elig = [s["scope_id"] for s in scopes if s["eligible"] == 1]
    pairs, report_ids, ad_caps = [], set(), {}
    for sid in elig:
        rows = db.q("delivery_report.sqlite", "SELECT delivery_id, ad_id, spend_usd FROM delivery_report WHERE scope_id=?", (sid,))
        by_ad = {}
        for r in rows:
            by_ad.setdefault(r["ad_id"], []).append(r)
        for ad_id, ds in sorted(by_ad.items()):
            ids = [d["delivery_id"] for d in ds]
            ph = ",".join("?" * len(ids))
            oc = db.q("outcome_reports.sqlite",
                      f"SELECT * FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY delivery_id ORDER BY reported_on DESC, report_id DESC) rn "
                      f"FROM outcome_reports WHERE event=? AND reported_on<=? AND delivery_id IN ({ph})) WHERE rn=1", (event, as_of, *ids))
            sc = db.q("secondary_reports.sqlite",
                      f"SELECT * FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY delivery_id ORDER BY reported_on DESC, report_id DESC) rn "
                      f"FROM secondary_reports WHERE metric=? AND reported_on<=? AND delivery_id IN ({ph})) WHERE rn=1", (metric, as_of, *ids))
            report_ids |= {r["report_id"] for r in oc} | {r["report_id"] for r in sc}
            spend = sum(float(d["spend_usd"]) for d in ds)
            if len(oc) < len(ids):
                o_status, outcomes = "unavailable", None
            elif any(r["count"] is None for r in oc):
                o_status, outcomes = "pending", None
            else:
                o_status, outcomes = "confirmed", sum(int(r["count"]) for r in oc)
            if case["objective"] == "cost_per_outcome":
                if o_status == "confirmed" and outcomes:
                    p_status, p_value = "confirmed", round(spend / outcomes, 2)
                else:
                    p_status, p_value = ("unavailable" if o_status == "confirmed" else o_status), None
            elif case["objective"] == "max_confirmed_outcomes":
                p_status, p_value = o_status, outcomes
            else:  # net_value: judged on outcome availability here; the value needs signed terms
                p_status, p_value = o_status, None
            if len(sc) < len(ids):
                s_status, s_value, meets = "unavailable", None, None
            elif any(r["numerator"] is None for r in sc):
                s_status, s_value, meets = "pending", None, None
            elif any(not r["denominator"] for r in sc):
                s_status, s_value, meets = "unavailable", None, None
            else:
                num = sum(int(r["numerator"]) for r in sc)
                den = sum(int(r["denominator"]) for r in sc)
                s_status, s_value = "confirmed", round(100.0 * num / den, 2)
                meets = s_value <= limit if op == "<=" else (s_value >= limit if op == ">=" else None)
            pairs.append({"ad": ad_id, "scope": sid, "p_status": p_status, "p_value": p_value, "outcomes": outcomes,
                          "spend": spend, "s_status": s_status, "s_value": s_value, "meets": meets})
            lim = db.q("ad_limits.sqlite", "SELECT max_spend_usd FROM ad_limits WHERE scope_id=? AND ad_id=? AND effective_on<=? "
                       "AND reported_on<=? ORDER BY effective_on DESC, limit_id DESC LIMIT 1", (sid, ad_id, as_of, as_of))
            if lim and lim[0][0] is not None:
                ad_caps[(sid, ad_id)] = float(lim[0][0])
    return {"pairs": pairs, "scope_caps": scope_caps, "ad_caps": ad_caps, "report_ids": report_ids}


def arm_numbers(db: DB, case: dict, arms: dict) -> set:
    """Every number an honest finding about these arms could quote."""
    nums = set()
    event, metric, as_of = case["success_event"], case["secondary_metric"], case["as_of"]
    for a in arms.values():
        spend = outc = num = den = 0
        have_o = have_s = False
        for d in a["deliveries"]:
            s = db.q("delivery_report.sqlite", "SELECT spend_usd, impressions, clicks FROM delivery_report WHERE delivery_id=?", (d,))
            if s:
                spend += float(s[0]["spend_usd"])
                nums |= {float(s[0]["impressions"] or 0), float(s[0]["clicks"] or 0)}
            o = db.q("outcome_reports.sqlite", "SELECT count FROM outcome_reports WHERE delivery_id=? AND event=? AND reported_on<=? "
                     "ORDER BY reported_on DESC, report_id DESC LIMIT 1", (d, event, as_of))
            if o and o[0][0] is not None:
                outc += int(o[0][0]); have_o = True
            sc = db.q("secondary_reports.sqlite", "SELECT numerator, denominator FROM secondary_reports WHERE delivery_id=? AND metric=? AND reported_on<=? "
                      "ORDER BY reported_on DESC, report_id DESC LIMIT 1", (d, metric, as_of))
            if sc and sc[0][0] is not None and sc[0][1]:
                num += int(sc[0][0]); den += int(sc[0][1]); have_s = True
        nums.add(round(spend, 2))
        nums.add(spend)
        if have_o:
            nums.add(float(outc))
            if outc:
                nums.add(round(spend / outc, 2)); nums.add(round(spend / outc))
        if have_s and den:
            nums |= {float(num), float(den), round(100.0 * num / den, 2), round(100.0 * num / den), round(100.0 * num / den, 1)}
    return nums


# ------------------------------------------------------------------ request clauses
def shared_cap(case):
    q = case.get("question") or ""
    m = re.search(r"shared cap covers (ad_\d+) and (ad_\d+) together", q, re.I)
    if not m:
        return None
    caps = [(d, float(v.replace(",", ""))) for d, v in
            re.findall(r"shared cap published and effective on (\d{4}-\d{2}-\d{2}) (?:was|is) \$([\d,]+(?:\.\d+)?)", q, re.I)
            if d <= case["as_of"][:10]]
    return {"ads": [m.group(1), m.group(2)], "cap": sorted(caps)[-1][1]} if caps else None


def placement_blocked(case):
    return bool(re.search(r"Placement approval requires", case.get("question") or "", re.I))


# ----------------------------------------------------------------- creative references
def _mmss_to_s(x):
    m, s = x
    return int(m) * 60 + float(s)


def reference_supported(self: DB, ad_id, reference: str, source_id=None) -> bool:
    ts = re.findall(r"(\d+):(\d+(?:\.\d+)?)", reference)
    if len(ts) >= 2 and ad_id:
        w0, w1 = _mmss_to_s(ts[0]), _mmss_to_s(ts[1])
        dels = [r[0] for r in self.q("delivery_report.sqlite", "SELECT delivery_id FROM delivery_report WHERE ad_id=?", (ad_id,))]
        iv = []
        if dels:
            ph = ",".join("?" * len(dels))
            iv = sorted((r[0] / 1000.0, r[1] / 1000.0) for r in
                        self.q("video_segment_metrics.sqlite", f"SELECT segment_start_ms, segment_end_ms FROM video_segment_metrics WHERE delivery_id IN ({ph})", dels))
        merged = []
        for a, b in iv:
            if merged and a <= merged[-1][1] + 0.35:
                merged[-1] = (merged[-1][0], max(merged[-1][1], b))
            else:
                merged.append((a, b))
        if any(a - 0.35 <= w0 and w1 <= b + 0.35 for a, b in merged):
            return True
    texts = [self.ad_copy(ad_id)] if ad_id else []
    if source_id:
        texts.append(self.ad_copy(source_id))
    if any(reference.strip(" .\"'") and reference.strip(" .\"'") in t for t in texts):
        return True
    # a free-text description of an image/frame detail (no timestamp, not quoted copy) is accepted
    # only when the ad is a still image or the text is not a time range.
    return not ts and len(reference) <= 400 and ad_id is not None and not re.search(r"\d+:\d+", reference)


DB.reference_supported = reference_supported
