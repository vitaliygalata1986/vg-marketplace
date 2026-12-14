# Query review

Start with the public query API, realistic cardinality and the expected result set. Include status, ownership, language, taxonomy and pagination. Use `no_found_rows` only when total pages are unnecessary. Fetch IDs only when later processing does not refetch each object. Check metadata and term cache priming before disabling it.

For custom reads, keep identifiers under application control, bind values with typed placeholders and whitelist sorting. Escape LIKE wildcards with `$wpdb->esc_like()` before binding the value. Use %i only with confirmed identifier placeholder support. Limit selected columns and rows.

```php
global $wpdb;
$pattern = '%' . $wpdb->esc_like( $term ) . '%';
$sql = $wpdb->prepare(
    "SELECT ID FROM {$wpdb->posts} WHERE post_type = %s AND post_status = %s AND post_title LIKE %s ORDER BY ID DESC LIMIT %d",
    'post', 'publish', $pattern, 20
);
```

This illustrates binding. It does not reproduce WordPress filters or object permissions. Leading wildcards often prevent efficient index lookup.

- Identify repeated calls inside loops. Batch IDs and avoid repeated metadata joins. A taxonomy can model a shared filter better than serialized postmeta. A measured range or sort workload may justify typed columns.
- Start with an existing sanitized plan or plain EXPLAIN on an authorized read query. Compare estimated rows, join order, selected keys, sorting and temporary tables. MySQL EXPLAIN ANALYZE and MariaDB ANALYZE can execute the query. Check engine, release and syntax before using execution statistics on an isolated copy.
- Evaluate a composite index against equality, range and ordering columns, cardinality, write cost and existing prefixes. Verify equivalent results and measured improvement before proposing DDL.

[MySQL EXPLAIN](https://dev.mysql.com/doc/refman/8.4/en/explain.html) · [MariaDB EXPLAIN](https://mariadb.com/docs/server/reference/sql-statements/administrative-sql-statements/analyze-and-explain-statements/explain)
