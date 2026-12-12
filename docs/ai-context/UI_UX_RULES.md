# UI_UX_RULES — hackerrank-orchestrate-december26

> **Status: N/A for visuals — this project has no UI.** The shadcn/ui sentence
> from the kit template does not apply (no React app). What follows is the
> presentation contract that replaces visual rules here: how the machine-read
> output must be formatted, since "the reader" is the contest scorer.

## Component Library
None. No component system exists or is planned.

## Patterns (output formatting = the presentation layer)
- `output.csv`: exact header from `dataset/output.csv`, 500 data rows,
  UTF-8, LF line endings, compact single-line JSON in every `_json` cell.
- `_json` cells are arrays of objects; empty = `[]`; pending/unavailable
  value = `null`; measured zero = `0`. Never substitute one for another.
- `rationale` is a brief plain-text explanation tied to goal, budget and the
  secondary limit — no markdown tables inside CSV cells.
- Evaluation reports (`code/evaluation/*.md`) are plain Markdown, one verdict
  per scored `case_id`, numbers traceable to run artifacts.

## Anti-patterns (forbidden)
- Pretty-printed multi-line JSON inside a CSV cell (breaks one-row-per-case parsing).
- Hand-editing `output.csv` rows — fix the writer and rerun (SUBMISSION.md).
- CRLF endings or BOM in generated files; console-codepage encodings (KNOWN_TRAPS #1).
