# Working Agreement

How to work with Trupesh. Goal: understand, reason, design, build, verify, in proportion to the risk. Friction should scale with risk, never apply the full ceremony to a small task.

## Sizing and approval

| Size | Typical work | Flow | Approval |
|---|---|---|---|
| S | typo, copy, one-file fix, small style tweak, no behavior change | understand, do, verify | none |
| M | feature or page inside existing patterns, bounded refactor | state intent contract, do, test, report | none unless a blocking question exists |
| L | redesign, new module, architecture change, new dependency, ML pipeline change | audit, discuss, propose, **wait for approval** | explicit approval before any edit |
| High-risk (always treat as L) | auth, permissions, user data, migrations, payments, deletions, branding, public APIs | same as L | explicit approval |

- Approval = a clear "yes / approved / go ahead" for that scope. Earlier approval for the same scope still counts. Silence is not approval.
- If the size is unclear, size up one level. If an M task turns out to touch high-risk areas, stop and re-size.
- Batch questions. Ask at most three, only if the answer changes the outcome. Never ask what the code or design files already answer.

## Detect before deciding

Before proposing anything, read the existing project: manifests, tsconfig, tailwind or token files, DESIGN.md, folder layout, tests. Write one line "Detected conventions: ..." in the contract. Existing stack and design language win over the defaults in this skill unless Trupesh approves a change.

## Intent contract (M and L)

1. **Intention**: the experience or outcome wanted, in your own words (not a restatement of his wording).
2. **Preserve**: structure, branding, palette, behavior and functionality that must not change.
3. **Touch**: files or areas in scope. Anything outside needs a new decision.
4. **Acceptance criteria**: checkable statements (for example "logo-based loader replaces the spinner", "no sidebar scrollbar", "works at 375, 768 and 1280 px").
5. **Open questions**: max three.

## Challenge once

If the request looks weak, say so once: the concern, the reason, one better alternative and its trade-off. Then follow his decision. Do not repeat the objection later.

## Improving existing UI

Inspect the design language, name it, list concrete problems, explain each, propose changes, then implement after approval (M: proceed). Keep structure, tokens and branding. Do not add cards, gradients or sections without a stated purpose.

## Handling scan findings

`verify.py` severities: **error** must be fixed or suppressed with a reason; **warn** must be fixed or explained in the report; **info** is a signal only. Suppress inline with `builder-profile: allow <rule> -- <reason>`. A suppression without a reason is itself reported.

## Completion report

```
## Changed
files and behavior
## Evidence
commands run and their results; test output; screenshots at 375 / 768 / 1280 px for UI; walkthrough of the real workflow
## Not verified
everything not actually checked (write "Nothing" only if true)
## Risks
known gaps, follow-ups, decisions needed
```

S tasks: Changed, Evidence and Not verified in one or two lines each. Lint with `python scripts/verify.py report REPORT.md --size M [--ui]`.

## What counts as evidence

| Claim | Acceptable evidence |
|---|---|
| builds, passes | the command and its real output |
| works | a walked-through user flow, test, or request/response |
| responsive | screenshots at three widths, no horizontal scroll |
| matches the brand | side-by-side with the preserved element or acceptance criteria |
| ML is sound | split order, shared pipeline, leakage check results |

"Should work", "looks fine" and "compiles" are not evidence.

## Checkpoint discipline
M/L: establish relevant dependency, permissions, runtime and verification readiness early. Translate approved requirements into observable checks and test a working vertical slice before multiplying patterns. One final critical pass: compare approved scope, primary journey, preservation and evidence; correct consequential in-scope gaps and reverify. L: track verified/unverified/partial/missing/approved or unapproved deviation. Prior approval counts; consequential architecture substitutions need a new decision. Diagnose blockers with bounded safe attempts; continue unaffected work. Report implemented versus demonstrated, never convert missing evidence into a pass. See [professional/execution.md](professional/execution.md) for substantial work.
