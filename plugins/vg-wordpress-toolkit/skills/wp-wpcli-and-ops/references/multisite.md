> Adapted by VG WordPress Toolkit on 2026-12-14. Selected guidance for the installed WordPress version. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-wpcli-and-ops/references/multisite.md) · GPL-2.0-or-later

# Multisite targeting

Use this file any time you might be operating on multisite.

## Key flags

- `--url=<site-url>` targets a specific site/blog context.
- `--network` applies to the network where supported.

## Common commands

- List sites:
  - `wp site list`
- Get site options for a specific site:
  - `wp option get siteurl --url=<site-url>`

## Guardrails

- Always include `--url` when you mean “one site” in a multisite install.
- If you need to run something across sites, prefer scripting:
  - list sites → iterate → run a safe per-site command.
