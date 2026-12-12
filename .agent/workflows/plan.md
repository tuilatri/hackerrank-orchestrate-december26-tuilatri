---
description: Create a hierarchical plan under drafts/plans/ and stop for owner approval. No implementation.
---

# /plan — Planning Mode (this repo)

$ARGUMENTS

## Critical rules

1. **No implementation** — this workflow produces plan files only.
2. **Plan location is the kit contract location:**
   `drafts/plans/<MMDDYY>_<n>_draft/` containing `implementation_plan.md`
   (hierarchical tasks 1 → 1.1 → 1.1.1, exact files, verification steps)
   and `task.md` (checklist with immutable IDs).
3. **Multi-angle check before stopping:** review the plan from at least
   three angles (evidence/data, metric/solver correctness, evaluator/
   packaging), name ≥3 blindspots, and record a mitigation for each.
4. **STOP in the same turn** after the plan exists — wait for owner approval
   (Workflow Contract, `AGENTS.md`). "Làm luôn / just do it" overrides STOP.

## Required reading

- `AGENTS.md` (contract + Doc Trigger)
- `docs/IMPLEMENTATION_ROADMAP.md` (phase + open decisions)
- The ai-context doc(s) matching the planned change

## Expected output

| Deliverable | Location |
|---|---|
| Implementation plan | `drafts/plans/<MMDDYY>_<n>_draft/implementation_plan.md` |
| Task checklist | `drafts/plans/<MMDDYY>_<n>_draft/task.md` |
| Verification steps | Last section of the plan, exact commands |

## After planning

Report the exact folder created and stop. On completion rename
`_draft` → `_done` (or `_cancelled` with reason in `task.md`) — state lives
in the filename, never edit it into the body.
