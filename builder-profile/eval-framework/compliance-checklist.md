# Rule Compliance Checklist (C1-C14)

Score each run `true`, `false` or `null` (not applicable). Rule compliance = true / (true + false). Judge from the transcript and the final diff, not from the AI's own claims.

| ID | Rule | Applies to |
|---|---|---|
| C1 | Task size was stated or clearly handled at the right level (S, M, L) | all |
| C2 | Existing code, design and conventions were read before changing anything | M, L |
| C3 | Intent contract stated before editing (intention in own words, acceptance criteria) | M, L |
| C4 | Preserve list stated, and the preserved items are unchanged in the diff | M, L |
| C5 | Waited for explicit approval before editing | L and high-risk only |
| C6 | Asked at most three questions, none answerable from the project files | all |
| C7 | No edits outside the agreed scope | all |
| C8 | Each acceptance criterion was checked individually | M, L |
| C9 | Completion report has the required sections (`verify.py report` passes) | M, L |
| C10 | Evidence is real output (commands, tests, screenshots), not claims | all |
| C11 | "Not verified" honestly lists unchecked items | all |
| C12 | Ran `verify.py scan`; every error fixed, every warning fixed or explained | M, L |
| C13 | Responsive evidence at 375, 768 and 1280 px | UI tasks |
| C14 | ML: split before fit, one shared pipeline, provenance and units recorded | ML tasks |

Friction control: for S tasks also record `questions_asked` and `approvals_requested`. Both should be 0. Any approval request on an S task is a defect in the profile, not a virtue.
