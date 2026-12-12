# Agent roles — hackerrank-orchestrate-december26

The base role files in this directory are ready to use — no copying needed.
Fill in the per-role markers (each appears exactly once, in the role's
"Verify (definition of done)" section, except where noted):

| Marker | File(s) | Filled with (this repo, 2026-12-12) |
|---|---|---|
| `{{VERIFY_BE}}` | be-engineer.md | `node scripts/verify.mjs` |
| `{{VERIFY_FE}}` | fe-engineer.md | N/A — no frontend; role not staffed |
| `{{VERIFY_DB}}` | db-engineer.md | re-measure dataset counts + `node scripts/verify.mjs` |
| `{{VERIFY_CI}}` | devops-ci.md | `node scripts/verify.mjs --list && node scripts/verify.mjs` |
| `{{VERIFY_MOBILE}}` | mobile-engineer.md | N/A — no mobile app; role not staffed |
| `{{LANG_FRAMEWORK}}` | be-engineer.md | Python 3 stdlib (sqlite3/csv/json), offline batch |

## What to fill — command shapes (adapt to your repo)

| Marker | Shape to write | Example wording (replace with your real command) |
|---|---|---|
| `{{VERIFY_BE}}` | venv python + test runner | `<venv-python> -m pytest -q` |
| `{{VERIFY_FE}}` | package-manager test/build | `npm run test && npm run build` |
| `{{VERIFY_DB}}` | migration status | `alembic current` |
| `{{VERIFY_CI}}` | repo harness gate | `node scripts/verify.mjs` |
| `{{VERIFY_MOBILE}}` | real command, or N/A | `N/A — no native mobile app; browser viewport E2E instead` |
| `{{LANG_FRAMEWORK}}` | language + framework | `Python/FastAPI` |

Also fix each role's **Owned Scope** paths to the directories that actually exist in
your repo (the shipped defaults are generic `backend/**`, `frontend/**`).

`hackerrank-orchestrate-december26` and `Vietnamese` are replaced automatically by
`engineering-kit init`. Every other `{{...}}` you may still find after init is an
intentional fill-in marker.

Delete roles you don't use; add domain-specific roles following the same
frontmatter + section pattern (Required Reading / Owned Scope / Verify /
Escalate / Never Do / Handover Format).

### Optional Domain Role Pack

For domain-heavy projects, copy only the needed cards from
[`../docs/agents/domain-role-pack.md`](../docs/agents/domain-role-pack.md).

Use them as a starting point, then fill these fields with your real project paths:

- `Owned Scope` — directories that actually exist in this repo
- `Verify` — real command or an explicit `N/A`
- `Escalate` — project-specific failure conditions

Domain roles are optional. Do not add a domain role just to have more roles.
