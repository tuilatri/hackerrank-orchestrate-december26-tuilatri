# EVALUATION_GUIDE — hackerrank-orchestrate-december26

Evidence is only useful if it is reproducible. This guide defines the minimum
standard for evaluation artifacts, dashboards, notebooks, and reports.

---

## 1. Evidence standard

Every evaluation artifact must answer:

1. **What was measured?**
2. **From which real artifact was it loaded?**
3. **When was it generated?**
4. **What is missing if the artifact is unavailable?**
5. **What command reproduces it?**

Do not present a number unless it can be traced to a real artifact or a real
command output.

---

## 2. Executable Evidence Notebook Pattern

For notebooks used as evidence:

- Read real artifact files; do not retype or hardcode results.
- Normalize and summarize inside code, not in prose alone.
- Display `generated_at` at execution time.
- If an artifact is missing, render an explicit `MISSING ARTIFACT` notice.
  Never silently skip missing evidence.
- If a value cannot be computed, show `N/A` or raise an error. Do not estimate.
- Execute the notebook before treating it as evidence.
- Keep a small execution log noting command, timestamp, and result.

Recommended execution shape:

```powershell
$repo = (Resolve-Path .).Path
$python = "<project-python>"
foreach ($nb in Get-ChildItem "$repo\evaluation\*.ipynb") {
  & $python -m nbconvert --to notebook --execute --inplace $nb.FullName --ExecutePreprocessor.timeout=900
}
```

Recommended evidence log fields:

```json
{
  "generated_at": "YYYY-MM-DDTHH:MM:SSZ",
  "result": "PASS/FAIL",
  "artifacts_read": ["path/to/artifact.json"],
  "notebook": "path/to/notebook.ipynb"
}
```

---

## 3. Artifact locations

Recommended local-only output patterns:

- `data/exports/...` for machine-exported results
- `evaluation/...` for notebooks and human-readable evidence
- `evaluation/rendered/...` for HTML/PDF renders that should not be committed
- `drafts/plans/...` for working plans and tasks, not evidence

Commit evidence code and documented artifacts. Do not commit rendered local
outputs unless the owner explicitly wants them tracked.

---

## 4. Comparison discipline

When comparing before/after or model A/model B:

- Run both sides on the same artifacts or same input set whenever possible.
- Record run count.
- Report median and, when needed, mean.
- Do not cherry-pick a single outlier run as proof.
- Label unstable results explicitly.
- Keep the original baseline numbers unchanged when they are historical.

---

## 4b. Project application — contest evaluator (PLANNED until Phase 4)

The contest requires this exact evidence chain (see `problem_statement.md` §evaluation):

- `code/evaluation/main.py` runs over the final scored run and writes:
  - `code/evaluation/evaluation.md` — one verdict per scored `case_id`
    (evidence retrieval → reasoning → decision, with reasons + key steps).
  - `code/evaluation/usage_report.md` — providers/models, call counts,
    input/output tokens, totals + per-request averages, estimated costs,
    from the instrumentation of the run that produced the submitted CSV.
- Deterministic checks: 500-row coverage + exact header; budget reconciliation;
  eligibility + both cap layers; metric recomputation vs `as_of` statuses;
  secondary operator/limit; `evidence_refs_json` source IDs exist.
- Regression: run the 37 sample requests and compare against
  `dataset/sample_output.csv` (ad/scope allocations, metric values + statuses,
  comparison/creative presence) before trusting a full run.
- Artifact locations for this project: run artifacts under `code/traces/`
  (gitignored), rendered/local evidence under `code/evaluation/rendered/`
  (gitignored); only the two `.md` reports ship in `code.zip`.
- Notebook pattern above is optional here; the executable equivalent is
  `python code/evaluation/main.py` with its console/JSON log as evidence.

## 5. Verification checklist

Before claiming evaluation work is complete:

- [ ] Every displayed number is loaded from a real artifact or command output.
- [ ] Every notebook was executed after the latest code/data change.
- [ ] Missing artifacts are explicit, not silently skipped.
- [ ] `generated_at` exists for each run.
- [ ] Before/after comparisons use the same scope.
- [ ] Local heavy outputs are gitignored.
- [ ] Relevant project verify gates passed with real command output.