# Versioned schema changes

1. Confirm scope, data size, engine and supported versions. Capture schema and a restorable database backup outside the web root. Test restore in an isolated database. Budget locking, free space and downtime.
2. Construct the plugin-owned table name from the appropriate prefix. Include the WordPress upgrade library when required. For `dbDelta()` use a canonical CREATE TABLE definition with one column per line, explicit types, named KEY entries, the expected PRIMARY KEY spacing and `$wpdb->get_charset_collate()`.
3. Test generated changes on a fresh schema and an older snapshot. Inspect resulting indexes and columns. Run again and verify idempotence. Do not rely on dbDelta for renames or removals.
4. Separate additive DDL, resumable batched backfill and read-path switch. Coordinate concurrent workers, check errors, record progress and advance the schema version only after successful verification. DDL may implicitly commit.
5. Preserve backward-compatible reads and previous data until reconciliation. Plan a rollback for writes after cutover. Any removal or production operation requires separate explicit approval.

[Creating tables with plugins](https://developer.wordpress.org/plugins/creating-tables-with-plugins/)
