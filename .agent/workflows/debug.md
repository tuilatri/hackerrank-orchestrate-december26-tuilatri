---
description: Diagnose a bug, failing gate, or wrong sample diff before fixing.
---

# /debug — Diagnosis Before Fix (this repo)

$ARGUMENTS

## Protocol

1. **Reproduce first.** Capture the exact failing command, its exit code,
   and the concrete diff (e.g. sample case_ids + expected vs actual values).
   No fix attempts before reproduction.
2. **Read the trap surface:** `docs/ai-context/KNOWN_TRAPS.md`, then the
   Doc Trigger doc for the touched area (`ARCHITECTURE.md` for loaders/
   metrics, `EVALUATION_GUIDE.md` for evaluator issues).
3. **Hypotheses before edits.** State ≥2 candidate root causes and the
   cheapest discriminating check for each (one command or one query).
4. **Fix at the owning layer** (evidence-engineer for joins/cutoff,
   be-engineer for metric/solver code, evaluator-engineer for checks).
   If the same correction is requested twice, escalate per
   CORRECT_REFLECT_LOOP.md: encode it as a test/gate, not another reminder.
5. **Verify the original reproduction** plus scoped gates
   (`node scripts/verify.mjs`); quote real output. Update KNOWN_TRAPS.md
   in the same change when the trap is new.
