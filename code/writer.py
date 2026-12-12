"""CSV writer for output.csv (exact header, LF, UTF-8, compact JSON cells)."""

from __future__ import annotations

import csv
import json
from pathlib import Path

HEADER = [
    "case_id",
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
    "rationale",
]
JSON_FIELDS = [
    "allocations_json",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
]


def _compact(value) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def row_cells(row: dict) -> dict:
    cells = {}
    for field in HEADER:
        value = row.get(field)
        if field in JSON_FIELDS:
            cells[field] = _compact(value if isinstance(value, list) else [])
        elif value is None:
            cells[field] = ""
        else:
            cells[field] = value
    return cells


def write_rows(rows: list[dict], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow(row_cells(row))
