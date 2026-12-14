> Adapted by VG WordPress Toolkit on 2026-12-14. Condensed configuration, type narrowing and baseline guidance. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-phpstan/SKILL.md) · GPL-2.0-or-later

# WordPress PHPStan checks

Identify the project's PHPStan configuration, Composer scripts, included extensions and baseline. Inspect the executable and scripts before running anything. Prefer the existing narrow analysis command. If the project uses the local binary, an example is `vendor/bin/phpstan analyse -c phpstan.neon path/to/changed.php`. Match paths to the actual config.

- Confirm WordPress and optional plugin classes are covered by the existing stubs or bootstrap. Identify missing types separately from application defects. Avoid booting a live site to supply symbols.
- Use the supported PHP version in the analysis configuration. Check callback arguments and documented hook return types against the matching source tag. Annotate array shapes only after validating dynamic input.
- Narrow `WP_Post|null` and `WP_Error` using actual control flow. A cast that silences PHPStan can hide a runtime bug. When an optional plugin is missing, guard calls and preserve the expected return contract.
- Compare against the existing baseline. Fix regressions in the changed scope. Only create or change a baseline for an authorized adoption task. Keep any targeted ignore narrow and explained.

For PHPCS, read the project's ruleset and installed standards. Run the existing script or `vendor/bin/phpcs --standard=phpcs.xml.dist path/to/changed.php` if both paths exist. Review automated fixes individually.
