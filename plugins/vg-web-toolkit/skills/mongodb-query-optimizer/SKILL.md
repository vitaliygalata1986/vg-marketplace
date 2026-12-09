---
name: mongodb-query-optimizer
description: Optimize MongoDB query plans, aggregation pipelines, and indexes. Use when a MongoDB workload has a slow query, an indexing question, or a performance investigation. Routine query authoring only needs this skill if query cost or indexing matters.
license: Apache-2.0
metadata:
  version: "1.1.0"
  labelText: "Analyze MongoDB query plans and index choices."
---

# MongoDB Query Optimizer

> Modified for VG Web Toolkit to support analysis from code and limit access to runtime data.

1. Identify the MongoDB version, query shape, filter and sort fields, projection, cardinality, and current indexes from application code, schemas, and migrations. Use this information to suggest candidate indexes when runtime evidence is unavailable.
2. For an authorized target, start with available sanitized plans or with `collection-indexes` and `explain` via an existing client or configured MongoDB MCP. Begin with `queryPlanner`. Request execution statistics only when the query is safe to execute and the target can tolerate the work. If enabled and authorized on Atlas, scope Performance Advisor to the relevant namespace, window, and operation. Prefer redacted shapes and aggregate statistics to raw logs or sample documents.
3. Read the relevant reference and compare the winning plan with the query's actual workload. Check examined keys and documents, documents returned, blocking sorts, and existing index coverage. Weigh effectiveness against storage and write overhead. Consider schema or query changes when the index alone would leave the bottleneck.
4. For an index proposal, describe build impact and how to measure it. Verify with an equivalent plan and workload when available. Apply index changes through the existing migration or operations workflow within the user's authorization. Report source-based estimates separately from observed results.

- [Index design and plan interpretation](references/core-indexing-principles.md)
- [Query and index anti-patterns](references/antipattern-examples.md)
- [Aggregation optimization](references/aggregation-optimization.md)
- [Update query examples](references/update-query-examples.md)
- [MongoDB explain results](https://www.mongodb.com/docs/manual/reference/explain-results/)
