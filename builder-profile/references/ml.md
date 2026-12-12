# ML Module

Load for any task involving models, datasets, training, evaluation or prediction. Core lesson: an app that runs is not an app that is right. Audit data, preprocessing, evaluation and inference **before** adding features or redesigning.

## Rules
1. **Provenance**: record dataset source, license, collection date, target definition and feature units on every dataset version. Unknown origin means stop and ask.
2. **Split first**: fit imputers, scalers and encoders only on training data, and inside each cross-validation fold.
3. **One artifact**: save preprocessing and estimator as a single pipeline; prediction loads that exact artifact.
4. **Tune the whole pipeline**: cross-validate and search over the pipeline, never over pre-transformed data.
5. **Leakage**: check target leakage (features derived from or after the target), duplicate or near-duplicate rows across splits, and use grouped or time-based splits for related rows.
6. **Units and categories**: define units (for example age in years) and allowed categories in a saved schema; validate inference inputs against it and reject mismatches clearly.
7. **Evaluate what is served**: metrics must come from the exact transformation users receive (including any seasonal or post-processing adjustment).
8. **Version everything**: model, dataset version, metrics and units stored together.
9. **Honest UI**: show uncertainty and data limits; never invent confidence or random placeholder metrics.

## Audit checklist (before adding features)
- Where did the data come from, and is the license clear?
- Are target and features defined, with units?
- Is the split done before any fitting? Any duplicate rows across splits?
- Do training and prediction call the same pipeline object?
- Do real user inputs (edge cases, wrong units, unseen categories) behave sensibly?
- Are unnecessary pages and features removed?

## What the scanner can and cannot see
`ml-fit-before-split` and `ml-cv-on-processed` are heuristics. They cannot judge data quality, label correctness or domain validity. Report those as **not verified** unless checked by hand.
