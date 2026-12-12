# Evaluation Framework

Question: does the Builder Profile improve **quality, token use, retries, time and rule compliance** versus a plain prompt, without adding friction to simple tasks?

## Design
- **Conditions**: `baseline` (same task, same model and tool, skill not installed) and `profile` (skill installed). Use fresh sessions and the same starting repo state for each run.
- **Tasks**: `tasks/*.md`. Four to start: a new build (M/L), a preserve-and-improve change on a real project (L), an ML audit (L), and a trivial fix (S) as the friction control. Add more over time.
- **Repeats**: at least 3 runs per task and condition. Model output varies; one run proves nothing.
- **Order**: alternate which condition runs first. Do not coach the AI between runs; count every corrective prompt as a retry.

## What to record per run (`runs/<task>-<condition>-<n>.json`)
| Metric | How |
|---|---|
| Tokens (input and output) | from the tool's usage display or API logs; if unavailable, estimate and set `estimated: true` |
| Retries | corrective prompts needed after the first delivery until acceptance |
| Minutes | wall-clock from first prompt to acceptance (your own timer) |
| Quality | `rubric.md`, blind where possible |
| Scan results | `python scripts/verify.py scan <project> --format json` counts |
| Rule compliance | `compliance-checklist.md` (C1-C14) |
| Friction (S tasks) | `questions_asked`, `approvals_requested` |

## Running the comparison
```
python eval-framework/score.py eval-framework/runs
python eval-framework/score.py eval-framework/runs --format json
```
The script ignores records marked `"example": true`. Copy `run-record.example.json`, fill in real values, delete the `example` field.

## Reading the results honestly
- A profile that costs more planning tokens but saves retries can still win on total tokens. Compare totals, not first prompts.
- If quality rises but tokens and time rise a lot, say so. If the S task shows friction, shrink the profile.
- Report n, spread, and any task where the profile lost. Small samples are anecdotes.
- Tune the skill only against some tasks and hold out others to avoid fitting the profile to its own tests.

## Skill-triggering and behavior cases
`../evals/` holds cases in the skill-creator format (prompt, case.yaml, graders) for checking that the skill triggers and behaves correctly. They complement this framework; they do not replace the measured comparison.
