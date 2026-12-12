# Token Usage and Cost Analysis — final scored run

- run: `python code/main.py --run` on 2026-12-12 (the run that produced the submitted output.csv)
- requests: 500
- generated_at: 2026-12-12T15:31:55Z

| Provider | Model | Cases (traces) | Calls | Input tokens | Output tokens | Total tokens |
|---|---|---:|---:|---:|---:|---:|
| NVIDIA (build.nvidia.com NIM) | thinkingmachines/inkling-2-mini | 500 | 516 | 1006725 | 499363 | 1506088 |

Per-model breakdown: only one model was used for the scored run (thinkingmachines/inkling-2-mini; 500 narrative calls + 16 net-value extraction calls).

- total calls: 516 (cross-checked: trace calls_delta sum = 516)
- total tokens: 1506088 (traces combined-delta sum = 1506088; in/out split from the run client's own counters recorded at run time)
- average calls per request: 1.032
- average tokens per request: 3012.18 (in 2013.45 / out 998.73)
- estimated total cost: $0.00 (NVIDIA free prototype endpoint; no per-token charge observed). Budget guard configured in .env (LLM_BUDGET_CAP_USD=20) was not approached in paid terms.
- estimated cost per request: $0.00
- excluded from this report (development only, per instructions to use the final full-dataset run): smoke test, 37-case sample end-to-end run, and diagnostic probes.
- secrets: no API keys or credentials are included in this report or in the traces.
