# Delivery, DevOps, deployment and operations

**Load when:** preparing a release, changing runtime configuration, CI/CD, deployment, monitoring or production operation.

- Establish supported runtime versions, dependency locks, configuration schema and reproducible setup. Document commands and prerequisites; actually run relevant startup and health checks. Detect missing services/credentials early. Separate demo, development, staging and production; fail safely on insecure production defaults.
- Build artifacts from versioned source. CI should run relevant lint/type/build/test/migration checks. Verify packaging, env injection, database migration order, readiness and failure propagation. Keep secrets out of artifacts and logs. Avoid changing production without explicit authorization and a safe rollout plan.
- Plan deployment with compatibility, backups, rollback or forward recovery, health/readiness checks and data migration safeguards. Check provider documentation and current constraints before choosing an external service. For local demos, do not add orchestration or cloud infrastructure unnecessarily.
- Instrument useful structured logs, request/job identifiers, error rates, latency, resource usage and relevant business health indicators. Avoid collecting sensitive payloads. Make alerts actionable and define owner, threshold and runbook where appropriate. Respect actual traffic and cost budgets.
- Distinguish deployable artifact from deployed service, and running process from verified application. If external deployment is unavailable or not authorized, provide accurate local evidence and the smallest remaining setup action.

## Evidence
Record real build/start/deploy results, health responses, critical journey checks and rollback/recovery verification where feasible. For production changes, confirm authorized environment and final state. Never invent a public URL or claim deployment without verifying it.
