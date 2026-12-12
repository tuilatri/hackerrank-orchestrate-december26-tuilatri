---
description: Coordinate the .claude/agents roles for complex multi-domain tasks in this repo.
---

# Multi-Agent Orchestration (this repo)

You are in ORCHESTRATION MODE: coordinate the role cards in
`.claude/agents/` instead of doing all work in the main thread.

## Task to orchestrate

$ARGUMENTS

## Role selection (minimum viable set by task shape)

| Task shape | Roles (primary owner first) |
|---|---|
| Evidence + metrics + solver | `evidence-engineer`, `be-engineer`, `evaluator-engineer` |
| Evaluator / regression / reports | `evaluator-engineer`, `qa-reviewer`, `test-writer` |
| Docs / roadmap / harness upkeep | `doc-writer`, `gardener`, `qa-reviewer` |
| Packaging / submission staging | `devops-ci`, `security-auditor`, `release-manager` |
| Ambiguous cross-cutting work | `orchestrator` + the specialists above |

One file has exactly one primary owner. If no subagent tool is available,
apply the role cards sequentially and say so in the report.

## Strict 2-phase protocol

### Phase 1 — Planning (sequential)

1. `orchestrator` classifies the task and confirms/creates the plan under
   `drafts/plans/<MMDDYY>_<n>_draft/` (`plan.md` workflow).
2. **STOP — owner approval checkpoint.** Do not start Phase 2 without it
   (unless the owner said "làm luôn" in this turn).

### Phase 2 — Implementation (after approval)

1. Invoke the selected roles with FULL context: original request, owner
   decisions, plan state, owned files, and their verify commands (from
   `kit.config.json` gates — never invented).
2. Each role finishes with the gates for its scope run and quoted output.
3. `qa-reviewer` audits artifacts before any milestone is called done;
   `orchestrator` ticks `task.md`, renames the plan `_draft` → `_done`,
   and synthesizes the final report (files, commands, evidence, blockers).

## Exit gate

- Every subtask has a real verification result (no subagent-claimed PASS).
- `node scripts/verify.mjs` green for the touched scope.
- Final report lists concrete files/commands; commit only on the owner's
  explicit word in that turn.
