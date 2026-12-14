> Adapted by VG WordPress Toolkit on 2026-12-14. Selected guidance for the installed WordPress version. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-block-development/references/supports-and-wrappers.md) · GPL-2.0-or-later

# Supports and wrapper attributes

Use this file when changing `supports` or when your block wrapper styling behaves unexpectedly.

## Required patterns

- In `edit()`, use `useBlockProps()`.
- In `save()`, use `useBlockProps.save()`.

If the block is dynamic (PHP render), use:

- `get_block_wrapper_attributes()`

Upstream reference:

- https://developer.wordpress.org/block-editor/reference-guides/block-api/block-supports/
- https://developer.wordpress.org/reference/functions/get_block_wrapper_attributes/
