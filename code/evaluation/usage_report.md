# Token Usage and Cost Analysis — final scored run

- run: `python code/main.py --run` on 2026-12-12 (the run that produced the submitted output.csv)
- requests: 500
- generated_at: 2026-12-13T06:12:25Z

| Provider | Model | Cases (traces) | Calls | Input tokens | Output tokens | Total tokens |
|---|---|---:|---:|---:|---:|---:|
| NVIDIA (build.nvidia.com NIM) | nvidia/nemotron-3.5-super-vl-120b-a12b | 500 | 1777 | 3599885 | 8760313 | 12360198 |

Per-model breakdown: 1 model(s) used for the scored run (nvidia/nemotron-3.5-super-vl-120b-a12b; calls counted from traces).

- total calls: 1777 (cross-checked: trace calls_delta sum = 1777)
- total tokens: 12360198 (traces combined-delta sum = 12360198; in/out split source: summed from per-case trace tokens_in_delta/tokens_out_delta fields)
- average calls per request: 3.554
- average tokens per request: 24720.40 (in 7199.77 / out 17520.63)
- estimated total cost: $0.00 (NVIDIA free prototype endpoint; no per-token charge observed). Budget guard configured in .env (LLM_BUDGET_CAP_USD=20) was not approached in paid terms.
- estimated cost per request: $0.00
- excluded from this report (development only, per instructions to use the final full-dataset run): smoke test, 37-case sample end-to-end run, and diagnostic probes.
- secrets: no API keys or credentials are included in this report or in the traces.
