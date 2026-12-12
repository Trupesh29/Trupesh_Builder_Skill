# Performance, scalability and reliability

**Load when:** latency, memory, large data, bundle size, concurrency, reliability or scaling matter.

- Define workload and user-visible performance goal with assumptions; distinguish p50 from tail latency, cold vs warm, client vs server and test environment vs production. Measure before optimizing. Do not invent load results or promise scale without evidence.
- Trace critical path: network requests, server execution, database queries, rendering, payload size and external dependencies. Address measured bottlenecks first. For UI, consider loading behavior, layout shifts, long lists, expensive assets and responsiveness; keep animation performant and accessible.
- Use bounded queries, streaming/pagination/virtualization when warranted, batching and appropriate indexes. Introduce caching only with known invalidation, tenant isolation and freshness rules. Control concurrency and backpressure for jobs; bound retries and timeouts. Avoid speculative distributed architecture.
- Model failure modes: dependency unavailable, slow request, overload, duplicate event, partial write, restart. Provide safe degradation and accurate status; avoid losing data or silently fabricating success. Define appropriate reliability indicators, alerts and recovery behavior for the environment.

## Evidence
Capture actual measurements with reproducible workload, version, configuration, sample size and limitations. Compare before/after under equivalent conditions. Test correctness after optimization, especially stale data and races. Distinguish local benchmark from production performance. If no measurement is available, present hypotheses and a measurement plan rather than declaring improvement.
