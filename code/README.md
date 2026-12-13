# Solution — Are the Campaigns Working? (Orchestrate Dec-26)

Batch agent that, for each of 500 scored marketing requests, recommends which
ad variants to fund in which scopes and how to split the remaining budget,
under the client's primary metric and secondary limit, using only evidence
available at each case's `as_of` cutoff.

## Setup

- Python 3.11+ (stdlib only — nopip installs needed).
- Kickoff inputs under `../dataset/` (read-only): request CSVs, campaign
  briefs, SQLite reports, ad catalog and media.
- For the LLM narrative layer (`--run`, `--sample-e2e`): copy `.env.example`
  (shipped at the root of this archive; also kept at the repo root) to `.env`
  in the parent directory of `code/` and set `NVIDIA_API_KEY` (NVIDIA build
  key with Public API Endpoints enabled). Model defaults to
  `nvidia/nemotron-3.5-super-vl-120b-a12b` (image+text in, text out) via
  `NVIDIA_BASE_URL=https://integrate.api.nvidia.com/v1`. Deterministic modes
  (`--sample-*`, evaluator) need no key. Never commit or ship a filled `.env`.

## Reproduce

```bash
# Deterministic regression on the 37 worked samples (no network, no key)
python code/main.py --sample-metrics   # 270/270 primary+secondary entries
python code/main.py --sample-alloc     # 37/37 allocations + unallocated exact
python code/main.py --sample-rows      # 37/37 full-row round-trip

# LLM smoke test (1 call) and sample end-to-end (37 calls)
python code/main.py --smoke-llm
python code/main.py --sample-e2e

# Scored run -> ../output.csv (500 rows; resumable via code/traces/)
python code/main.py --run

# Evaluator -> evaluation/evaluation.md + evaluation/usage_report.md
python code/evaluation/main.py
```

## How it works

1. **Evidence tools (deterministic)** — read-only SQLite loaders: briefs,
   eligible scopes + caps, deliveries, outcome/secondary reports, ad limits,
   completed A/B tests, ad catalog, video-segment metrics. Only the latest
   snapshot with `reported_on <= as_of` is used per (delivery, event/metric);
   NULL count/numerator means pending (JSON `null`), measured zero stays `0`.
2. **Metric engine** — pooled per (scope, ad): cost per qualifying outcome,
   max confirmed outcomes, or net value (`outcomes*(unit-incentive)-spend`);
   secondary rate from pooled numerator/denominator with the request's own
   operator/limit. Decision metrics are reported for eligible scopes only
   (matches all 37 worked samples).
3. **Solver** — fundable iff primary confirmed and secondary confirmed +
   within limit; ranks by primary (cost asc; net_value per observed spend
   dollar desc; max outcomes desc); fills shared remaining scope capacity,
   then effective ad cap, then remaining budget; unsupported spend stays
   `unallocated_budget_usd` (proposed-test costs are never deducted from it).
4. **LLM narrative layer** (`agent_layer.py`) — sends the tool-built evidence
   packet to the configured NVIDIA model and collects only narrative fields
   (creative recommendations, comparisons, rationale, evidence ids) plus,
   for net_value cases without `outcome_value_usd`, a unit-value extraction
   that code then recomputes deterministically. A strict verifier rejects
   invented IDs/amounts (allocations are locked to the solver); failures fall
   back per-case to the deterministic skeleton row. Completed A/B tests are
   reported as `analyzed` with real comparison/arm ids and both metrics;
   proposed tests carry `decision_rule` and cost/deadline fields when the
   request prices them.
5. **Evaluator** (`evaluation/main.py`) — recomputes metrics + solver from
   `dataset/` and checks every output row: schema/coverage, budget
   reconciliation, both cap layers, metric/status equality, evidence-registry
   subset, comparison/creative shapes, trace cross-checks. Writes one verdict
   per scored case and the token/cost report aggregated from the 500 traces.

## Nondeterminism and cost

- Allocations, metrics, and budgets are deterministic (stdlib, fixed rules
  validated 37/37 on the worked samples).
- Narrative text comes from a hosted prototype LLM endpoint (temperature 0.2);
  wording may vary between runs, and the endpoint's availability/rate limits
  can force the deterministic fallback for individual cases. A rerun of
  `--run` reuses completed per-case traces, so only missing cases re-call.
- Final scored run usage: see `evaluation/usage_report.md` (single model:
  `nvidia/nemotron-3.5-super-vl-120b-a12b`, 1587 calls, 11,008,585 tokens total summed
  from per-case traces; free prototype endpoint, $0.00 estimated cost, $20 budget guard configured).

## Layout

- `main.py` — entry point, metric engine, solver, row builder, CLI modes
- `agent_layer.py` — evidence packet, NVIDIA client, verifier, traces
- `writer.py` — output.csv writer (exact header, LF, UTF-8, compact JSON)
- `evaluation/` — evaluator + generated reports (`evaluation.md`, `usage_report.md`)
- `traces/` — per-case scored-run traces (created by `--run`; shipped in code.zip)
