# Solution — Are the Campaigns Working? (Orchestrate Dec-26)

For each of the 500 scored requests the agent recommends which ad variants to fund, in which
scopes, with how much money, under the client's primary metric and secondary limit, using only
records reported on or before the request's `as_of` date.

## Setup

- Python 3.11+, standard library only (`requirements.txt` documents this). Optional: `ffmpeg` on PATH.
- Datasets live in `../dataset/` (read-only). Run every command from the repository root.
- The language-model layer uses an OpenAI-compatible endpoint (NVIDIA NIM by default). Copy `.env.example`
  to `.env` in the repository root and fill in your own key. The key is only read from `.env`; it is never
  written to traces, reports or the CSV. Everything except the narrative needs no key.

## Commands

```bash
python code/main.py --sample-metrics   # 270/270 metric entries on the 37 worked samples (no key)
python code/main.py --sample-alloc     # 37/37 allocations + unallocated (no key)
python code/main.py --sample-rows      # 37/37 full-row round trip (no key)
python code/main.py --run              # one command: writes ./output.csv (500 rows); resumable from code/traces/
python code/main.py --run --redo-fallbacks   # re-call the model for cases whose narrative failed (needs a key)
python code/evaluation/main.py         # evaluator -> evaluation/evaluation.md + evaluation/usage_report.md
```

`--run` reuses completed per-case traces, so with traces present it re-applies the final pass
(jargon scrub, creative backfill, fallback rationale) and rewrites `output.csv` without any model call.
Delete `code/traces/` (or use `--redo-fallbacks`) to regenerate narratives with the model.

## Architecture

1. **Evidence tools** (`main.py`, `agent_layer.build_packet`, `constraints.py`): read-only loaders for the
   brief, eligible scopes and caps, deliveries, outcome and secondary reports, ad limits, completed A/B
   tests, the ad catalog and video-segment metrics. Latest snapshot with `reported_on <= as_of` per
   delivery/event wins; NULL = pending (JSON `null`), measured zero stays `0`.
2. **Metric engine and solver** (`main.py`): pooled per (scope, ad) cost per outcome / max outcomes / net value;
   an ad is fundable only if primary and secondary are confirmed and the secondary meets its limit; funds in
   rank order up to the scope cap, ad cap, request-level shared cap and remaining budget; unsupported money
   stays unallocated. Proposed-test cost is never deducted from `unallocated_budget_usd`.
3. **Narrative layer** (`agent_layer.py`): the model receives the evidence packet plus labelled creative
   (images of the funded ad first, then comparison ads; one ffmpeg frame from the best-engaged visible segment
   of a video when ffmpeg exists) and returns creative recommendations, completed/proposed comparisons and a
   rationale. A verifier drops invented ids, numbers and timestamps. Allocations are locked to the solver.
4. **Safety nets**: `backfill_creative` / `backfill_comparison` build a grounded creative item (a real segment
   window or a verbatim line of copy) and a proposed A/B design from catalog data when a request explicitly
   asks for one and the model returned none. `test_feasibility.py` and `agent_layer.evaluate_slots` compute
   test cost, delivery days and result date in code; the model only reads terms.
5. **Traces** (`code/traces/case_N.json`): final row, `evidence_log` (brief, scopes, ads, report ids,
   comparisons and segments visible), token usage and flags (`fallback`, `creative_backfilled`).
   Only cases regenerated after retrieval logging was added also carry `creative_inspected` and the
   truncated `raw_model_reply`: these record the creative images/frames actually shown to the model.
   Older traces carry an evidence log reconstructed deterministically from the same loaders, marked
   `evidence_log_source: reconstructed`, and do not show what a model saw.

## Evaluator (`evaluation/`)

`reference.py` re-derives metrics, eligibility, caps, report dates and comparison arms straight from the SQLite
files and never imports the agent's metric engine or solver. `main.py` judges every case on three axes:
**evidence** (ids exist, reported on or before `as_of`, right scope, trace retrieval log, no fallback),
**reasoning** (metrics equal the recomputation; numbers quoted in analyzed comparisons are backed by arm records;
proposed tests have arms, varied/held-fixed lists and a decision rule naming the secondary limit; priced tests
carry cost and timing fields; creative references point to a real segment window or verbatim copy) and
**decision** (eligible scopes only, secondary limit met, scope/ad/shared caps, budget reconciles, nothing better
skipped while money is unallocated, and what the request explicitly asked for is present). It prints one
verdict per case (PASS, PASS with warnings, FAIL) with reasons and the checks that passed, plus a summary.

## Reproducibility, cost and nondeterminism

- Allocations, metrics and budgets are deterministic. Wording from the model varies between runs
  (temperature 0.2) and the hosted endpoint can rate-limit, which sends a case to the data-built fallback.
- `evaluation/usage_report.md` is summed from the traces. The scored run was resumed several times; failed
  requests are not counted by the endpoint's usage field. Set `PRICE_IN_PER_M` and `PRICE_OUT_PER_M` before
  running the evaluator to add a cost estimate at your own reference rates. Actual billing was $0 (free endpoint).

## Files

`main.py` entry point, metrics, solver, row builder · `agent_layer.py` packet, model client, verifier,
creative inspection, backfills · `constraints.py` request-text clauses (shared cap, placement, reference
delivery) · `test_feasibility.py` priced/timed test arithmetic · `writer.py` CSV writer ·
`evaluation/main.py`, `evaluation/reference.py` evaluator · `traces/` per-case traces.
