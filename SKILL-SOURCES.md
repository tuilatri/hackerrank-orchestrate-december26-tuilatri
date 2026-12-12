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
| Bundled kit set (engineering-kit v0.6.0 template, adopted 2026-12-12) | 96 | `engineering-kit` template `.claude/skills/` | MIT (kit repo) | local | ACTIVE (see BEHAVIORAL_GUIDELINES §6 do-not-load list) |
| Generic pytest skill (imported 2026-12-12 from the owner's upgraded agent set) | 1 | owner's upgraded kit set, `.claude/skills/pytest` | (owner's repo) | local | ACTIVE |

Active total: 97 · pool: 13 — measured 2026-12-12 via directory counts under
`.claude/skills/` and `.claude/skills-disabled/`. Keep these numbers true
whenever you triage (move/delete skills); this manifest is the audit record.
Optionally pin the dirs you care about with `doc-truth` claims
(`exists:<skill-dir>`) in `kit.config.json`.

### Group members

- Bundled kit set: the 96 skill dirs shipped by the v0.6.0 template
  (api-patterns … writing-plans; full list = `ls .claude/skills/`).
- Imported generic: `pytest` (fixtures/parametrize/organization best
  practices; no project-domain content).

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
