# DESIGN — hackerrank-orchestrate-december26

> Durable visual decisions, documented from the built UI (not a wishlist). Details go in
> `docs/ai-context/UI_UX_RULES.md` and `FRONTEND_MAP.md`; this file holds the decisions.

## Visual world
N/A — this project has no UI (see FRONTEND_MAP.md). The only "designed surface"
is the generated `output.csv` and the Markdown evaluation reports; their
formatting contract lives in UI_UX_RULES.md and API_MAP.md §2.

## Tokens (source: src/index.css or equivalent)
None — no CSS, no design tokens.

## Typography
None. Report prose uses plain Markdown; CSV cells use plain text/JSON.

## Component language
None — no component system.

## Surface patterns
N/A.

## Motion & accessibility
N/A.

## Anti-patterns (from KNOWN_TRAPS)
- Multi-line/pretty JSON inside CSV cells; CRLF/BOM; console-codepage output
  (KNOWN_TRAPS #1, UI_UX_RULES.md).
- Hand-editing generated rows instead of fixing the writer and rerunning.
