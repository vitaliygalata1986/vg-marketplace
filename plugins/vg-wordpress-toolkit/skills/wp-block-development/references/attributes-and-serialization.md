> Adapted by VG WordPress Toolkit on 2026-12-14. Selected guidance for the installed WordPress version. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-block-development/references/attributes-and-serialization.md) · GPL-2.0-or-later

# Attributes and serialization

Use this file when attributes aren’t saving, content becomes “Invalid block”, or you’re changing markup.

## How attributes persist

Check the serialized value separately from the runtime context. Values can come from:

- the comment delimiter JSON (common and stable)
- the block’s saved HTML (from tags/attributes)
- context

Read the canonical guide for supported `source`/`selector`/`attribute` patterns:

- https://developer.wordpress.org/block-editor/reference-guides/block-api/block-attributes/

## Common pitfalls

- Changing saved HTML without a `deprecated` version breaks existing posts.
- Using the `meta` attribute source (deprecated) causes long-term pain; avoid it.
- Choosing brittle selectors leads to attributes “not found” when markup changes slightly.
