# GLOSSARY — hackerrank-orchestrate-december26

> Ubiquitous language of the domain. Add terms as the domain model sharpens;
> definition ≤ 2 lines. The `domain-modeling` + `grill-with-docs` skills feed this file.

| Term | Definition |
|---|---|
| case | One scored marketing request (`case_id`) in `dataset/marketing_requests.csv`; one `output.csv` row per case. |
| campaign | A client engagement (`campaign_id`, 30 total) with a brief in `dataset/campaign_briefs/*.md`. |
| scope | A fundable placement (`scope_id`): country/region/audience/platform slice with eligibility + `max_spend_usd` (`case_scopes` table). |
| ad variant | One creative version (`ad_id` in `ads` table); `ad_source` marks campaign vs peer ads. |
| delivery | One actual run of an ad in a scope (`delivery_id`); joins scope, ad, spend, and its outcome/secondary reports. |
| primary metric | The objective to optimize per request: `cost_per_outcome`, `max_confirmed_outcomes`, or `net_value`. |
| secondary metric | The metric with a limit to protect (`secondary_metric` + operator + limit in the request); computed from numerator/denominator reports. |
| qualifying outcome | The `success_event` counted as success (per brief + question wording), not raw clicks/installs. |
| as_of | Decision cutoff of a request; evidence reported/settled after it cannot be treated as confirmed. |
| ad limit | Ad-level spend cap (`ad_limits` row, effective from `effective_on`); second cap layer on top of the scope cap. |
| rollout allocation | Money in `allocations_json`; only these deduct from `unallocated_budget_usd`. Proposed-test cost is reported separately. |
| evidence packet | The deterministic tool output (brief, scopes, deliveries, metrics, caps, AB records) handed to the agent layer for one case. |
| source_id | The ID cited in `evidence_refs_json` (report, comparison, segment, scope, limit…) backing a claim. |
| status (metric) | `confirmed` / `pending` / `partial_window` / `unavailable` / `projected` — settlement state at `as_of`, per `dataset/output_json.md`. |
