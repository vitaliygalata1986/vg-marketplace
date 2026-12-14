# URL mapping and serialized data

Map `home` (public site) and `siteurl` (WordPress installation) separately, including subdirectories. Check `WP_HOME` and `WP_SITEURL` overrides. For multisite inventory each site and network mapping. Choose tables explicitly and check shared prefixes. Exclude unrelated applications, logs and GUIDs unless there is a separately justified GUID migration.

On a confirmed disposable copy, substitute the actual destination path and site context. Begin with:

```sh
wp --path="<copy-root>" --url="<site-context>" search-replace 'http://old.example.test' 'https://new.example.test' --skip-columns=guid --dry-run --report-changed-only
```

Use the installed command help to confirm support. Review counts per table and risks such as partial hostname matches, protocol variants, URL-encoded JSON and overlapping replacements. Keep the same scope for an approved write. A dry run still loads WordPress. Do not add network-wide or all-table flags by default.

WP-CLI handles serialized PHP values. Validate representative widgets, ACF values, options and attachment URLs afterwards. Repeat the dry run and investigate leftovers. Never put passwords or raw dumps in shell history or reports.

[WP-CLI search-replace](https://developer.wordpress.org/cli/commands/search-replace/)
