"""Priced-test feasibility: cost, sample size, result date and fits_deadline.

Design: the LLM only *reads* the signed terms (free text) into a small JSON
schema; every number and date that ends up in the output is then computed
and validated by plain code, so the model cannot invent a deadline verdict.

Drop this file next to main.py / agent_layer.py. See integration notes at the
bottom of the file.
"""
from __future__ import annotations

import json
import math
from datetime import date, timedelta

TERMS_PROMPT = """You read the signed terms of a two-arm marketing test.
Return ONLY JSON with exactly these keys (use null when the text does not say):
{{
  "per_arm_usd": number,            // media price for ONE arm
  "setup_usd": number,              // one-time setup/readout/production fee, 0 if none
  "start_date": "YYYY-MM-DD",       // the date the test starts (test slot / overlay clearance begins)
  "sample_per_arm": integer,        // people each arm must book
  "available_per_arm": integer,     // total people available per arm
  "assigned_per_day": integer,      // people that can be assigned per arm per day
  "review_days": integer,           // days after delivery for fulfilment/claims review
  "result_deadline": "YYYY-MM-DD"   // deadline for the test RESULT stated in the QUESTION (not the decision deadline)
}}
Rules: the year of any date without a year is the year of as_of ({as_of}).
Use the signed terms only; ignore text marked provisional or not approved.
Terms: {terms}
Question: {question}"""

_NUM = ("per_arm_usd", "setup_usd")
_INT = ("sample_per_arm", "available_per_arm", "assigned_per_day", "review_days")
_DATE = ("start_date", "result_deadline")


def _to_date(value):
    try:
        return date.fromisoformat(str(value)[:10])
    except (TypeError, ValueError):
        return None


def validate_terms(raw: dict, as_of: str) -> dict:
    """Coerce the model's JSON into clean types; invalid fields become None."""
    out: dict = {}
    for k in _NUM:
        try:
            v = float(str(raw.get(k)).replace("$", "").replace(",", ""))
            out[k] = v if v >= 0 else None
        except (TypeError, ValueError):
            out[k] = None
    for k in _INT:
        try:
            v = int(float(raw.get(k)))
            out[k] = v if v >= 0 else None
        except (TypeError, ValueError):
            out[k] = None
    base = _to_date(as_of)
    for k in _DATE:
        d = _to_date(raw.get(k))
        # A deadline/start earlier than as_of usually means the model picked the wrong year.
        if d and base and d < base - timedelta(days=1):
            try:
                d = d.replace(year=d.year + 1)
            except ValueError:
                d = None
        out[k] = d
    if out.get("setup_usd") is None:
        out["setup_usd"] = 0.0
    return out


def extract_test_terms(client, reason_texts: list[str], question: str, as_of: str) -> dict:
    """One LLM call -> validated terms dict. Returns {} when nothing usable."""
    prompt = TERMS_PROMPT.format(as_of=as_of, terms=" || ".join(reason_texts)[:3000], question=question)
    raw = client.chat([{"role": "user", "content": prompt}], max_tokens=2000)
    try:
        start, end = raw.index("{"), raw.rindex("}") + 1
        obj = json.loads(raw[start:end])
    except (ValueError, AttributeError):
        return {}
    return validate_terms(obj, as_of)


def compute_timeline(terms: dict):
    """Result date = start + full delivery days + full review days (start is day zero).

    Returns (delivery_days, result_date) or None if a needed term is missing.
    """
    start = terms.get("start_date")
    n, per_day, review = terms.get("sample_per_arm"), terms.get("assigned_per_day"), terms.get("review_days")
    if start is None or not n or not per_day or review is None:
        return None
    delivery_days = math.ceil(n / per_day)
    return delivery_days, start + timedelta(days=delivery_days + review)


def _num(x: float):
    return int(x) if float(x) == int(x) else round(float(x), 2)


def apply_feasibility(comparisons: list, terms: dict, available_usd: float) -> int:
    """Inject cost, sample, timing and fits_deadline into proposed comparisons."""
    if not terms or terms.get("per_arm_usd") is None:
        return 0
    cost = 2 * terms["per_arm_usd"] + (terms.get("setup_usd") or 0.0)
    timeline = compute_timeline(terms)
    deadline = terms.get("result_deadline")
    done = 0
    for c in comparisons or []:
        if c.get("status") != "proposed":
            continue
        c["estimated_cost_usd"] = _num(cost)
        c["available_for_test_usd"] = _num(available_usd)
        c["fits_budget"] = cost <= float(available_usd) + 1e-9
        if terms.get("sample_per_arm"):
            c["sample_per_arm"] = terms["sample_per_arm"]
        if terms.get("available_per_arm") is not None:
            c["available_per_arm"] = terms["available_per_arm"]
        if timeline:
            days, result = timeline
            c["start_date"] = terms["start_date"].isoformat()
            c["delivery_days"] = days
            c["review_days"] = terms["review_days"]
            c["result_date"] = result.isoformat()
            if deadline:  # only when the request gives a deadline for the RESULT
                c["fits_deadline"] = result <= deadline
        done += 1
    return done


# ---------------------------------------------------------------------------
# Integration (main.py, run_case, right after agent_layer.apply_priced_fields):
#
#   import test_feasibility
#   reasons = agent_layer.signed_reasons(cons["limits"], scope_ids, case["as_of"])
#   timed = [t for t in reasons if "arm" in t.lower()]
#   if timed and any(c.get("status") == "proposed" for c in narrative.get("comparisons") or []):
#       terms = test_feasibility.extract_test_terms(client, timed, case["question"], case["as_of"])
#       test_feasibility.apply_feasibility(narrative["comparisons"], terms,
#                                          solved["unallocated_budget_usd"])
#
# Narrative prompt (agent_layer): add the sentence
#   "If the question asks whether a test can be priced or can settle by a date,
#    comparisons MUST contain one proposed entry for it, even when no completed test exists."
# so cases such as case_138 and case_426 (currently comparisons = []) get a proposed test.
