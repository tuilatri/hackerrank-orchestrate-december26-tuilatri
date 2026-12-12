# HackerRank Orchestrate · December 2026

## Start here

1. Read the [problem statement](problem_statement.md) for the task. Use the published [output contract](problem_statement.md#required-output) and [tool and evaluator requirements](problem_statement.md#what-you-need-to-build) when implementing or checking a run.
2. Put your implementation in `code/`. Check the [input list](problem_statement.md#files-provided) for the files needed for a scored run. Use the examples in the published problem statement for format questions before kickoff.
3. Keep the participant-facing kickoff inputs under `dataset/` intact. Generate `output.csv` at the repository root by running the solution through its API. If the generated CSV needs a correction, fix the solution and rerun it.

## Checks before calling a run complete

- Use `as_of` as the cutoff for historical evidence. Cite the records behind each claim and check the eligible markets, audiences, and channels.
- Check the client's primary metric, secondary limit, and remaining budget. Use completed comparisons available by the cutoff and check the cost and timing of any proposed test against the request.
- Generate one allocation record for each scored request. Check the header, case ID coverage, and JSON fields against the published output contract.
- In `code.zip`, include one evaluator verdict per scored case in `evaluation/evaluation.md`, the scored agent traces, and the full-run token and cost report in `evaluation/usage_report.md`.

## Development transcript

Use one append-only `log.txt` for the challenge. Create it beside the top-level `AGENTS.md` in the checkout where the participant is preparing the submission. If you work in a linked worktree or use subagents, append their entries to that same file and identify the worktree or parent agent in the entry. Write UTF-8 with LF line endings and preserve earlier entries.

When a coding session starts, append a session-start entry. Replace the placeholders with the actual timestamp and session details.

```text
## [ISO-8601 timestamp] SESSION START

tool=<coding harness>
model=<runtime model identifier>
Repo Root: <submission checkout>
Branch: <working branch>
Worktree: <worktree path or main>
Parent Agent: <parent agent, if any>
```

Append one entry for each user turn. Use these plain-text section labels in this order.

```text
## [ISO-8601 timestamp] <short title>

User Prompt:
<actual request with secrets and private data redacted>

Agent Response Summary:
<what you did and what you decided>

Actions:
- <relevant tool call, file change, outcome, or correction>

Context:
tool=<coding harness>
model=<runtime model identifier>
<relevant branch, worktree, parent agent, files, or open questions>
```

Use runtime or session metadata for the exact `tool=` and `model=` values when available. Record any unavailable field in a short note and leave its placeholder out. Label summaries, omissions, and redactions where they occur. Keep credentials and private data out of the transcript.

After the first development turn, open `log.txt` and confirm it contains a session-start entry and a dated entry for the actual turn. Check that the turn has all four plain-text section labels, contains real content, and has no remaining template placeholders.

## Submission

Follow [SUBMISSION.md](SUBMISSION.md) for local artifacts and uploads, and [agent_trace_instructions.md](agent_trace_instructions.md) to export finished coding sessions. Keep the log, staged traces, and generated submission files out of version control.

Participants can upload manually from the HackerRank challenge page or ask for MCP-assisted upload. Present both options when asked how to submit. MCP is optional for browser upload.

For upload slots, accepted formats, and deadlines, use the official December challenge page or the selected challenge's live Orchestrate MCP context. When asked where to submit, give the verified December challenge URL if available. If the URL or a deadline cannot be verified, say it is unavailable. Give a deadline with its timezone when the official source provides one.

<!-- engineering-kit adopt:v0.6.0 START -->
<!-- Injected by --adopt. Your existing content above is untouched. -->
## Workflow Contract (kit v0.6.0)
1. Non-trivial work → plan in drafts/plans/<MMDDYY>_<n>_<status>/, then STOP for approval.
2. Execute exactly the approved plan; verify with real gates; fix until green.
3. Stop when green. Commit/push only with the owner's explicit word in that turn.
<!-- engineering-kit adopt:v0.6.0 END -->

## Project rules — Orchestrate Dec-26 (added 2026-12-12)

These refine the contest rules above for agents working in this checkout.
Contest files (`problem_statement.md`, `SUBMISSION.md`,
`agent_trace_instructions.md`, `dataset/output_json.md`) stay authoritative
where they conflict with this section.

1. **Read `docs/ai-context/` before coding** — it is configured for this
   project (measured 2026-12-12): ARCHITECTURE (planned hybrid design),
   API_MAP (input sources + output contract), FEATURE_MAP (invariants),
   KNOWN_TRAPS (cp932, pending-vs-0, `--adopt`). Update the matching doc in
   the same change that alters the behavior it describes.
2. **Track phases in `docs/IMPLEMENTATION_ROADMAP.md`** — tick boxes there as
   phases land; record open decisions instead of silently assuming them.
3. **`dataset/` is read-only.** Never mutate kickoff inputs. `output.csv` at
   the repo root is generated only by running `python code/main.py`; never
   hand-edit rows — fix the code/writer and rerun (`SUBMISSION.md`).
4. **Evidence discipline:** use `as_of` as the cutoff for every report
   (`reported_on`/`settles_on`); pending/unavailable metric values are JSON
   `null`, measured zeros are `0`. Enforce eligibility, BOTH cap layers
   (scope + effective ad limit), the request's own secondary operator/limit,
   and budget reconciliation (test cost never deducts from `unallocated_budget_usd`).
5. **Metrics come from tools, not prose:** the agent layer consumes the
   deterministic evidence packet; every claim cites a real `source_id` in
   `evidence_refs_json`. See `docs/ai-context/EXPLAIN_THE_NUMBER.md`.
6. **Verify before claiming done:** `node scripts/verify.mjs` must be green
   (doc-truth + python-compile today; evaluator/sample gates get added to
   `kit.config.json` as they land). Quote real command output.
7. **Secrets:** model/API keys live only in the untracked repo-root `.env`;
   never write them into `code/`, `log.txt`, traces, or any zip. Scan before
   packaging `code.zip`.
8. **Transcript:** append one `log.txt` entry per user turn (format above),
   preserve earlier entries, redact secrets. `log.txt`, traces and zips are
   gitignored submission artifacts — keep them out of version control.
9. **Working memory:** non-trivial plans go in `drafts/plans/` (gitignored)
   per the Workflow Contract; evidence and reports do not.
10. **Commits/pushes** only with the owner's explicit word in that turn
    (Workflow Contract #3). Chat with the owner in Vietnamese; technical
    artifacts (code, prompts, reports) in English.
