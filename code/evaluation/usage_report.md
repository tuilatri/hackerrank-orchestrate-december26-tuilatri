# Token Usage and Cost Analysis — final scored run

- run: `python code/main.py --run` on 2026-12-12 (the run that produced the submitted output.csv)
- requests: 500
- generated_at: 2026-12-13T03:55:19Z

| Provider | Model | Cases (traces) | Calls | Input tokens | Output tokens | Total tokens |
|---|---|---:|---:|---:|---:|---:|
| NVIDIA (build.nvidia.com NIM) | nvidia/nemotron-3.5-super-vl-120b-a12b | 500 | 1589 | 3141499 | 7356927 | 10498426 |

Per-model breakdown: only one model was used for the scored run (thinkingmachines/inkling-2-mini; 500 narrative calls + 16 net-value extraction calls).

- total calls: 1589 (cross-checked: trace calls_delta sum = 1589)
- total tokens: 10498426 (traces combined-delta sum = 10498426; in/out split source: summed from per-case trace tokens_in_delta/tokens_out_delta fields)
- average calls per request: 3.178
- average tokens per request: 20996.85 (in 6283.00 / out 14713.85)
- estimated total cost: $0.00 (NVIDIA free prototype endpoint; no per-token charge observed). Budget guard configured in .env (LLM_BUDGET_CAP_USD=20) was not approached in paid terms.
- estimated cost per request: $0.00
- excluded from this report (development only, per instructions to use the final full-dataset run): smoke test, 37-case sample end-to-end run, and diagnostic probes.
- secrets: no API keys or credentials are included in this report or in the traces.
