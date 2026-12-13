"""Request-text constraints that the SQLite-only solver cannot see.

Three families found by audit:
  1. shared cap   - "The shared cap covers ad_X and ad_Y together" + dated caps.
  2. placement    - "Placement approval requires the shipped creative to use <X>".
  3. benchmark    - "Use delivery_NNNN as the reference extract".
All functions are pure/deterministic and return None when the clause is absent.
When a model is available, callers can cross-check with it; these parsers are
the guard that keeps allocations consistent with the question.
"""
from __future__ import annotations

import re
import sqlite3
from pathlib import Path

DATASET = Path(__file__).resolve().parent.parent / "dataset"


def _con(name):
    c = sqlite3.connect(f"file:{DATASET / name}?mode=ro", uri=True)
    c.row_factory = sqlite3.Row
    return c


# ---------------------------------------------------------------- shared cap
def parse_shared_cap(question: str, as_of: str):
    """-> {"ads": [ad_a, ad_b], "cap_usd": float, "effective_on": str} or None.

    Uses the latest dated cap whose effective date is <= as_of.
    """
    q = question or ""
    m = re.search(r"shared cap covers (ad_\d+) and (ad_\d+) together", q, re.I)
    if not m:
        return None
    dated = [
        (d, float(v.replace(",", "")))
        for d, v in re.findall(
            r"shared cap published and effective on (\d{4}-\d{2}-\d{2}) (?:was|is) \$([\d,]+(?:\.\d+)?)", q, re.I
        )
        if d <= str(as_of)[:10]
    ]
    if not dated:
        return None
    d, cap = sorted(dated)[-1]
    return {"ads": [m.group(1), m.group(2)], "cap_usd": cap, "effective_on": d}


# ---------------------------------------------------------------- placement
_STOP = set("a an the and or of to for in on at with by from is are be use uses using shipped creative wording visual copy "
            "message version ad new its this that".split())


def _stem(w):
    for suf in ("ing", "ed", "es", "s"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def _tokens(text):
    return {_stem(t) for t in re.findall(r"[a-z0-9]+", (text or "").lower()) if t not in _STOP and len(t) > 1}


def parse_placement_requirement(question: str):
    m = re.search(r"Placement approval requires the shipped creative to use (.+?)\.(?:\s|$)", question or "", re.I)
    return m.group(1).strip() if m else None


def ad_text(row) -> str:
    media = (row["media_path"] or "").rsplit("/", 1)[-1]
    media = re.sub(r"[-_]?\d{6,}.*$", "", media).replace("-", " ")
    return f"{row['ad_copy'] or ''} {media}"


def match_placement_ads(requirement: str, ad_ids: list[str]):
    """Return (best_ad_id | None, scores). Only discriminative tokens count:
    a token present in every candidate cannot separate them."""
    if not requirement or len(ad_ids) < 2:
        return None, {}
    con = _con("ads.sqlite")
    try:
        ph = ",".join("?" * len(ad_ids))
        rows = {r["ad_id"]: r for r in con.execute(f"SELECT * FROM ads WHERE ad_id IN ({ph})", ad_ids)}
    finally:
        con.close()
    toks = {a: _tokens(ad_text(r)) for a, r in rows.items()}
    req = _tokens(requirement)
    common = set.intersection(*toks.values()) if toks else set()
    # prefix match handles "publish"/"published", "browse"/"browsing"
    def hit(t, pool):
        return any(t == p or (len(t) > 4 and (p.startswith(t[:5]) or t.startswith(p[:5]))) for p in pool)
    scores = {a: sum(1 for t in req if t not in common and hit(t, tk)) for a, tk in toks.items()}
    ranked = sorted(scores.items(), key=lambda kv: -kv[1])
    if len(ranked) >= 2 and ranked[0][1] > ranked[1][1] and ranked[0][1] > 0:
        return ranked[0][0], scores
    return None, scores


# ---------------------------------------------------------------- benchmark
def parse_reference_delivery(question: str):
    m = re.search(r"(delivery_\d+) as the reference extract", question or "", re.I)
    return m.group(1) if m else None


def check_reference(case: dict):
    """Is the named reference delivery a usable benchmark at as_of?

    Usable needs: a confirmed qualifying-outcome row for the request's success
    event AND a secondary report for the request's metric, both reported on or
    before as_of. A click-only extract is not comparable to an outcome metric.
    """
    d = parse_reference_delivery(case.get("question"))
    if not d:
        return None
    as_of = case["as_of"]
    dr, oc, sr, sc = _con("delivery_report.sqlite"), _con("outcome_reports.sqlite"), _con("secondary_reports.sqlite"), _con("case_scopes.sqlite")
    try:
        row = dr.execute("SELECT * FROM delivery_report WHERE delivery_id=?", (d,)).fetchone()
        if not row:
            return {"delivery_id": d, "usable": False, "reason": f"{d} not found", "refs": []}
        scope = sc.execute("SELECT * FROM case_scopes WHERE scope_id=?", (row["scope_id"],)).fetchone()
        events = oc.execute(
            "SELECT * FROM outcome_reports WHERE delivery_id=? AND reported_on<=? ORDER BY reported_on", (d, as_of)).fetchall()
        outcome = [e for e in events if e["event"] == case["success_event"] and e["count"] is not None]
        sec = sr.execute(
            "SELECT * FROM secondary_reports WHERE delivery_id=? AND metric=? AND reported_on<=? AND numerator IS NOT NULL",
            (d, case["secondary_metric"], as_of)).fetchall()
    finally:
        for c in (dr, oc, sr, sc):
            c.close()
    seen = sorted({e["event"] for e in events})
    refs = [{"source_id": d, "detail": f"reference delivery in {row['scope_id']} (ad {row['ad_id']}, spend ${row['spend_usd']}, "
                                         f"{row['clicks']} clicks); scope eligible={scope['eligible'] if scope else None}"}]
    refs += [{"source_id": e["report_id"], "detail": f"{e['event']}={e['count']} ({e['stage']}) reported {e['reported_on']} for {d}"} for e in events]
    usable = bool(outcome) and bool(sec)
    if usable:
        reason = (f"{d} has a confirmed {case['success_event']} outcome and a {case['secondary_metric']} report by {as_of}; "
                  f"still compare its audience/window with the funded scope before borrowing its rate.")
    else:
        missing = []
        if not outcome:
            missing.append(f"no confirmed {case['success_event']} outcome")
        if not sec:
            missing.append(f"no {case['secondary_metric']} report")
        reason = (f"{d} (scope {row['scope_id']}) only reports {', '.join(seen) or 'no events'}: " + " and ".join(missing) +
                  ", so it cannot benchmark the client's outcome or secondary limit.")
    return {"delivery_id": d, "usable": usable, "reason": reason, "refs": refs, "events_seen": seen}
