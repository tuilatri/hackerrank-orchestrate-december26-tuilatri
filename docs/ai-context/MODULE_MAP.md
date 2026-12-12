# MODULE_MAP — hackerrank-orchestrate-december26

> Source of truth for repo structure. Line counts = non-empty (TESTING_GUIDE §1 convention).
> doc-truth.mjs parses the table below: `| \`path\` | number |` — keep the format when editing.
>
> Numbers measured 2026-12-12 from the files on disk. Re-measure after every
> implementation phase and update this file in the same change (Doc Trigger).

## agent — Python 3 stdlib (sqlite3, csv, json) · 588 lines

### `code/main.py` — 588 lines

| File | Lines | Role |
|---|---:|---|
| `code/main.py` | 588 | Entry point + Phase 1/2 core (loaders, metrics, solver, row builder) + Phase 3 CLI (`--smoke-llm`, `--sample-e2e`, `--run` resumable). |
| `code/agent_layer.py` | 429 | Phase 3: evidence packet (briefs/AB/ads/segments), NVIDIA LLM client (env config, budget guard, usage accounting), narrative verifier + normalization, net-unit extraction, sanitized traces. |
| `code/writer.py` | 41 | CSV writer: exact header, LF, UTF-8, compact single-line JSON cells. |

## evaluator — Python 3 stdlib · 301 lines

### `code/evaluation/main.py` — 301 lines

| File | Lines | Role |
|---|---:|---|
| `code/evaluation/main.py` | 301 | Phase 4 done: deterministic evaluator over output.csv (recompute + caps + evidence + traces), writes `evaluation/evaluation.md` (500 verdicts, 500/500 PASS) + `evaluation/usage_report.md`. |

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
