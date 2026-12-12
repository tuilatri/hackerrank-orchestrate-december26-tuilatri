# KNOWN_TRAPS — hackerrank-orchestrate-december26

> Pitfalls already hit — record them so they never repeat. Format: ## N. trap name + explanation + fix.
>
> Only record traps actually hit or directly observed in this repo's data.
> Each entry: symptom → root cause → fix that worked.

## 1. Windows console cp932 breaks UTF-8 output (hit 2026-12-12)

- **Symptom:** `UnicodeEncodeError: 'cp932' codec can't encode character`
  when printing sample rows containing `–`/`“”` from the CSVs.
- **Root cause:** PowerShell console code page is cp932 here; Python stdout
  inherits it.
- **Fix:** `sys.stdout.reconfigure(encoding='utf-8')` in probe scripts, and
  `PYTHONIOENCODING=utf-8` / `PYTHONUTF8=1` (already set by
  `scripts/verify.mjs` for gates). All file writers use `encoding='utf-8'`
  explicitly; `output.csv` must be UTF-8 + LF regardless of console.

## 2. PowerShell mangles inline `python -c` (hit 2026-12-12)

- **Symptom:** `$env:PYTHONIOENCODING='utf-8'; python -c "..."` failed with
  "ScriptBlock should only be specified as a value of the Command parameter".
- **Root cause:** quoting rules clash between PowerShell 5.1 and native args.
- **Fix:** write the probe as a `.py` file in the temp dir and run
  `python <file>`; keep `$env:` assignments as separate statements.

## 3. engineering-kit init refuses a repo that already has AGENTS.md (hit 2026-12-12)

- **Symptom:** plain `init` would abort here — the contest `AGENTS.md` exists.
- **Root cause:** kit guard against overwriting project-owned files
  (`engineering-kit/src/init.mjs`).
- **Fix:** `node <engineering-kit>/src/init.mjs . --adopt --dry-run` first,
  then `--adopt` for real: adds missing files only, appends the marked
  Workflow Contract block to `AGENTS.md`, never overwrites contest content.

## 4. `null` (pending/unavailable) vs `0` (measured zero) (observed in sample data)

- **Symptom risk:** writing `0` for a not-yet-reported secondary metric makes
  it look like a pass (e.g. 0% uninstalls) and can flip an allocation.
- **Evidence:** in the 37 worked samples, secondary metrics are split
  confirmed 206 / pending 64; pending rows carry `value: null`,
  `meets_limit: null` (sample case_01, Seattle text ad).
- **Fix:** metric status comes from `reported_on`/`settles_on` vs `as_of`
  (see ARCHITECTURE §2–3); pending/unavailable → JSON `null`, measured zero → `0`.
  The evaluator must recompute statuses, not trust the agent's labels.

## 5. Plain-text search hits encoding walls before it hits logic (hit 2026-12-12)

- **Symptom:** naive `python -c` CSV dumps crashed on the first sample row.
- **Root cause:** same cp932 issue as trap #1, triggered by `–` in rationale text.
- **Fix:** same as #1; when in doubt, dump with `ensure_ascii=False` into a
  file opened with `encoding='utf-8'` instead of printing to console.
