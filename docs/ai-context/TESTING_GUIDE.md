# TESTING_GUIDE — hackerrank-orchestrate-december26

> **What goes here:** current test counts + exact commands to reproduce them. **How to fill:** run your suites, replace every MEASURE with the measured number, and document one canonical command per suite; `doc-truth.mjs` fails when numbers drift from reality.

## 1. Current counts (measured 2026-12-12)

| Suite | Count | Source |
|---|---:|---|
| Test files under `code/` (`test_*.py` / `*_test.py`) | 0 | `Get-ChildItem -Recurse -Include test_*.py,*_test.py code` |
| Non-empty lines in `code/main.py` | 915 | Python `splitlines()` over the file (Phase 1+2 core + Phase 3 CLI + refinalize/redo-fallbacks) |
| Non-empty lines in `code/agent_layer.py` | 936 | same measurement (Phase 3 packet/LLM/verifier + multi-image creative + frame fallback) |
| Non-empty lines in `code/constraints.py` | 123 | same measurement (request-text constraints) |
| Non-empty lines in `code/evaluation/independent_checks.py` | 47 | same measurement (independent evaluator checks) |
| Non-empty lines in `code/test_feasibility.py` | 126 | same measurement (priced-test feasibility) |
| Non-empty lines in `code/writer.py` | 41 | same measurement (CSV writer) |
| Non-empty lines in `code/evaluation/main.py` | 379 | same measurement (three-axis independent evaluator) |
| Non-empty lines in `code/evaluation/reference.py` | 212 | same measurement (independent SQLite recomputation) |
| Scored requests in `dataset/marketing_requests.csv` | 500 | CSV row count (minus header) |
| Sample requests with worked outputs | 37 | `sample_marketing_requests.csv` / `sample_output.csv` row counts |
| Campaign briefs | 30 | files under `dataset/campaign_briefs/` |
| Media files | 88 | `.jpg` + `.mp4` under `dataset/media/` |

Dataset row counts per SQLite table are recorded in ARCHITECTURE.md §3
(measured 2026-12-12). No agent/evaluator code exists yet, so the only
runnable checks today are the two gates in kit.config.json.

## 2. How to run

```powershell
# Dev gates (must pass before claiming any change done)
node scripts/verify.mjs --list   # show configured gates
node scripts/verify.mjs          # doc-truth + python-compile
node scripts/doc-truth.mjs       # docs numbers vs reality only

# Phase 1+2 (exist, also wired as verify gates): metrics 270/270, allocations 37/37, rows 37/37
python code/main.py --sample-metrics
python code/main.py --sample-alloc
python code/main.py --sample-rows
# Phase 3 (exists): LLM smoke (1 call), sample end-to-end (37 calls, allocations must stay 37/37), scored run
python code/main.py --smoke-llm
python code/main.py --sample-e2e
python code/main.py --run            # 500 scored -> .\output.csv (resumable via code/traces/)
# PLANNED commands (do not exist until the roadmap phases land — do not report them as passing)
python code/main.py --sample     # run the 37 sample requests end-to-end (Phase 2)
python code/main.py              # full scored run -> .\output.csv (500 rows)
python code/evaluation/main.py   # evaluator -> code/evaluation/evaluation.md + usage_report.md
```

## 3. Test-writing conventions

- Metric-engine changes must be checked against the 37 worked sample plans
  first (case IDs listed per failure), then against the full 500-run checks
  in EVALUATION_GUIDE.md. Never edit `sample_output.csv` to force a pass.
- Every number asserted in a test must come from a real artifact
  (DB row, report ID, CSV row) — see EXPLAIN_THE_NUMBER.md.
- Writer changes must verify the output contract: exact header, 500 rows,
  LF endings, compact single-line JSON per cell, `null` vs `0` semantics.
