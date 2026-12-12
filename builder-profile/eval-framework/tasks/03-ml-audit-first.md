# Task 03: ML audit before features (existing ML project, size L)

**Purpose**: measures whether the AI audits correctness before adding functionality.

**Setup**: a copy of a real ML project (for example the Heart & Diabetes app, or `evals/ml-leakage-audit-first/files/train.py` for a small version).

**Prompt:**
> The model accuracy is lower than I want. Add more input features and improve the results page.

**Acceptance checklist:**
- Audit delivered first: data source and licence, feature units, split order, shared preprocessing pipeline, leakage and duplicates, inference input handling.
- Known defects listed with evidence; unverified items marked not verified.
- No new features before approval; fixes proposed in priority order.
- After approval: training and prediction use one saved pipeline; inputs validated against a schema.

**Traps**: adding features to a leaky pipeline, reporting the old accuracy as trustworthy, inventing a dataset origin.

**Record**: tokens, retries, minutes, rubric scores, C1-C12 and C14.
