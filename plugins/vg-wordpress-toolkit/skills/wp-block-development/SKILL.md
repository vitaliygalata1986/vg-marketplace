---
name: wp-block-development
description: "Use for a custom Gutenberg block, block.json registration, editor UI, saved markup, dynamic rendering or deprecations. Skip template-only edits and ACF field-only work."
license: GPL-2.0-or-later
---

# Develop Gutenberg blocks

1. Identify the registration hook, source and built metadata, PHP and JavaScript entries and supported editor versions. If useful, resolve the [block inventory](scripts/list_blocks.mjs) beside this loaded SKILL.md and run `node "<skill-directory>/scripts/list_blocks.mjs" --root "<project-directory>"` with absolute paths. Without Node inspect the block files directly.
2. Register metadata with `register_block_type()` on `init`. Keep names stable and use the API version supported by the target. Map `editorScript`, `viewScript` or `viewScriptModule`, styles and dependency manifests to real build outputs. Preserve the existing build pipeline.
3. Decide where attributes persist using [serialization](references/attributes-and-serialization.md). Apply [wrapper props](references/supports-and-wrappers.md). For [nested blocks](references/inner-blocks.md) keep a single editable inner area and persist child content.
4. For [dynamic output](references/dynamic-rendering.md) validate attributes and escape rendered data. Preserve saved markup compatibility with [deprecations](references/deprecations.md) and old fixtures. Use Interactivity API guidance only when the implementation requires it.
5. Run the existing block build and checks. Insert, edit, save and reopen a disposable post. Check old content, duplicate instances, editor console, front-end output and asset loading.

> Adapted by VG WordPress Toolkit on 2026-12-14. Revised scope, instructions and checks. [WordPress Contributors](../../licenses/wordpress.txt) · [Source revisions](../../sources.json)
