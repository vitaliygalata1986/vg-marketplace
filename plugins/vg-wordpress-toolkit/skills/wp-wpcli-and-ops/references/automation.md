> Adapted by VG WordPress Toolkit on 2026-12-14. Selected guidance for the installed WordPress version. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-wpcli-and-ops/references/automation.md) · GPL-2.0-or-later

# Automation with WP-CLI

Use this file when turning an ops sequence into a repeatable script or CI job.

## `wp-cli.yml`

If the repo uses `wp-cli.yml`, use it to standardize:

- `path:` (WordPress root)
- `url:` (default site)
- PHP settings (memory limits)

## Shell scripting

Guardrails for scripts:

- `set -euo pipefail`
- log only sanitized operation names and status, omitting sensitive arguments
- make destructive operations require an explicit flag (e.g. `--apply`)

## CI jobs

Prefer CI jobs that are read-only by default:

- `wp core version`
- `wp plugin list`
- `wp theme list`

Only enable write operations in dedicated deploy/maintenance workflows.
