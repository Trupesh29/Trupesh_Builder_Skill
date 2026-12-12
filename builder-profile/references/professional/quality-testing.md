# Quality engineering and critical review

**Load when:** selecting verification for a nontrivial change, diagnosing regression risk or reviewing release readiness. Existing quality gates remain authoritative.

- Convert approved acceptance criteria into observable checks. Prioritize by consequence, likelihood, changed behavior and user journey. Use fast unit tests for pure logic, integration tests for boundaries and persistence, contract tests for shared promises, browser journeys for user interactions, and manual review where judgment matters. Do not maximize test counts for their own sake.
- Test the happy path plus relevant invalid, empty, boundary, permission, concurrency and failure cases. Keep deterministic fixtures and clear assertions. Test the actual behavior that was added, not only old tests. Avoid weakening assertions or changing expected results to hide defects. Distinguish flaky infrastructure from a reproducible product failure.
- Evidence ladder: source inspection proves source properties; builds/types prove compilation; unit/API tests prove tested behavior; live requests prove observed runtime responses; browser interaction proves tested journeys; rendered review supports visual observations; accessibility checks cover tested criteria; human acceptance confirms subjective fit. None substitutes for all the others.
- Reuse evidence from unchanged code. Run the smallest checks that establish claims, then rerun affected checks after corrections. A missing prerequisite makes downstream evidence unavailable. A scanner is a heuristic, not an acceptance oracle.

## Bounded pre-delivery review (M/L)
Compare delivered scope, primary journey, architecture, data integrity, design and available evidence against approved intent. Identify consequential issues, fix safe in-scope defects and reverify affected work once. L: classify requirements as verified/unverified/partial/missing or approved/unapproved deviation. Escalate genuinely blocked or unapproved changes. Preserve real test outputs and report residual risks. No ceremonial review for a simple S edit.

For each substantial requirement, name a concrete acceptance test (e.g., invalid POST rejected, valid POST persisted, count reconciles after restart). Verify each critical slice before expanding it. Static source checks are useful diagnostics, not evidence of running interactions. Keep independent evidence levels and record corrections; no extra experiments by default.
