# Architecture, backend and integration

**Load when:** selecting system boundaries, changing an API or service, adding jobs/integrations, or implementing business logic.

- Start from workload, data guarantees, ownership, trust boundaries, failure modes and existing stack. Compare the simplest viable alternatives (in-process service, modular monolith, separate worker/service) on actual requirements, not prestige. Do not introduce queues, caches, microservices, WebSockets or abstractions without a demonstrated purpose. Do not substitute approved architecture silently.
- Define interfaces before expansion: request and response schema, units, validation, errors, pagination/filter semantics, authorization, side effects, concurrency and version compatibility. Put enforcement and state transitions on the server. Use consistent errors and correlation IDs without leaking internal or sensitive details.
- Transactions protect invariants. For competing writes, use appropriate uniqueness, version checks or locking. Define idempotency for retried side-effecting operations; avoid duplicate payment, job or notification effects. For async jobs, distinguish queued, running, succeeded, failed, cancelled and retry eligibility; persist enough state to resume safely. Retry only suitable transient failures with bounds and backoff.
- External calls need timeouts, validation, bounded response sizes and failure handling. Verify actual provider contracts; isolate secrets and use least privilege. Make integration failures visible; never return a fake successful response.
- Keep modules reviewable and responsibilities testable. Prefer established patterns over new dependencies. Document consequential architecture decisions, including rejected alternatives and rollback/upgrade implications.

## Evidence
Prove a full slice through request, business logic, persistence and observable outcome. Test success, invalid inputs, authorization, important race conditions and failure paths relevant to the changed contract. Check actual runtime and integration behavior where permitted. Do not equate an HTTP 200 with a correct business outcome.
