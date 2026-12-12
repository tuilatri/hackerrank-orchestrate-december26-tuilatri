# SKILL_EVAL — hackerrank-orchestrate-december26

Use this document when adding or changing a skill, rule, prompt, workflow, model routing behavior, or evaluation harness.

Goal: compare real behavior before and after the change instead of trusting a claimed improvement.

---

## Non-negotiable rules

1. Do not edit answer keys to pass.
2. Do not compare different data/corpus states without explicitly saying so.
3. Do not declare improvement from a single non-deterministic run.
4. Do not loosen acceptance thresholds to make treatment look better.
5. Missing artifacts must be reported, not skipped silently.

---

## Baseline vs treatment

- **Baseline**: current approved behavior/config.
- **Treatment**: changed skill/prompt/workflow under test.

Example:

```bash
python scripts/evaluation/skill_eval_harness.py \
  --baseline path/to/baseline_artifact.json \
  --treatment path/to/treatment_artifact.json \
  --name workflow-change-1 \
  --skill example-skill \
  --branch <branch> \
  --commit <commit> \
  --model <model-or-provider>
```

The harness does not run the model or OCR. It compares real artifacts produced by the project’s own acceptance/evaluation harness.

---

## Metrics to compare

At minimum:

- correctness/answer metric if present
- quality/context metric if present
- citation/evidence metric if present
- refusal/miss metric if present
- latency or cost metric if present
- fallback/cloud metric if present

Project metrics for this repo (agent/prompt/model changes): sample-regression
agreement with the 37 worked plans (allocations + metric values/statuses),
evaluator deterministic pass rate over 500 cases, citation-existence rate,
and tokens/cost per request from `usage_report.md` instrumentation.

For non-deterministic outputs:

- run at least 3 times per side
- report median and mean
- identify unstable metrics explicitly

---

## Output

The harness writes local-only evidence:

- `.evaluation-local/skill_eval_<name>.json`

Required fields:

- `generated_at`
- baseline/treatment artifact paths
- run structure and metrics
- delta
- branch/commit/model/corpus-root when supplied
- status `PASS`, `NEEDS-REVIEW`, or `INCOMPLETE`

`NEEDS-REVIEW` is returned when different metrics disagree. That is an owner decision, not automatic failure.

---

## Review checklist

- Did a low-level defect get fixed, or was it only hidden?
- Did fail-closed behavior improve or regress?
- Did quality improve without losing coverage?
- Did refusal behavior change for a defensible reason?
- Were baseline and treatment produced on comparable states?