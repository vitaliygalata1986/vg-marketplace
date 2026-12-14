---
name: wp-wpcli-and-ops
description: "Use for WordPress WP-CLI commands, wp-cli.yml, multisite targeting, cron, caches, updates and database operations. Skip pure code changes. Site transfers belong to wp-migration."
license: GPL-2.0-or-later
---

# Operate WordPress with WP-CLI

1. Determine whether the task needs a command, a plan or execution. Inspect project WP-CLI configuration, aliases, bootstrap files, container wrappers and environment ownership. Resolve the exact host, WordPress root, database and [multisite target](references/multisite.md) without displaying credentials. Never assume localhost means disposable.
2. Use the existing trusted `wp` binary. If absent, provide the scoped plan and missing prerequisite. Even inspection can load PHP and contact a database. Confirm target access before invoking it. Avoid root, remote aliases and automatic installation.
3. Start with the smallest necessary read in the authorized environment. Use `wp --path="<root>" --url="<site>" core version` or a scoped list command. Confirm flags with the installed help. For [automation](references/automation.md) sanitize output and fail on errors.
4. Separate inspection from mutation. For an update check compatibility, rollback artifact, staging and affected sites first. For cron list hooks and arguments before scheduling or running a task. A cache flush can affect the whole network. For a transfer follow [migration safeguards](../wp-migration/SKILL.md).
5. Require explicit authorization for production mutations, destructive operations, data removal or imports. Take a restorable backup before risky writes. Never run a reset, broad replacement or a real job as a diagnostic. Check the scoped postcondition and report omitted checks.

> Adapted by VG WordPress Toolkit on 2026-12-14. Revised scope, instructions and checks. [WordPress Contributors](../../licenses/wordpress.txt) · [Source revisions](../../sources.json)
