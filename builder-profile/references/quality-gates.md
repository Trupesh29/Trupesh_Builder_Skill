# Quality Gates

A step is complete only when its gate has evidence. Scripts catch some patterns; the rest needs a human or a real run. Never present a script pass as full verification.

## Universal gates

| Gate | Evidence |
|---|---|
| Runs | documented command starts the project from a clean setup; real output shown |
| Builds and types | production build and type check pass |
| Tests | new behavior has tests; existing tests still pass |
| Real data | no random, placeholder or hard-coded values on user-facing screens; numbers across screens agree |
| Responsive | screenshots at 375 / 768 / 1280 px; no overlap or horizontal scroll |
| States | loading, empty, error, success, disabled exist for every data view |
| Accessibility | visible focus, reduced-motion honored, labels, 44 px touch targets |
| Claims match enforcement | UI limits, formats and permissions equal server behavior |
| Preserved | everything on the preserve list is unchanged |
| Report | four sections, evidence is concrete, not-verified is honest |

## ML gates (see `ml.md`)
Provenance and units recorded; split before fitting; one saved pipeline for training and prediction; tuning on the whole pipeline; leakage and duplicate check; inference inputs validated against a saved schema.

## What `scripts/verify.py scan` checks (heuristic, context-aware)

| Rule | Signal | Notes |
|---|---|---|
| random-data | randomness near metric-like names in user-facing code | error only with strong context; ids, animation and tests are ignored |
| placeholder-content | lorem ipsum, mock/dummy data names, TODO near "complete" status | tests, demos and docs ignored |
| hardcoded-localhost | localhost URLs in source | env reads, config, tests ignored; network calls rank higher |
| off-token-color | hex colors not defined in project tokens | needs tokens; chart files may legitimately differ, explain |
| file-size | long files with many top-level definitions | signal only, never fails the run |
| missing-migrations | `create_all` with no migration revisions | |
| ts-not-strict | tsconfig without `strict` | warn for new projects, info for existing |
| limit-drift | UI mentions an MB limit the server does not enforce | heuristic |
| unpinned-python | requirements without pins or lock | warn for new projects, info for existing |
| ml-fit-before-split | preprocessor fit before `train_test_split` in one function | heuristic: trace the call order |
| ml-cv-on-processed | cross-validation or search on pre-transformed data | heuristic |
| ml-no-provenance | ML code with no provenance or data card | info |

It does **not** check: visual quality, brand fit, responsiveness, real workflows, or whether numbers agree across screens. Those need screenshots, tests or a human.

## Evidence ladder
Record only relevant levels independently: source inference; build/lint; automated behavior/contract tests; actual runtime/persistence; browser interaction; rendered visual review; accessibility checks; human acceptance. None substitutes for another. Before M/L work map the core requirements to checkable behavior. Prove primary journey and important failure cases incrementally. New functionality needs new evidence, not merely old passing tests. Final bounded review: fix in-scope issues and rerun affected checks. Release-ready means required gates are met, not just code exists. Missing browser or package access stays unverified. See [professional/quality-testing.md](professional/quality-testing.md).
