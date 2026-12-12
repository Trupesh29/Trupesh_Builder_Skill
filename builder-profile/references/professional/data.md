# Data architecture, databases and analytics

**Load when:** changing schemas, data import/export, queries, analytics, retention or persistent state.

- Define data entities, identity, ownership, relationships, units, timestamps/time zones, lifecycle and invariants. Select storage according to consistency, access patterns, data sensitivity, scale and existing constraints. Enforce integrity with appropriate constraints and transactions; test that enforcement is actually enabled.
- Plan migrations for existing data: compatible changes, backfill, verification, rollback or documented forward recovery. Test upgrade and downgrade where supported against representative data; for irreversible migrations use an approved backup/restore strategy. Do not drop or overwrite user data without explicit approval. Separate development/demo from real data.
- Define metric grain, time window, filter, denominator, null treatment, deduplication and source. Reuse canonical logic for related views. Check aggregate totals against detail records; avoid misleading labels or static claims. Label seeded or synthetic data explicitly.
- Bound queries and exports where appropriate. Consider indexes against actual query patterns, pagination, stable sorting and consistency of reads. Do not add caches until freshness and invalidation semantics are known. Test import limits and schema validation at the server.
- Handle privacy, retention, deletion and backup requirements according to the domain. Do not expose sensitive records in logs, UI or test fixtures; use safe representative data. Document provenance and licenses when ingesting external data.

## Evidence
Verify migrations, constraints, reconciliation, persistence after restart and realistic edge cases. Distinguish schema existence from enforcement. For data pipelines, test idempotent processing, duplicates, malformed input and partial failures. Record observed values and query/test results, not invented data quality claims.
