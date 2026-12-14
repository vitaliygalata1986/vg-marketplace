---
name: php-code-style
description: "Use for PHP implementation, refactoring, WordPress Coding Standards, PHP_CodeSniffer and PHPStan in themes or plugins. Skip non-PHP work and unrelated framework projects."
license: GPL-2.0-or-later
---

# PHP conventions in WordPress

1. Read the minimum PHP and WordPress headers, deployment matrix, Composer platform constraints, CI and local rules. The CLI version alone does not establish compatibility. Avoid syntax or APIs newer than the oldest supported target.
2. Follow the project's WordPress Coding Standards. Use tabs for indentation under WPCS, meaningful prefixed functions or existing namespaces and a consistent text domain. Prefer small reusable functions, classes around cohesive state and explicit dependencies. Honor existing PSR-4 autoloading when present. Keep simple themes usable without Composer or additional frameworks.
3. Respect hook signatures, filter returns, inheritance and public APIs. Narrow mixed inputs before adding native types. Document ambiguous array shapes, units, nullable returns and `WP_Error` in PHPDoc. Handle errors at the boundary, preserve safe context and avoid secrets or raw exception output. Validate requests and escape values for the output context.
4. Run `php -l` on changed PHP files with available compatible binaries. Use the project's PHPCS ruleset, WPCS, existing Composer scripts and [PHPStan checks](references/phpstan.md) where configured. Inspect script definitions first. Avoid unrequested tooling installs, repository-wide auto-fixes, new baselines or unrelated suppressions.
5. Report versions, scope, findings and untested runtimes. Verify lifecycle and hook behavior separately from lint.

> Adapted by VG WordPress Toolkit on 2026-12-14. Revised scope, instructions and checks. [WordPress Contributors](../../licenses/wordpress.txt) · [Source revisions](../../sources.json)
