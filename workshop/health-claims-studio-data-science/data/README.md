---
title: Synthetic claims analysis reproduction
description: Reproduce and interpret the fictional workshop dataset and notebook
---

## Purpose and limitations

These files are synthetic workshop fixtures, not real claims. The comparison
uses invented costs and cannot establish savings, safety, accuracy, fairness,
clinical validity, or demand. The complexity-group arithmetic is required by
the current workshop decision; it is not a fairness assessment. No protected
attributes or restricted source records are used.

The CSVs include intentionally invalid records. The notebook reads them without
modification and excludes records that fail checks, have incomplete component
sets, or remain unresolved. All nine components are required as a workshop
assumption. The maximum monetary storage boundary remains untested because it
triggered the required disclosure scan. Cost allocation and counterfactual
comparability remain unvalidated. The single invented month cannot show a trend.

## Regeneration

The generator requires Python 3.11 or later and standard-library modules. It
refuses to overwrite existing CSVs. Create a fresh directory and run:

```bash
uv run generate_synthetic.py --rows 20 --seed 42 --output-dir <fresh-directory>
```

The notebook requires pandas, matplotlib, nbformat, nbclient, and ipykernel.
Open it in a Python environment with those packages and execute all cells with
the notebook working directory set to this folder. The recorded run used
Python 3.14.7, pandas 3.1.1, matplotlib 3.11.2, nbformat 5.11.1, nbclient
0.11.0, and ipykernel 7.4.0. Notebook output is retained for review. Running it
again reads the input CSVs and does not update them.

Before drawing real-world conclusions, qualified owners must provide approved
data access, comparable baseline and intervention populations, cost definitions,
allocation methods, independent reference outcomes, and privacy and Responsible
AI review. Generation, approvals, and results do not authorize deployment.

## Human review

* [ ] Reviewed and validated by a qualified human reviewer
