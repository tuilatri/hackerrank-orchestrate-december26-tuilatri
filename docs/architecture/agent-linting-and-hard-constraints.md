# Hard Constraints & Agent Linting — hackerrank-orchestrate-december26

> Reference + rollout plan for deterministic guards in this repo.
> Principle (Lauren Tan / @poteto): **"Soft Prompts Lose. Hard Constraints Win."**
> Markdown rules (`AGENTS.md`, `CLAUDE.md`) are soft prompts — agents forget
> them as context grows. Any recurring mistake becomes a lint rule, a type
> check, or a gate with a non-zero exit code instead of another prose warning.

## 1. Core philosophy

Encode constraints in structure first, cheapest layer that prevents recurrence:

1. Architecture / module boundary (make the wrong shape hard to represent)
2. Types / data schema (reject invalid state at parse time)
3. Lint / static analysis (mechanically fail on the pattern)
4. Test / gate (fail when the invariant breaks)
5. Docs (only after mechanical enforcement is proven stable)

Never use a comment or a prompt line as the only enforcement for a numeric
invariant (cutoff, cap, budget reconciliation, `null` vs `0`).

## 2. Rollout for this repo

### 2.1 Python agent + evaluator — activate with Phase 1/2 code

1. **Ruff** (`pip install ruff`; config in `pyproject.toml` or `ruff.toml`):
   - `E`, `F`: syntax errors, unused imports, undefined names
   - `I`: import sorting
   - `B`: bugbear common design bugs
   - `UP`: modern Python upgrades (3.10+)
   - No stray debug `print()` in shipped code paths — use `logging`
2. **Gate in `kit.config.json`** once `code/` has real modules:
   ```json
   { "id": "lint", "cmd": "ruff", "args": ["check", "code/"], "cwd": ".",
     "tags": ["lint"], "optional": false }
   ```
   NOT YET ACTIVE: `code/main.py` and `code/evaluation/main.py` are empty
   placeholders; adding a ruff gate before there is code to lint would fake
   coverage. Activate in the same change that lands Phase 1.
3. **Module boundaries:** evidence loaders (`dataset/` read-only) must not be
   bypassed by the agent layer; the writer is the only path to `output.csv`;
   the evaluator recomputes from artifacts instead of importing agent claims.

### 2.2 Output-contract hard constraints — activate with Phase 2/4

The evaluator (`code/evaluation/main.py`, PLANNED) is the hard gate for the
FEATURE_MAP invariants: exact header + 500 rows, budget reconciliation,
eligibility + both cap layers, `as_of` statuses, operator-aware secondary
check, citation existence. A red evaluator blocks packaging — fix code and
rerun, never loosen thresholds (VERIFICATION_HARNESS.md).

### 2.3 Not applicable here

Frontend strict-TS/ESLint constraints from other projects do not apply:
this repo has no frontend (FRONTEND_MAP.md).

## 3. Checklist when activating a hard constraint

- [ ] Add the command to `gates` in `kit.config.json`
- [ ] Run `node scripts/verify.mjs` and confirm the gate really executes
- [ ] Confirm a violation FAILs with exit ≠ 0 (negative test once)
- [ ] Record the trap + enforcement in CORRECT_REFLECT_LOOP.md
- [ ] Do not enable strict modes that only punish day-one prototype code
