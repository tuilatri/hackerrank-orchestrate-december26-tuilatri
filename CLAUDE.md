# CLAUDE.md — Claude Code entry point

> `AGENTS.md` is the contract for every agent in this repo (contest rules +
> kit Workflow Contract + project rules). This file is only the Claude Code
> bootstrap: read `AGENTS.md` first, then the matching `docs/ai-context/`
> doc per the Doc Trigger table in `AGENTS.md`. Do not duplicate rules here.

## Behavioral Guidelines (mandatory every session)

Full text: `docs/ai-context/BEHAVIORAL_GUIDELINES.md`. The 4 non-negotiables:
**Think Before Coding · Simplicity First · Surgical Changes · Goal-Driven
Execution**. Every task needs a measurable done-criterion backed by a real
artifact or command output — never "looks right".

## Pre-Task Checklist (mandatory, in order, before writing code)

1. **Re-read `AGENTS.md`** — refresh all rules for this session.
2. **Load the matching ai-context doc(s)** per the Doc Trigger table, plus
   `KNOWN_TRAPS.md` before any bug fix.
3. **Load the relevant skill(s)** from `.claude/skills/` based on the task
   type table in BEHAVIORAL_GUIDELINES §3 — before starting, not after.
4. **Non-trivial task (≥3 files, ≥5 changes, or a new phase)** — create the
   hierarchical plan under `drafts/plans/<MMDDYY>_<n>_<status>/`
   (`implementation_plan.md` + `task.md`, immutable IDs), then STOP in the
   same turn and wait for the owner's approval (Workflow Contract in AGENTS.md).
5. **After implementation** — run `node scripts/verify.mjs` (+ scoped gates);
   fix until green and quote real output.

## Activation Report (non-trivial tasks)

Print one short block before implementation; never claim a resource that was
not actually consulted:

```text
📌 Activation Report
- Rules: [loaded rule docs, or N/A]
- Agent: [selected role card, or N/A]
- Skills: [skills actually loaded, or N/A]
- Workflow: [plan/orchestrate/debug/test/status, or N/A]
- Artifacts: task.md ⬜ | implementation_plan.md ⬜
```

Questions, read-only inspections, and pure reports are exempt.

## Standing reminders

- Chat with the owner in Vietnamese; code, identifiers, and technical docs
  in English (Conventional Commits, subject ≤ 72 chars).
- `dataset/` is read-only; root `output.csv` is generated only by running
  `python code/main.py` — never hand-edit rows.
- Push/PR/merge ≠ commit permission: commit only when the owner explicitly
  says "commit" in that same turn.
- Before any commit: `node scripts/verify.mjs` green. End of task: report
  status + propose a Conventional Commits message.
- No GitNexus index in this repo yet — the code-intelligence block other
  projects carry is intentionally absent; do not fabricate impact results.
