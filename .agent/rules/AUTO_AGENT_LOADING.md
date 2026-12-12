# AUTO_AGENT_LOADING.md — pre-task resource loading (this repo)

> Priority: P0 — before any implementation. Adapted router for this contest
> repo. Canonical roles live in `.claude/agents/`, skills in
> `.claude/skills/`; `.agent/` holds the loading router + workflows only.
> `AGENTS.md` stays the contract — this file routes, it does not duplicate.

## Mandatory pre-task loading

At the start of every task, in order:

1. **Read `AGENTS.md`** (contest rules + Workflow Contract + project rules).
2. **Read the Doc Trigger doc(s)** in `AGENTS.md` for the touched area,
   always including `docs/ai-context/KNOWN_TRAPS.md` before bug fixes.
3. **Scan `.agent/workflows/`** and pick the workflow matching the task
   (plan / orchestrate / debug / test / status).
4. **Load the skill(s)** from the task-type table below via the skill tool —
   before starting the work, not after.
5. **Non-trivial task** (≥3 files, ≥5 changes, or a new roadmap phase):
   create `drafts/plans/<MMDDYY>_<n>_<status>/` with `implementation_plan.md`
   + `task.md` (immutable IDs), then STOP and wait for owner approval.

## Skill auto-selection by task type

| Task type | Auto-load |
|---|---|
| Agent/metric code in `code/` | `python-patterns`, `clean-code` |
| SQLite evidence tools / joins | `database-design`, `python-patterns` |
| Evaluator / tests / regression | `testing-patterns`, `pytest`, `tdd` |
| Debugging / diagnostics | `systematic-debugging`, `diagnosing-bugs` |
| Planning / architecture | `writing-plans`, `plan-writing`, `architecture` |
| Docs / glossary / ADR | `documentation-templates`, `domain-modeling` |
| Windows shell surprises | `powershell-windows` |

## Workflow auto-selection

| Task shape | Workflow |
|---|---|
| New phase / multi-file change | `plan.md`, then `orchestrate.md` after approval |
| Multi-role work (evidence + solver + evaluator) | `orchestrate.md` |
| Bug / failing gate / wrong sample diff | `debug.md` |
| Verification / regression run | `test.md` |
| Progress check / handover | `status.md` |

## Activation Report (non-trivial tasks)

Print one short block before implementation; never claim a resource that was
not actually consulted. Format and exemptions: `AGENTS.md` ("Workflow
upgrades" section) and `.agent/rules/README.md`.

## Enforcement

- Do not start coding without loading the routed docs/skills above.
- Do not ask the user which agent/skill to use — auto-select, then report.
- Only read `commands.txt`-style side files if the user explicitly mentions
  them in the prompt; otherwise ignore them.
- End of task: report status + propose a Conventional Commits message
  (subject ≤ 72 chars). Commit/push only on the owner's explicit word in
  that same turn.
