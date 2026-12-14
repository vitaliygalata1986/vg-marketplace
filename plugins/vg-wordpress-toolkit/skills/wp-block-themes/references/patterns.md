> Adapted by VG WordPress Toolkit on 2026-12-14. Selected guidance for the installed WordPress version. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-block-themes/references/patterns.md) · GPL-2.0-or-later

# Patterns (filesystem patterns)

Use this file when adding patterns that should be available in the inserter.

## Filesystem patterns

- Put patterns in `patterns/*.php`.
- Patterns are registered automatically by WordPress core based on file headers.

Upstream reference:

- https://developer.wordpress.org/themes/patterns/

## Practical guardrails

- Keep pattern markup stable; changing block names inside patterns can break older content in subtle ways.
- If a pattern should not be inserted directly by users, mark it as non-inserter / internal-only (per upstream header conventions).
