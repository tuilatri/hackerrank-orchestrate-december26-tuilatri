---
description: Run scoped verification: sample regression, evaluator checks, verify gates.
---

# /test — Verification Runs (this repo)

$ARGUMENTS

## Protocol

1. **Pick the narrowest proving command first:**
   - Docs/numbers only → `node scripts/verify.mjs --only doc-truth`
   - Code change → `node scripts/verify.mjs` (doc-truth + python-compile today)
   - Metric/solver change → sample regression once Phase 2 lands
     (`python code/main.py --sample`, diff vs `dataset/sample_output.csv`)
   - Full-run/output change → evaluator once Phase 4 lands
     (`python code/evaluation/main.py`)
2. **Never report a PLANNED command as passing.** If the command or its
   artifact does not exist yet, report `MISSING ARTIFACT` / `INCOMPLETE`.
3. **Quote real output:** gate ids, pass/fail counts, affected `case_id`s,
   artifact paths, and `generated_at` for new artifacts.
4. **On failure:** switch to `debug.md`. Never edit fixtures/answer keys
   (`dataset/sample_output.csv`) or loosen thresholds to force green.
