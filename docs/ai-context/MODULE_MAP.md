# MODULE_MAP — hackerrank-orchestrate-december26

> Source of truth for repo structure. Line counts = non-empty (TESTING_GUIDE §1 convention).
> doc-truth.mjs parses the table below: `| \`path\` | number |` — keep the format when editing.
>
> Numbers measured 2026-12-12 from the files on disk. Re-measure after every
> implementation phase and update this file in the same change (Doc Trigger).

## agent — Python 3 stdlib (sqlite3, csv, json) · 814 lines

### `code/main.py` — 814 lines

| File | Lines | Role |
|---|---:|---|
| `code/main.py` | 814 | Entry point + Phase 1/2 core (loaders, metrics, solver, row builder) + Phase 3 CLI (`--smoke-llm`, `--sample-e2e`, `--run` resumable, 4-worker parallel) + review fixes (family-B net projection from signed ad_limits terms, net extraction retry, priced-test injection, feasibility-before-narrative ordering, specific evidence details, per-case failure isolation, request-text constraints: shared caps + placement filtering + benchmark verdicts). |
| `code/agent_layer.py` | 774 | Phase 3: evidence packet (briefs/AB/ads/segments + enforced request-text constraints), NVIDIA LLM client (env config, 429 backoff, budget guard, thread-local usage accounting), narrative verifier + normalization + internal-word scrubbing + segment-coverage checks, net-unit extraction, priced-test parser from question + signed reasons, slot-inventory parser/feasibility, sanitized traces with in/out token split. |
| `code/constraints.py` | 123 | Request-text constraints (from external audit patch): shared-cap parsing by effective date, placement-requirement ad matching, reference-delivery benchmark usability check. |
| `code/test_feasibility.py` | 128 | Priced-test feasibility: LLM reads signed terms to JSON, code computes cost/result date/fits_deadline deterministically (integrated for timed cases). |
| `code/writer.py` | 41 | CSV writer: exact header, LF, UTF-8, compact single-line JSON cells. |

## evaluator — Python 3 stdlib · 397 lines

### `code/evaluation/main.py` — 397 lines

| File | Lines | Role |
|---|---:|---|
| `code/evaluation/main.py` | 397 | Phase 4 + review upgrades: deterministic evaluator (recompute incl. family-B, caps, evidence registry, priced-field, fits_deadline arithmetic and creative-reference coverage checks, independent request-text checks, trace cross-checks), writes `evaluation/evaluation.md` + `evaluation/usage_report.md` (token split summed from traces). |
| `code/evaluation/independent_checks.py` | 47 | Independent checks not derived from the agent solver: shared cap, placement, rationale-vs-allocation, benchmark citation/verdict. |

## Repo layout (not counted by doc-truth)

| Path | Role |
|---|---|
| `dataset/` | Kickoff inputs (read-only): 500 scored + 37 sample requests, 30 briefs, 8 SQLite DBs, `media/` (88 files) |
| `docs/IMPLEMENTATION_ROADMAP.md` | Phase-by-phase build plan + open decisions |
| `docs/ai-context/` | Agent context docs (this folder) |
| `docs/agents/` | Issue-tracker + triage-label conventions (kit) |
| `scripts/` | Dev harness: `verify.mjs`, `doc-truth.mjs`, evaluation helpers (kit) |
| `.claude/agents/`, `.claude/skills/` | Role cards + skills adopted from engineering-kit (dev-time only; not in `code.zip`) |
| `drafts/` | Agent working memory (gitignored) |
| `log.txt` | Append-only contest development transcript (gitignored, submitted in `chat_transcript.zip`) |

## Conventions
- Line counts: non-empty lines (`git ls-files` + count non-empty lines)
- Numbers use dot thousands-separators: "5.670" = 5670
- This table is parsed by doc-truth.mjs — new rows must carry MEASURED numbers
