---
name: wp-testing
description: "Use for WordPress theme and plugin checks, WP PHPUnit integration, Playground, wp-env, wp-admin, PHP logs, REST and WooCommerce verification. Skip general browser-only testing or unrelated applications."
license: GPL-2.0-or-later
---

# Verify WordPress changes

1. Identify the changed behavior, supported WP/PHP matrix, available tooling and safe fixtures. Match the theme type, ACF edition and store configuration. Inspect bootstrap files and test database settings without printing secrets. A PHPUnit installation can rebuild tables. Stop if isolation is unclear.
2. Run available syntax, PHPCS/WPCS and PHPStan checks on owned code. Choose focused PHPUnit tests for pure logic and WordPress integration tests for hook registration, queries, permissions, migrations and rendering. Use the existing runner. Match the [local environment](references/environments.md) to the claim being tested.
3. Exercise the affected paths from this matrix on a disposable site only.

| Change | Verify |
| --- | --- |
| Theme or block | Correct template, long and empty content, editor save/reopen, mobile and desktop |
| Plugin or ACF | Activation or upgrade with existing data, editor vs administrator, missing dependency, safe deactivation |
| Form or API | Success, invalid input, denied actor, unchanged data on failure, response shape |
| Store | Product and variation, cart totals, classic or block checkout, HPOS mode, isolated account |

4. Use `playwright-verification` when available for rendered flows. Otherwise use an authorized browser or existing project tests and report what was observed. Never create real orders, send customer mail, charge a payment method or contact production as a test.
5. Check new PHP warnings and fatal errors in the relevant time window of local PHP logs or `debug.log`. Redact sensitive values. Distinguish lint, unit, integration and browser evidence and list untested versions.

> Adapted by VG WordPress Toolkit on 2026-12-14. Revised scope, instructions and checks. [WordPress Contributors](../../licenses/wordpress.txt) · [Source revisions](../../sources.json)
