"""Checks that do NOT reuse the agent's solver for the thing being judged.

Each returns a list of failure strings for one (case, output-row).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import constraints  # noqa: E402


def check_shared_cap(case, allocs):
    cap = constraints.parse_shared_cap(case.get("question"), case["as_of"])
    if not cap:
        return []
    total = sum(float(a["allocation_usd"]) for a in allocs if a["ad_variant_id"] in cap["ads"])
    if total > cap["cap_usd"] + 0.011:
        return [f"shared cap ${cap['cap_usd']:g} (effective {cap['effective_on']}) on {cap['ads']} exceeded: ${total:g} allocated"]
    return []


def check_placement(case, allocs, metrics):
    req = constraints.parse_placement_requirement(case.get("question"))
    if not req:
        return []
    ads = sorted({m["ad_variant_id"] for m in metrics})
    best, _ = constraints.match_placement_ads(req, ads)
    if best:
        wrong = [a["ad_variant_id"] for a in allocs if a["ad_variant_id"] != best]
        if wrong:
            return [f"placement requires '{req}' (ad {best}) but funds {sorted(set(wrong))}"]
    return []


def check_rationale_consistency(case, row_alloc, rationale):
    funded = {a["ad_variant_id"] for a in row_alloc}
    m = re.match(r"\s*(?:Fund|Recommend funding|Allocate to)\s+(ad_\d+)", rationale or "")
    if m and funded and m.group(1) not in funded:
        return [f"rationale says fund {m.group(1)} but allocations fund {sorted(funded)}"]
    return []


def check_benchmark(case, evidence_refs, rationale):
    b = constraints.check_reference(case)
    if not b:
        return []
    out = []
    ids = {r.get("source_id") for r in evidence_refs}
    if b["delivery_id"] not in ids:
        out.append(f"reference {b['delivery_id']} not cited in evidence_refs")
    says_usable = re.search(r"\byes\b|\busable benchmark|\bis usable|\bare usable", rationale or "", re.I) and not re.search(r"not (a )?usable|unusable", rationale or "", re.I)
    if not b["usable"] and says_usable:
        out.append(f"rationale calls {b['delivery_id']} usable but it has no matching outcome/secondary report")
    return out
