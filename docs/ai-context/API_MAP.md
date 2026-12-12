# API_MAP — hackerrank-orchestrate-december26

> This project has no HTTP API. This file maps the two real surfaces instead:
> (1) the input data sources the agent reads, and (2) the output contract it must write.

## 1. Input sources (read-only, under `dataset/`)

| Source | Key fields | Used for |
|---|---|---|
| `marketing_requests.csv` (500 scored) | `case_id`, `campaign_id`, `question`, `as_of`, `budget_usd`, `objective`, `success_event`, `secondary_metric`, `secondary_operator`, `secondary_limit_pct` | One plan row per request |
| `sample_marketing_requests.csv` + `sample_output.csv` (37) | same request fields + worked `output.csv` rows | Regression fixture for the evaluator |
| `campaign_briefs/*.md` (30) | goal, qualifying outcome, budget, deadline | Brief retrieval per `campaign_id` |
| `case_scopes.sqlite` | `scope_id`, `case_id`, `eligible`, `max_spend_usd` | Where money may go, scope caps |
| `delivery_report.sqlite` | `delivery_id`, `scope_id`, `ad_id`, `spend_usd`, impressions/clicks | Spend basis for metrics |
| `outcome_reports.sqlite` | `delivery_id`, `event`, `count`, `reported_on`, `settles_on` | Qualifying outcomes by cutoff |
| `secondary_reports.sqlite` | `delivery_id`, `metric`, `numerator`, `denominator`, `reported_on`, `settles_on` | Secondary rate + limit check |
| `ad_limits.sqlite` | `scope_id`, `ad_id`, `max_spend_usd`, `effective_on` | Ad-level caps (second cap layer) |
| `ads.sqlite` + `media/` | `ad_id`, `ad_copy`, `cta`, `media_path`, `ad_source` | Creative inspection, peer growth |
| `ab_tests.sqlite` | `comparison_id`, `arm_id`, `delivery_id`, `changed_element`, `held_fixed`, `reported_on` | Completed comparisons |
| `video_segment_metrics.sqlite` | `delivery_id`, `segment_start_ms/end_ms`, playbacks, `cta_clicks` | Video creative evidence |

Time rule for every report-type source: usable only if available by the
request `as_of`. Auth/rate-limit columns of the old template do not apply.

## 2. Output contract (`output.csv`, repo root)

Header (exact, from `dataset/output.csv`):
`case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale`

- 500 data rows, one per scored `case_id`; `_json` cells are arrays of objects
  (`[]` when empty); compact single-line JSON; UTF-8; LF line endings.
- `null` = pending/unavailable value; `0` = measured zero. Never conflate.
- Field shapes per column: `dataset/output_json.md` (authoritative examples).
- `allocations_json` item: `{"ad_variant_id", "scope": {"scope_id"}, "allocation_usd"}`.
- `decision_metrics_json` item: primary + secondary with `name/value/unit/status`;
  secondary adds `operator`, `limit`, `meets_limit` (true/false/null).
- `comparisons_json`: `status` is `analyzed` (completed test, real IDs) or
  `proposed` (`comparison_id: null`, `decision_rule`, plus
  `estimated_cost_usd`/`available_for_test_usd`/`fits_budget`/`fits_deadline`
  when the request prices or deadlines a test).
- `evidence_refs_json`: `{"source_id", "detail"}` per claim the plan relies on.

## Conventions

- Rate limit / auth scheme: N/A (offline batch). Model-provider rate limits,
  if a provider is adopted, are handled in `code/` config (`.env`) and counted
  in `evaluation/usage_report.md` — never hardcoded credentials.
- Generation rule: `output.csv` is written only by running `python code/main.py`;
  hand-editing rows is forbidden (`SUBMISSION.md`).
