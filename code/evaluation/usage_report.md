# Token Usage and Cost Analysis — final scored run

- source: per-case traces under `code/traces/` (every number below is summed from them; no hard-coded counters)
- requests in the run: 500
- generated_at: 2026-12-13T09:33:23Z

| Provider | Model | Cases | Calls | Input tokens | Output tokens | Total tokens |
|---|---|---:|---:|---:|---:|---:|
| NVIDIA NIM (build.nvidia.com) | nvidia/nemotron-3.5-super-vl-120b-a12b | 500 | 1453 | 2966445 | 7078445 | 10044890 |
| **Total** | | 500 | 1453 | 2966445 | 7078445 | 10044890 |

- average calls per request: 2.906
- average tokens per request: 20089.8 (input 5932.9, output 14156.9)
- actual billed cost: $0.00 (free hosted endpoint)
- estimated cost at reference rates: set `PRICE_IN_PER_M` and `PRICE_OUT_PER_M` (USD per million tokens) and re-run the evaluator to fill this in.
  Illustrative sensitivity for this token volume (not a real price list):
  - at $0.25/M in and $1.0/M out: $7.82 total, $0.0156 per request
  - at $1.0/M in and $4.0/M out: $31.28 total, $0.0626 per request
  - at $3.0/M in and $15.0/M out: $115.08 total, $0.2302 per request

Caveats:
- The run was resumed several times (one client object per resume, cached traces reused), so calls exceed the 1500-call ceiling of a single client.
- Only successful responses report usage; failed or retried requests are not counted, so true consumption can be slightly higher.
- Cases that fell back to the deterministic row still show the calls spent before failing.
- Smoke tests, the 37-case sample run and diagnostics are excluded.
