# EXPLAIN_THE_NUMBER — hackerrank-orchestrate-december26

Every measured number must be explainable. A number without provenance is a claim, not a metric.

---

## Required metadata

For each metric reported in docs, PRs, notebooks, or milestone statements, declare:

1. **Source artifact**
   - evaluation JSON path
   - benchmark artifact path
   - notebook output path
   - command output path

2. **State**
   - data/corpus state
   - model/provider
   - mode/run label
   - branch/commit when behavior changed

3. **Run structure**
   - number of runs
   - median or mean when multiple runs exist
   - whether manual review occurred

4. **Time**
   - `generated_at` for any generated artifact

5. **Boundary**
   - what the number does **not** prove

---

## Bad example

```text
Accuracy improved from 80% to 90%.
```

## Better example

```text
Answer hit improved 44/55 → 45/55.
Source: .evaluation-local/skill_eval_workflow-change-1.json
Runs: 3
Corpus: local acceptance subset
generated_at: 2026-12-04T00:00:00Z
Boundary: does not prove citation page quality improved.
```

---

## Enforcement tool

Run:

```bash
python scripts/evaluation/check_metric_evidence.py
```

The checker scans controlled docs for fraction-form metrics and warns when a metric line has no evidence marker. Warnings are review items, not silent passes.

---

## Project application — campaign metrics

- Every value in `decision_metrics_json` must trace to named report IDs
  (outcome/secondary/delivery) cited in `evidence_refs_json` — spend and
  qualifying-outcome counts included when a cost-per-outcome is claimed.
- A secondary rate is always reported with its numerator/denominator story;
  `null` (pending/unavailable) is never rewritten as `0` (KNOWN_TRAPS #4).
- Dataset counts quoted in docs (rows, briefs, media) carry their measurement
  date + command (TESTING_GUIDE §1) and are re-measured, never carried over.
- Token/cost figures in `usage_report.md` come from the final run's
  instrumentation only — never estimated from a different run or model.

## Hard rules

Never:

- invent a metric to fill a table
- copy an old metric into a new comparison without a source
- turn a missing metric into `0` to look stable
- report a single non-deterministic model run as a conclusion