---
description: Report repo/phase status from real artifacts (roadmap, git, gates).
---

# /status — Status Report (this repo)

$ARGUMENTS

## Protocol

1. Read `docs/IMPLEMENTATION_ROADMAP.md` (phase checkboxes + open decisions)
   and `git status` / `git log --oneline -3` — report measured state, not memory.
2. Run `node scripts/verify.mjs --list`; run the gates if a health claim is
   needed, and quote the result.
3. Report: current phase, next unchecked milestone, open decisions/blockers,
   uncommitted changes (if any), and the single next action.
4. Do not tick roadmap boxes without the artifact that proves them.
