---
name: wp-mysql-best-practices
description: "Use for WordPress database schema, WP_Query performance, postmeta, options, transients, wpdb, dbDelta and migrations on MySQL or MariaDB. Skip PostgreSQL, MongoDB and routine presentation edits."
---

# WordPress storage on MySQL and MariaDB

1. Confirm engine, exact version, SQL mode, charset, collation, storage engine, site/network and table ownership using configuration or sanitized evidence. No production connection is needed for a source review.
2. Map data to [core tables and APIs](references/storage.md). Prefer WP_Query, metadata, taxonomy and Options APIs where they preserve hooks, visibility, caching and invalidation. Use WooCommerce CRUD for orders under either storage backend.
3. For justified SQL, use `$wpdb` table properties or a validated dynamic prefix, prepared values, bounded result sizes and stable ordering. Use [query and index checks](references/queries.md) for N+1, autoload, postmeta and EXPLAIN. Do not assume MySQL and MariaDB plans or features match.
4. For a new table document why an existing API is insufficient. Design a versioned, repeatable migration using [schema and recovery checks](references/migrations.md). Require explicit approval for destructive SQL, deletion or production changes. Never execute data-changing commands to diagnose a plan.
5. Compare equivalent results, permissions, query counts and latency on a disposable dataset. Verify rollback and cache behavior. State whether evidence came from code, a plan or measured execution.
