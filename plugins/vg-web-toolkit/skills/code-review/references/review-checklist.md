# Review Checklist

Apply sections according to the diff and the observed stack.

| Area | What to inspect |
| --- | --- |
| Behavior and compatibility | Trace changed inputs, outputs and callers. Check empty, error and boundary cases, existing persisted data, and public contracts used by external clients. |
| Async and concurrency | Inspect ordering, cancellation, timeouts and cleanup. Consider retries, duplicate submissions and concurrent updates where the change can repeat side effects. |
| API and trust boundaries | Compare validation and serialization with the public contract. Trace authentication, per-resource authorization, safe error responses and sensitive fields through shared middleware and handlers. Review defensive controls using source and authorized test fixtures. |
| Persistence | Inspect constraints, query shape, transaction boundaries and ownership filters. For migrations, verify old data, rollout order, locking and recovery under the deployed database version. |
| Browser behavior | Inspect loading, empty and error states, keyboard use, focus, accessible labels and narrow screens. Exercise persistence across reloads when relevant. |
| Runtime and dependencies | Check supported runtimes, lockfile changes, existing CI scripts, environment variable names and build/runtime boundaries. Corroborate dependency advisory claims with authoritative sources. |
| Evidence | Prefer tests that assert observable behavior. Match evidence to the reviewed snapshot and state what remains unverified. |
