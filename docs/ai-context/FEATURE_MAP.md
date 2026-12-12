# FEATURE_MAP — hackerrank-orchestrate-december26

This map lists the behaviors an agent must not silently break. It is the behavior contract for verification.

Fill this before the first behavior-facing change. A missing row is a process gap; it is not a PASS.

---

## How to use

1. Every changed behavior must point to one row here.
2. If the change adds a new invariant, add the row in the same PR.
3. If the change intentionally changes an invariant, link the owner-approved plan that authorized it.
4. Do not claim regression-free if a row is unverified.

---

## Feature map

| Behavior invariant | Authority / source of truth | Failure mode | Verification signal | One-way-door? |
|---|---|---|---|---|
| Output has exactly 500 data rows, one per scored `case_id`, exact header | `problem_statement.md` §Required Output; `dataset/output.csv` | missing/duplicated case rows | schema check in evaluator (`code/evaluation/main.py`, PLANNED) | No |
| Budget reconciles: `unallocated_budget_usd` = request budget − Σ rollout allocations (test cost never deducted) | `problem_statement.md:34`; `dataset/output_json.md` | unallocated drifts from allocations | arithmetic check per row in evaluator | No |
| Only eligible scopes are funded; allocations respect BOTH scope cap and effective ad limit | `case_scopes` + `ad_limits` tables | over-cap or ineligible placement funded | cap/eligibility check per allocation | No |
| No evidence after `as_of` is treated as confirmed; pending/unavailable = `null`, measured zero = `0` | outcome/secondary `reported_on`/`settles_on` vs `as_of`; KNOWN_TRAPS #4 | future report leaks into metrics; pending shown as pass | metric recomputation + status check per case | No |
| Secondary limit enforced with the request's own operator (`<=` or `>=`); `meets_limit` null when unknowable | request fields `secondary_operator`/`secondary_limit_pct` | floor treated as ceiling (or ignored) | operator-aware recompute in evaluator | No |
| Primary metric counts the request's `success_event` qualifying outcomes from the same cohort as spend | brief measurement definition + question wording | clicks/installs counted instead of qualifying outcomes | sample regression on the 37 worked plans | No |
| Every claim cites a real `source_id` (report/comparison/segment/scope/limit) in `evidence_refs_json` | `dataset/output_json.md` §evidence_refs_json | invented or dangling citations | source-ID existence check across all DBs | No |
| Completed A/B tests are reported `analyzed` with real comparison/arm IDs; proposed tests carry `decision_rule` (+ cost/deadline fields when priced) | `ab_tests` table; `problem_statement.md:26-40` | proposed test presented as completed (or vice versa) | comparisons check in evaluator | No |
| `dataset/` inputs are never mutated; `output.csv` is written only by running the code | `AGENTS.md`; `SUBMISSION.md` | hand-edited rows; modified kickoff inputs | git status on `dataset/`; rerun reproducibility | Yes (submission integrity) |
| No secrets (API keys, `.env`) in `code/`, `log.txt`, traces, or any submission zip | `SUBMISSION.md`; `.gitignore` | credential leak into `code.zip` | pre-zip scan before packaging | Yes |

---

## Required sections to fill

- Critical user-visible behaviors
- Data correctness invariants
- Security/authorization invariants
- External contract invariants: API shape, CLI output, file format, schedule
- Fail-closed states: what must refuse instead of guessing

---

## Enforcement

- Every critical invariant should have at least one deterministic check: unit test, integration test, lint rule, or gate.
- If an invariant has no mechanical check yet, record it as an explicit gap in `CORRECT_REFLECT_LOOP.md`.
- Feature Map entries must be updated when behavior changes; do not leave stale rows.

---

## Verification entry point

Point to the deterministic command that checks these invariants:

```powershell
python code/main.py --sample-metrics  # EXISTS: 270/270 primary+secondary vs worked samples
python code/main.py --sample-alloc    # EXISTS: 37/37 allocations+unallocated vs worked samples
python code/main.py --sample-rows     # EXISTS: full-row round-trip on samples
python code/evaluation/main.py        # PLANNED (Phase 4): schema/budget/caps/cutoff/citation checks over output.csv + traces
node scripts/verify.mjs               # available today (doc-truth, python-compile, sample gates)
```

If the command is missing or artifacts are missing, report `MISSING ARTIFACT`, never PASS.