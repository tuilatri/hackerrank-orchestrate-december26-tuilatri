# BEHAVIORAL_GUIDELINES — hackerrank-orchestrate-december26

> Thinking principles + skill/agent selection. Copy the frame from engineering-kit —
> the process parts are portable; swap the examples for your project's.

## 1. Think Before Coding
- State assumptions. If uncertain, ask.
- Simplicity First. Surgical Changes.
- Change data shape before adding branching logic.
- Add complexity only when proven necessary.
- **Plan Quality Gate**: a serious plan needs at least 3 independent angles, 3 blindspots, and explicit mitigations.
## 2. Goal-Driven Execution
- Define done as measurable evidence, not “looks good”.
- **Evidence Over Claims**: benchmarks, dashboards, notebooks, and reports must read real artifacts and show how they were produced.
- If the same correction is needed twice, encode it as a test, lint rule, gate, or script instead of writing another prose reminder.
## 3. Skill / Agent Auto-Selection

Skills live in ONE folder: `.claude/skills/` (bundled, repo-local — provenance and
refresh commands in `SKILL-SOURCES.md`; disabled pool in `.claude/skills-disabled/`).
Load a skill only when the task matches its trigger — loading costs context.

| Task Type | Load |
|---|---|
| Agent/evaluator Python code (`code/`) | `python-patterns`, `clean-code` |
| SQLite evidence tools / metric engine | `database-design`, `python-patterns` |
| Testing / TDD | `tdd`, `pytest`, `testing-patterns`, `verification-before-completion`, `verification-first` |
| Debugging (any) | `systematic-debugging`, `diagnosing-bugs` |
| Planning a large task | `writing-plans` (canonical; `plan-writing` disabled as duplicate) |
| Docs / ADR / glossary updates | `documentation-templates`, `domain-modeling`, `grill-with-docs` |
| Code review before claiming done | `code-review`, `code-review-checklist` |
| Windows shell surprises | `powershell-windows` |

**Triage discipline**: skills not worth their context cost in this project go to
`.claude/skills-disabled/` (move the folder, note the reason in SKILL-SOURCES.md).
Do not re-enable them "just in case" — that is how the catalog noise grows back.

## 4. Comments and Complexity

- If a comment is needed to explain a name, rename the name.
- Delete obvious comments. Keep only comments that preserve non-obvious invariants.
- Encode constraints in structure first: type/schema → lint rule → unit test → runtime check → gate.
- Keep functions small. Prefer guard clauses over deep nesting.
- Count readers' hidden state: collapse one-caller wrappers, reduce mutable scope, avoid extra layers.
- Never use a comment as the only enforcement for a numeric invariant. In this repo that means: `as_of` cutoff, pending-vs-0, and cap/budget rules live in the metric engine + evaluator gates, not in comments.

Good comment targets here: why a report is usable only after `settles_on`;
why pooling two deliveries is allowed (same cohort evidence); why test cost
is excluded from `unallocated_budget_usd`. Bad targets: restating a function
name, narrating the obvious, any rule that should be a test/gate.

## 5. Verification Before Done

- Build success is not proof of behavior; tests pass is not proof when the changed behavior is not covered.
- Use real artifacts with `generated_at`. Behavior-facing changes follow FEATURE_MAP.md + VERIFICATION_HARNESS.md.
- Repeated failures follow CORRECT_REFLECT_LOOP.md; skill/prompt changes follow SKILL_EVAL.md.

## 6. Do Not Use (forbidden — enforced by folder location)

Deep triage (2026-12-12, owner-directed): only 37 skills with a real owned
scope + verify surface in this repo stay ACTIVE in `.claude/skills/`.
The other 60 were MOVED to `.claude/skills-disabled/` (pool total 73) —
a prose list is a soft prompt; the folder is the hard constraint
(`docs/architecture/agent-linting-and-hard-constraints.md`). Full
per-reason table: `SKILL-SOURCES.md` §Deep triage standard.

Disabled families include: all `pixijs*`, `game-development`,
`frontend-design`, `impeccable`, `ui-ux-pro-max`, `mobile-design`,
`react-patterns`, `nextjs-*`, `nestjs-expert`, `typescript-expert`,
`tailwind-patterns`, `api-patterns`, `app-builder`, `prisma-expert`,
`docker-expert`, `deployment-procedures`, `server-management`,
`seo-fundamentals`, `geo-fundamentals`, `red-team-tactics`,
`i18n-localization`, `webapp-testing`, `migrate-to-shoehorn`,
`mcp-builder`, `git-guardrails-claude-code`, `bash-linux`, `pr`,
`wizard`, `wayfinder`, `wait-what`, `plan-writing` (duplicate),
`setup-matt-pocock-skills` / `setup-pre-commit` / `setup-ts-deep-modules`
(one-time setups already done or inapplicable).
Re-enable only via the SKILL-SOURCES procedure (reason row first, then
move, then verify) — never "just in case".
