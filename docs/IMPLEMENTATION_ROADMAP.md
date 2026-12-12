# Implementation Roadmap — HackerRank Orchestrate Dec-26

> Tracking file for the build. Tick `[x]` as phases land; add dated notes for
> decisions and blockers instead of rewriting history. Owner chat: Vietnamese;
> code/prompts/reports: English. Contest contract: `problem_statement.md` +
> `SUBMISSION.md` + `dataset/output_json.md` (authoritative over this file).

Last updated: 2026-12-12

## Status snapshot (measured 2026-12-12)

- Repo: `main` branch, no commits yet; starter files untracked.
- `code/main.py` = 0 lines, `code/evaluation/main.py` = 0 lines (placeholders).
- Dataset complete: 500 scored requests, 37 samples with worked outputs,
  30 briefs, 88 media files, 8 SQLite DBs (row counts in
  `docs/ai-context/ARCHITECTURE.md` §3).
- Dev harness adopted from `engineering-kit` v0.6.0 (`--adopt`, 547 files):
  `docs/ai-context/*` configured for this project, `kit.config.json` set with
  `doc-truth` + `python-compile` gates, `.gitignore` covers `drafts/` and all
  submission artifacts, `AGENTS.md` carries the kit Workflow Contract plus
  "Project rules — Orchestrate Dec-26" §10.
- `log.txt` created per `AGENTS.md` (session start + turn entries).
- No agent/evaluator code exists yet — every "PLANNED" command below will
  fail or no-op until its phase lands. Do not report them as passing.

## Phase 0 — Setup & harness ✅ (2026-12-12)

- [x] Read contest contract (`problem_statement.md`, `SUBMISSION.md`,
      `agent_trace_instructions.md`, `dataset/output_json.md`)
- [x] Profile dataset (schemas, row counts, sample-output patterns,
      objective mix: 418 cost_per_outcome / 52 net_value / 30 max_confirmed)
- [x] Create `log.txt` with session-start entry; append per-turn entries
- [x] Adopt `engineering-kit` v0.6.0 via `--adopt --dry-run` → `--adopt`
- [x] Configure `docs/ai-context/*` for this project (measured facts;
      FRONTEND/UI marked N/A) + `PRODUCT.md`, `GLOSSARY.md`, `DESIGN.md`
- [x] Configure `kit.config.json` (apps: agent/evaluator; gates: doc-truth,
      python-compile; claims: MODULE_MAP line counts)
- [x] `.gitignore`: `drafts/`, `/output.csv`, zips, `log.txt`,
      `agent-trace/`, `code/traces/` (dataset stays tracked, read-only)
- [x] Create `drafts/` (+ `drafts/plans/` for Workflow Contract plans)
- [x] Append project-specific rules to `AGENTS.md`; fill `.claude/agents/`
      markers/scopes for this repo (FE/mobile = N/A, not staffed)
- [x] `node scripts/verify.mjs` green (see §Verification log)
- [x] Import upgraded workflow/agent patterns (adapted): `verify.mjs`
      `--fast` warning + cross-platform cmd resolve, `pytest` skill,
      `opencode.json`, `CLAUDE.md` bootstrap, `.agent/rules/` router +
      `.agent/workflows/` (plan/orchestrate/debug/test/status), roles
      `orchestrator`/`gardener`/`evidence-engineer`/`evaluator-engineer`,
      AGENTS workflow-upgrades section (Activation Report, hierarchical
      plan, QA sign-off + status sync, Doc Trigger), BEHAVIORAL §4–5,
      VERIFICATION_HARNESS domain-verifier pattern, hard-constraints doc
- [x] Verify submission deadline (2026-12-13 19:30 VN) — see Open decisions #3

## Phase 1 — Evidence tools + metric engine ✅ core (2026-12-12) — 1 bullet deferred to Phase 3

> Heading marked core-complete: loaders/cutoff/secondary/reproduce/counts are
> done and validated (270/270 metrics). The single unchecked bullet below
> (primary metrics for `net_value` cases whose unit value is stated only in
> the question text, not in `outcome_value_usd`) needs language extraction
> and therefore belongs to Phase 3 — that is why Phase 1 was not fully ticked.

Goal: deterministic core that can reproduce sample case_01 by hand-check.

- [x] Loaders (read-only, `mode=ro`): scopes by `case_id`, deliveries by
      `scope_id`/`ad_id`, outcomes, secondaries (briefs/AB/media loaders in Phase 2/3)
- [x] Cutoff logic: latest `reported_on <= as_of` snapshot wins (replace, not
      sum); NULL count/numerator = pending; statuses confirmed/pending/unavailable
      validated on samples (partial_window/projected not observed in samples)
- [x] Primary metrics per objective (pooled spend ÷ qualifying outcomes;
      net_value with signed contribution / outcome_value − incentive)
      — cost/max/net-with-`outcome_value_usd` validated 270/270; question-stated
      signed contributions extracted in Phase 3 (6 scored cases extracted;
      non-extractable cases remain unavailable-primary deterministically)
- [x] Secondary rate + operator-aware limit check (`<=` and `>=`);
      `null` vs `0` semantics locked by sample validation (270/270)
- [x] Reproduce case_01 worked numbers (video $6 @12% fail ≤10% limit;
      text $9 @4% pass; Seattle text pending) from raw DB rows — and all 37
      sample metric entries (270/270 primary + secondary, eligible scopes only)
- [x] Update MODULE_MAP/TESTING_GUIDE counts from measurements; verify green

## Phase 2 — Solver/verifier + sample regression ✅ (2026-12-12, branch `solution`, uncommitted)

- [x] Allocation solver: eligible scopes only; rank by primary among
      secondary-passers (cost asc; net_value per-dollar desc; max desc);
      SHARED remaining scope capacity + effective ad-limit cap; remainder to
      `unallocated_budget_usd`
- [x] Row builder (`build_row`): allocations/metrics/evidence refs from real
      report IDs + deterministic rationale skeleton; creative/comparisons
      narrative fields = Phase 3. Scored-run CSV writer lands in Phase 3/4.
- [x] Sample regression: `--sample-metrics` 270/270, `--sample-alloc` 37/37
      exact (amounts + unallocated), `--sample-rows` 37/37
- [x] Iterated until diffs zero: fixed per-candidate scope-cap bug (shared
      capacity), net_value per-dollar ranking (case_12), allocation list
      order treated as set (worked order is per-question narrative)
- [x] Gates added to `kit.config.json`: `sample-metrics`, `sample-alloc`,
      `sample-rows` (run under `node scripts/verify.mjs`)

## Phase 3 — LLM/VLM agent layer ✅ (2026-12-12, branch `solution`, uncommitted)

Provider decided: NVIDIA `thinkingmachines/inkling-2-mini` (image+text in, text out),
key in `.env`, budget cap USD 20. Scored run: 500 rows, fallbacks 0/500,
516 calls, 1,006,725 in / 499,363 out tokens. Schema QA: header exact, 500/500
coverage, LF/no BOM, all JSON cells parse, budget reconciliation 500/500.
Plan: `drafts/plans/121226_02_done/` (renamed on completion).

- [x] Evidence-packet builder per case (tools output only; no free DB access)
- [x] Structured agent output matching `dataset/output_json.md` shapes;
      deterministic verifier rejects invented IDs/amounts before writing
      (allocations locked to solver; citation subset; shape normalization)
- [x] Creative inspection path: ads copy/CTA, JPG image input when question-relevant,
      video segments with timestamps — only where relevant (51/500 rows have creative recs)
- [x] Comparisons: `analyzed` for completed tests (real IDs) and `proposed`
      with `decision_rule` (+ cost/deadline fields when present) — 171/500 rows
      (95 analyzed + 119 proposed entries)
- [x] Scored traces per case (model calls, tokens delta, fallback flag, full row)
      under `code/traces/` (gitignored; shipped inside `code.zip` at packaging)
- [ ] Prompt + skill/workflow changes evaluated baseline-vs-treatment on the
      sample set (`docs/ai-context/SKILL_EVAL.md`), ≥3 runs if non-deterministic

## Phase 4 — Full run, evaluator, packaging ✅ (2026-12-12) — upload pending owner

- [x] Full scored run → root `output.csv` (500 rows); schema/coverage check (Phase 3 run + QA probe)
- [x] Evaluator (`code/evaluation/main.py`): deterministic checks per
      FEATURE_MAP invariants (recompute solver/metrics, caps, evidence registry,
      trace cross-checks); LLM narrative quality assessed via sample-e2e diff report
- [x] `code/evaluation/evaluation.md`: one verdict per scored `case_id` (500/500 PASS)
- [x] `code/evaluation/usage_report.md`: from final-run instrumentation
      (NVIDIA inkling-2-mini, 516 calls, 1,006,725 in / 499,363 out tokens, $0.00 free endpoint)
- [x] Solution README inside `code/`: setup + reproduce commands +
      comparison/evaluator explanation + nondeterminism notes
- [x] Package `code.zip` from staged `code/` (no venvs/secrets/dataset;
      500 scored traces included); extract to a clean dir and rerun the
      documented sample commands (pass; evaluator correctly reports
      MISSING ARTIFACT output.csv when the separate CSV is absent)
- [x] Export OpenCode session(s) → `agent-trace.zip`; build
      `chat_transcript.zip` = `log.txt` + `agent-trace.zip`; verify listings
      (export is a packaging-time snapshot; the live session continues after)
- [ ] Upload (manual browser XOR Orchestrate MCP — same 3 files), then
      complete the 30-min AI interview (camera on)

## Phase 5 — Interview prep ⬜

- [ ] Walkthrough story: hybrid architecture, cutoff/caps/pending traps,
      net_value handling, A/B analyzed-vs-proposed discipline
- [ ] Admit limits honestly: where the agent is deterministic, where the
      model decides, what the evaluator caught and changed

## Open decisions (owner)

1. **LLM/VLM provider + budget for the 500-case run** — OPEN. Options:
   OpenAI / Anthropic / Gemini / OpenRouter (incl. free tiers) / owner-key
   CLI. Blocks Phase 3 design + `usage_report.md` format. Key (when chosen)
   goes in repo-root `.env` only.
2. **First commit** — repo has no commits yet. Owner word required
   (AGENTS.md Workflow Contract #3); suggested split: contest starter as-is,
   then harness/config, then code phases.
3. **Submission deadline** — VERIFIED 2026-12-12 against HackerRank's official
   Orchestrate help article: challenge ends **2026-12-13 12:30 UTC
   (= 19:30 on 2026-12-13, Vietnam time)**; AI interview closes 13:30 UTC
   (= 20:30 VN) the same day. Owner's own check ("tối mai") matches. Results
   2026-12-15. Scoring weights (help article): code ZIP 30% · output 30% ·
   AI interview 30% · chat transcript 10%. Packaging must finish with buffer
   before 19:30 VN on 2026-12-13 — plan to submit/interview early.

## Verification log

- 2026-12-12: dataset profile — 500 scored / 37 sample requests; objectives
  418/52/30; DB row counts recorded in ARCHITECTURE §3; sample stats:
  allocations 0–3 per case (13×1, 20×2, 2×3, 2×0), creative+comparisons
  present in 7/37, secondary confirmed 206 / pending 64.
- 2026-12-12: `node scripts/verify.mjs` — see final report in `log.txt`
  turn entry (doc-truth + python-compile gates).
- 2026-12-12: deadline verified (official HackerRank help article):
  challenge ends 2026-12-13 12:30 UTC = 19:30 VN; interview closes 20:30 VN.
- 2026-12-12: first commit `4397e4a` pushed to `origin/main`
  (688 files, harness Phase 0); working tree clean after push.
