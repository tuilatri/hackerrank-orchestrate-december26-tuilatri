# Token Usage and Cost Analysis — final scored run

- source: per-case traces under `code/traces/` (every number below is summed from them; no hard-coded counters)
- requests in the run: 500
- generated_at: 2026-12-13T08:47:49Z

| Provider | Model | Cases | Calls | Input tokens | Output tokens | Total tokens |
|---|---|---:|---:|---:|---:|---:|
| NVIDIA NIM (build.nvidia.com) | nvidia/nemotron-3.5-super-vl-120b-a12b | 500 | 1524 | 3102123 | 7452997 | 10555120 |
| **Total** | | 500 | 1524 | 3102123 | 7452997 | 10555120 |

- average calls per request: 3.048
- average tokens per request: 21110.2 (input 6204.2, output 14906.0)
- actual billed cost: $0.00 (free hosted endpoint)
- estimated cost at reference rates: set `PRICE_IN_PER_M` and `PRICE_OUT_PER_M` (USD per million tokens) and re-run the evaluator to fill this in.
  Illustrative sensitivity for this token volume (not a real price list):
  - at $0.25/M in and $1.0/M out: $8.23 total, $0.0165 per request
  - at $1.0/M in and $4.0/M out: $32.91 total, $0.0658 per request
  - at $3.0/M in and $15.0/M out: $121.10 total, $0.2422 per request

Caveats:
- The run was resumed several times (one client object per resume, cached traces reused), so calls exceed the 1500-call ceiling of a single client.
- Only successful responses report usage; failed or retried requests are not counted, so true consumption can be slightly higher.
- Cases that fell back to the deterministic row still show the calls spent before failing.
- Smoke tests, the 37-case sample run and diagnostics are excluded.
