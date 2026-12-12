# BEHAVIORAL_GUIDELINES — hackerrank-orchestrate-december26

> Thinking principles + skill/agent selection. Copy the frame from engineering-kit —
> the process parts are portable; swap the examples for your project's.

## 1. Think Before Coding
- State assumptions. If uncertain, ask.
- Simplicity First. Surgical Changes.
- **Plan Quality Gate**: a serious plan needs at least 3 independent angles, 3 blindspots, and explicit mitigations.
## 2. Goal-Driven Execution
- Define done as measurable evidence, not “looks good”.
- **Evidence Over Claims**: benchmarks, dashboards, notebooks, and reports must read real artifacts and show how they were produced.
## 3. Skill / Agent Auto-Selection

Skills live in ONE folder: `.claude/skills/` (bundled, repo-local — provenance and
refresh commands in `SKILL-SOURCES.md`; disabled pool in `.claude/skills-disabled/`).
Load a skill only when the task matches its trigger — loading costs context.

| Task Type | Load |
|---|---|
| Agent/evaluator Python code (`code/`) | `python-patterns`, `clean-code` |
| SQLite evidence tools / metric engine | `database-design`, `python-patterns` |
| Testing / TDD | `tdd`, `verification-before-completion`, `verification-first` |
| Debugging (any) | `systematic-debugging`, `diagnosing-bugs` |
| Planning a large task | `writing-plans`, `plan-writing` |
| Docs / ADR / glossary updates | `documentation-templates`, `domain-modeling`, `grill-with-docs` |
| Code review before claiming done | `code-review`, `code-review-checklist` |
| Windows shell surprises | `powershell-windows` |

**Triage discipline**: skills not worth their context cost in this project go to
`.claude/skills-disabled/` (move the folder, note the reason in SKILL-SOURCES.md).
Do not re-enable them "just in case" — that is how the catalog noise grows back.

## 4. Do Not Use (forbidden — saves context)

This repo is an offline Python batch agent + evaluator: no frontend, no game
engine, no mobile app. Do NOT load these bundled skill families for project
work (they stay in `.claude/skills/` as kit corpus; loading them only burns
context): `pixijs*`, `game-*`, `*-games`, `vr-ar`, `frontend-design`,
`impeccable`, `ui-ux-pro-max`, `mobile-design`, `react-patterns`,
`nextjs-best-practices`, `nestjs-expert`, `typescript-expert`,
`tailwind-patterns`, `prisma-expert`, `seo-fundamentals`, `docker-expert`,
`webapp-testing`, `geo-fundamentals`.
Revisit only if the owner explicitly adds that surface to the project.
