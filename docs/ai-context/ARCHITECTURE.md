# ARCHITECTURE — hackerrank-orchestrate-december26

> Overall architecture. Fill in as the code takes shape — don't write it upfront.
> Project facts below were measured from `dataset/` on 2026-12-12 (see TESTING_GUIDE §1
> for how to re-measure). Sections describing the agent runtime describe the planned
> design in `docs/IMPLEMENTATION_ROADMAP.md` and are marked PLANNED until code exists.

## 1. Stack & Apps

- **agent** (`code/`): Python stdlib batch agent. Reads the supplied kickoff inputs under
  `dataset/` (read-only) and writes exactly one plan row per scored request to
  `output.csv` at the repo root. Entry point: `python code/main.py` (0 lines today).
- **evaluator** (`code/evaluation/`): Python stdlib checks over the agent run and its
  traces; writes `evaluation/evaluation.md` (one verdict per scored case) and
  `evaluation/usage_report.md` (tokens/costs) inside `code/evaluation/`.
- Dev harness (not part of the submission runtime): Node scripts under `scripts/`
  (`verify.mjs`, `doc-truth.mjs`) driven by `kit.config.json`.
- Chat language with the owner: Vietnamese. Technical artifacts (code, prompts, reports):
  English.

## 2. Services & Modules (PLANNED — hybrid design)

1. **Evidence tools** — deterministic loaders over the SQLite DBs and briefs:
   brief by `campaign_id`, scopes (`case_id`, eligibility, caps), deliveries by
   `scope_id`/`ad_id`, outcome reports by delivery + event, secondary reports,
   ad limits, completed A/B tests, video segment metrics, ad catalog + media paths.
   Every record returned carries its `source_id` for `evidence_refs_json`.
2. **Metric engine** — computes primary metric per objective
   (`cost_per_outcome` = pooled spend / qualifying outcomes,
   `max_confirmed_outcomes`, `net_value` with the signed contribution /
   `outcome_value_usd` − `incentive_cost_usd` stated in the request) and the
   secondary rate (numerator/denominator × 100) with its `status`
   (confirmed / pending / partial_window / unavailable / projected) judged
   against the case `as_of` cutoff.
3. **Solver + verifier** — ranks eligible (ad, scope) pairs, enforces both caps
   (scope `max_spend_usd` and the applicable `ad_limits` row), the secondary
   operator/limit, and budget reconciliation
   (`unallocated_budget_usd` = budget − rollout allocations only; proposed-test
   cost is reported separately and never deducted).
4. **LLM/VLM agent layer** — consumes the deterministic evidence packet and the
   request question; interprets narrative constraints, inspects creatives
   (copy, image, video timestamps), drafts creative recommendations, A/B
   findings or proposals, and the rationale. It must not invent numbers:
   metrics and amounts come from layers 2–3 and are validated before writing.
   IMPLEMENTED (Phase 3): `code/agent_layer.py` — packet from tools only,
   NVIDIA inkling-2-mini client (`.env`, budget guard), strict verifier
   (allocations locked, citation subset, net-value arithmetic), fail-soft
   skeleton fallback per case. Sample e2e: allocations stayed 37/37,
   fallbacks 0/37.
5. **Evaluator** — deterministic checks (coverage, schema, budget/caps,
   eligibility, metric recomputation, cutoff statuses, evidence IDs exist),
   regression against the 37 worked sample plans, and an LLM-judge sample
   for rationale/comparison quality. See EVALUATION_GUIDE.md.

## 3. Data Layer (schema, DB convention)

All kickoff inputs are read-only (`AGENTS.md` rule). Measured 2026-12-12:

| Source | Rows | Grain / key |
|---|---:|---|
| `dataset/marketing_requests.csv` | 500 scored requests (+ 37 samples in `sample_marketing_requests.csv`) | `case_id` |
| `dataset/campaign_briefs/*.md` | 30 briefs | `campaign_id` |
| `dataset/case_scopes.sqlite` → `case_scopes` | 1.239 | `scope_id`, scoped by `case_id` |
| `dataset/delivery_report.sqlite` → `delivery_report` | 2.155 | `delivery_id`, joins `scope_id` + `ad_id` |
| `dataset/outcome_reports.sqlite` → `outcome_reports` | 4.571 | `report_id`, by `delivery_id` + `event` |
| `dataset/secondary_reports.sqlite` → `secondary_reports` | 2.193 | `report_id`, by `delivery_id` + `metric` |
| `dataset/ad_limits.sqlite` → `ad_limits` | 792 | `limit_id`, by `scope_id` + `ad_id` |
| `dataset/ads.sqlite` → `ads` | 221 | `ad_id`; `ad_source` separates campaign vs peer ads |
| `dataset/ab_tests.sqlite` → `ab_tests` | 210 | `comparison_id` + `arm_id` + `delivery_id` |
| `dataset/video_segment_metrics.sqlite` | 594 | `segment_report_id`, by `delivery_id` + timestamp window |
| `dataset/media/` | 88 files (`.jpg`, `.mp4`, 22,33 MB total, max 3,6 MB) | referenced by `ads.media_path`; **tracked via Git LFS** (`.gitattributes`, patterns `dataset/media/**/*.mp4|jpg`) — clones need `git lfs pull`; history before the LFS commit keeps plain blobs (no history rewrite, by design) |

Join path (per `problem_statement.md`): request → `case_id` scopes →
`scope_id` deliveries → `ad_id` catalog; each delivery ID joins its own
outcome/secondary reports. Time rule: evidence is usable only when available
by the request `as_of` (`reported_on <= as_of`; settlement via `settles_on`).

## 4. API Surface

No HTTP API. The surface is: (a) the CLI entry points above, and (b) the
`output.csv` contract (8 columns, exact header in `dataset/output.csv`;
per-column JSON shapes in `dataset/output_json.md`). See API_MAP.md.

## 5. Security (auth, secrets, rate limits)

- No auth, no server. API keys (if an LLM provider is added) live only in an
  untracked `.env` at the repo root; never in `code/`, `log.txt`, traces, or
  `code.zip` (see `.gitignore`).
- All model calls must be counted by instrumentation for `usage_report.md`;
  sampling/caching decisions that change coverage must be documented in the
  solution README inside `code/`.

## 6. Integrations

- Optional LLM/VLM provider for the agent layer and evaluator judge:
  **not yet chosen** (open decision, see `docs/IMPLEMENTATION_ROADMAP.md`).
- Orchestrate MCP upload is optional; manual browser upload uses the same
  three artifacts (`SUBMISSION.md`).

## 7. Known Limits & Constraints

- `code/main.py` and `code/evaluation/main.py` are empty placeholders today;
  nothing in §2 exists until the roadmap phases land.
- `output.csv` must be produced by running the solution — never hand-edited
  (`SUBMISSION.md`); fix the code and rerun.
- Windows console defaults block UTF-8 output (see KNOWN_TRAPS #1); all file
  writers must use UTF-8 + LF explicitly.
