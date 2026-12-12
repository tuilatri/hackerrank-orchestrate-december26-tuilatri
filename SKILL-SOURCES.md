# SKILL-SOURCES — where every skill comes from (and how to refresh it)

Skills are bundled into ONE canonical folder: `.claude/skills/` (repo-local,
versioned with the repo) with a disabled pool in `.claude/skills-disabled/`.
This manifest records provenance, license, refresh commands, the layer each skill
lives in, and triage status. **Update this file BEFORE adding any skill** — the
verify gate checks the shipped skill count against it.

**Standing rules:**
1. Skills are **repo-local** — never assume a global skills directory; repo docs
   must never depend on globally-installed skills.
2. A global layer is allowed as personal convenience only; keep global names
   distinct from local ones (shadowing precedence differs per tool).
3. Declare paths once in `kit.config.json` → `skillPaths`; register the same folder
   per tool (see "Register per tool" below).

## Inventory (fill in for THIS project)

| Group | Count | Source | License | Layer | Triage |
|---|---|---|---|---|---|
| Bundled kit set kept ACTIVE after deep triage (2026-12-12) | 36 | `engineering-kit` v0.6.0 template `.claude/skills/` | MIT (kit repo) | local | ACTIVE — each has a real owned scope + verify surface in this repo |
| Generic pytest skill (imported 2026-12-12 from the owner's upgraded agent set) | 1 | owner's upgraded kit set, `.claude/skills/pytest` | (owner's repo) | local | ACTIVE |
| Moved to disabled pool by deep triage (2026-12-12) | 60 | bundled kit set (no owned scope here) | MIT (kit repo) | local | DISABLED — see triage table below |

Active total: 37 · pool: 73 — measured 2026-12-12 via directory counts under
`.claude/skills/` and `.claude/skills-disabled/` (before triage: 97 / 13).
Keep these numbers true whenever you triage (move/delete skills); this
manifest is the audit record. Optionally pin the dirs you care about with
`doc-truth` claims (`exists:<skill-dir>`) in `kit.config.json`.

### Deep triage standard (2026-12-12, owner-directed)

A skill stays ACTIVE only if BOTH hold: (1) its task type actually recurs in
this repo (offline Python agent + evaluator over SQLite/CSV, dev harness on
Windows, contest packaging), and (2) it points at a real owned scope with a
verification command/gate. This is the hard-constraint form of triage
(`docs/architecture/agent-linting-and-hard-constraints.md`): a prose
do-not-load list is a soft prompt, a folder in `skills-disabled/` is a
mechanism. `ask-matt` remains the router over whatever is ACTIVE.

Moved to `.claude/skills-disabled/` (60) by reason group:

| Reason group | Skills |
|---|---|
| No frontend/web/game surface in this repo | `pixijs` + 15 `pixijs-*` scene/render subjects (26 dirs total incl. subskills), `game-development`, `frontend-design`, `impeccable`, `ui-ux-pro-max`, `mobile-design`, `react-patterns`, `nextjs-best-practices`, `tailwind-patterns`, `typescript-expert`, `webapp-testing` |
| No backend API/server/ORM to build | `api-patterns`, `app-builder`, `nestjs-expert`, `nodejs-best-practices`, `prisma-expert`, `docker-expert`, `deployment-procedures`, `server-management` |
| No matching task type in a 24h offline batch contest | `geo-fundamentals`, `seo-fundamentals`, `red-team-tactics`, `i18n-localization`, `mcp-builder` (this repo consumes MCP upload; it does not build MCP servers), `migrate-to-shoehorn`, `pr` (no PR workflow; direct pushes on owner word), `wizard` (no human-only provisioning step) |
| Wrong host tool / environment | `git-guardrails-claude-code` (harness here is OpenCode; commit permission lives in AGENTS.md), `bash-linux` (dev env is Windows/PowerShell; `powershell-windows` stays active) |
| Duplicate or no owned scope (keep the single canonical one) | `plan-writing` (duplicate of `writing-plans`, kept), `wayfinder` (roadmap file is this repo's map), `wait-what` (no scope/verify) |
| One-time setup already performed by kit adopt | `setup-matt-pocock-skills` (tracker/labels/doc layout already adopted), `setup-pre-commit` (`.githooks/` shipped; Husky stack unused), `setup-ts-deep-modules` (TypeScript-only) |

Re-enable procedure: add/adjust the row here FIRST (owned scope + verify
command), move the folder back to `.claude/skills/`, run verify. Never
re-enable "just in case".

### Group members

- ACTIVE (37): architecture, ask-matt, behavioral-modes, brainstorming,
  clean-code, code-review, code-review-checklist, codebase-design,
  database-design, diagnosing-bugs, documentation-templates, domain-modeling,
  grill-with-docs, grilling, handoff, implement, implement-spec,
  improve-codebase-architecture, lint-and-validate, parallel-agents,
  performance-profiling (narrowed: batch runtime/token profiling of `code/`
  runs only, not web vitals), powershell-windows, prototype, pytest,
  python-patterns, research, retro, systematic-debugging, tdd,
  testing-patterns, to-spec, to-tickets, verification-before-completion,
  verification-first, vulnerability-scanner (scope narrowed: pre-packaging
  secret/vuln scan gate), writing-for-agents, writing-plans.
- DISABLED pool (73): the 13 shipped pool skills + the 60 moved above;
  full list = `ls .claude/skills-disabled/`.

## Refresh / add skills

```bash
# Example — pull an upstream skill set, diff, merge selectively:
npx skills@latest add mattpocock/skills -a claude-code -y
```

Workflow for a new skill: add a row here first → drop the folder into
`.claude/skills/` (or `skills-disabled/`) → run the project verify gate.

## Register per tool

| Tool | Local (canonical) | Optional global layer |
|---|---|---|
| Claude Code | `.claude/skills/` — native | `~/.claude/skills/` — native |
| OpenCode | `opencode.json` → `"skills": {"paths": [".claude/skills"]}` | append home path to the array |
| ZCode | project scope | user scope — auto-discovered, project shadows user |
| Antigravity | point the workspace skills dir at `.claude/skills/` | `~/.gemini/antigravity/skills/` — native |
