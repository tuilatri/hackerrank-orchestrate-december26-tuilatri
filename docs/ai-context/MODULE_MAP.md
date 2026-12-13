# MODULE_MAP — hackerrank-orchestrate-december26

> Source of truth for repo structure. Line counts = non-empty (TESTING_GUIDE §1 convention).
> doc-truth.mjs parses the table below: `| \`path\` | number |` — keep the format when editing.
>
> Numbers measured 2026-12-12 from the files on disk. Re-measure after every
> implementation phase and update this file in the same change (Doc Trigger).

## agent — Python 3 stdlib (sqlite3, csv, json) · 915 lines

### `code/main.py` — 915 lines

| File | Lines | Role |
|---|---:|---|
| `code/main.py` | 915 | Entry point + Phase 1/2 core (loaders, metrics, solver, row builder) + Phase 3 CLI (`--smoke-llm`, `--sample-e2e`, `--run` resumable, 4-worker parallel, `--redo-fallbacks`) + review fixes (family-B net projection, priced-test injection, feasibility ordering, per-case failure isolation, request-text constraints: shared caps + placement + benchmark verdicts, fallback/creative refinalization on resume). |
| `code/agent_layer.py` | 949 | Phase 3: evidence packet (briefs/AB/ads/segments with ad-id/playback grounding + enforced request-text constraints), NVIDIA LLM client (env config, 429 backoff, budget guard, thread-local usage accounting), narrative verifier + scrubbing, net-unit extraction, priced-test parser, slot-inventory parser/feasibility, multi-image creative inspection (funded ads first, video frame via system ffmpeg or bundled imageio_ffmpeg), deterministic creative/comparison backfill, sanitized traces with in/out token split. |
| `code/constraints.py` | 123 | Request-text constraints: shared-cap parsing by effective date, placement-requirement ad matching, reference-delivery benchmark usability check. |
| `code/test_feasibility.py` | 126 | Priced-test feasibility: LLM reads signed terms to JSON, code computes cost/result date/fits_deadline deterministically (integrated for timed cases). |
| `code/writer.py` | 41 | CSV writer: exact header, LF, UTF-8, compact single-line JSON cells. |

## evaluator — Python 3 stdlib · 379 lines

### `code/evaluation/main.py` — 379 lines

| File | Lines | Role |
|---|---:|---|
| `code/evaluation/main.py` | 379 | Phase 4 + review upgrades: three-axis independent evaluator (EVIDENCE / REASONING / DECISION) that writes per-case verdicts to `evaluation/evaluation.md` and trace-based token/cost report to `evaluation/usage_report.md`; never grades with the agent solver. |
| `code/evaluation/reference.py` | 212 | Independent recomputation straight from SQLite (metrics, eligibility, caps, evidence dates, comparison arms) with no agent imports. |
| `code/evaluation/independent_checks.py` | 47 | Independent checks from the earlier audit: shared cap, placement, rationale-vs-allocation, benchmark citation/verdict. |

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
