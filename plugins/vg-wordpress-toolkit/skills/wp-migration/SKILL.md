---
name: wp-migration
description: "Use for a WordPress move from localhost to hosting, environment or domain changes, database and media transfer and recovery. Skip plugin schema-only upgrades and generic deployment checks."
---

# Plan and verify a WordPress site move

1. Inventory source and destination, single site vs multisite, URLs and paths, PHP versions/extensions, database engines, custom tables, filesystem, media offload, cron, email, TLS and cache providers. Identify constants overriding `home` and `siteurl`. Check host compatibility before proposing a cutover.
2. Prepare a [rehearsal and rollback plan](references/runbook.md). Back up files and database together, verify recovery and record the acceptable write freeze and downtime. Include a final order/content delta for busy sites.
3. Rehearse on an isolated copy with outbound integrations disabled. Review file ownership and destination `wp-config.php` mappings without exposing secrets. Use serialization-aware [WP-CLI replacement](references/urls.md) with an explicit scope and dry run. Avoid raw SQL string replacement.
4. Stop before a real transfer, DNS switch, production connection or database write until the user explicitly authorizes the specific target and operation. Authorization for a rehearsal never covers cutover.
5. Verify home and site URLs, HTTPS, redirects, permalinks, rewrite rules, caches, media, navigation, forms, REST, login and scheduled work. Use pre-agreed rollback thresholds. Report remaining actions and evidence without credentials.
