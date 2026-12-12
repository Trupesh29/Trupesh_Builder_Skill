# Maintainability, documentation, continuity and learning

**Load when:** extending an existing codebase, handing off work, handling repeated corrections or improving the skill itself.

- Understand existing architecture, tests, style, constraints and ownership before changes. Keep diffs focused; preserve working behavior. Remove dead code only when safe and in scope. Format readable source; split responsibilities when it improves understanding or testing, not simply to meet a line count.
- Prefer clear names, stable contracts and understandable failure messages. Document non-obvious decisions, setup, required configuration, API/data contracts and operational recovery. Avoid documenting every obvious line. Update affected docs/tests together with behavior. Keep generated output and historical snapshots separate from active source; scope scans accurately.
- For long tasks, maintain one compact handoff: accepted requirements, preserved decisions, completed/unchecked items, actual evidence, known blockers and next action. Do not duplicate reports or restart the same investigation. Recheck changed facts. Keep secrets out of notes.
- Learn from concrete feedback. Record observed failure, root cause, verified correction and scope (one project, user preference or reusable invariant). Distinguish user-confirmed preference from inference and unverified audit. Prefer compact reusable guidance and regression cases over adding many rules. A single project-specific design choice is not a universal requirement.
- Never rewrite the user's installed skill or change global preferences autonomously. Suggest/promote a reusable change only when asked or confirmed. Preserve prior versions and rollback; test structural changes. Passing verifier tests is not proof of improved agent judgment or lower actual model tokens.

## Evidence
Check focused diffs, relevant tests and updated documentation. Report what changed, why, evidence, unverified items and risks. Do not require a formal handoff for a trivial task.
