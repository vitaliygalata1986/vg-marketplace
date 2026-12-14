---
name: wp-block-themes
description: "Use for WordPress block themes, Site Editor templates and parts, Global Styles, patterns or style variations. Skip classic PHP templates even when theme.json is present."
license: GPL-2.0-or-later
---

# Build a WordPress block theme

1. Confirm the active theme, parent and WordPress version. Look for `templates/index.html` or legacy `block-templates/index.html` in the child or parent. When available use `WP_Theme::is_block_theme()`. Resolve uncertain inheritance before changing the theme type.
2. For a new theme provide a valid `style.css` header and `templates/index.html`. Follow the block template hierarchy. Assemble [templates and parts](references/templates-and-parts.md) from valid serialized blocks, including Post Content where appropriate. Keep custom block implementation separate.
3. Match [theme.json](references/theme-json.md) to the supported schema. Reuse presets and compare emitted variables. Choose [patterns](references/patterns.md) for reusable starting layouts and [style variations](references/style-variations.md) for selectable appearance. Localize pattern strings and escape URLs.
4. Check whether saved `wp_template`, `wp_template_part` or Global Styles changes override files. Compare an uncustomized local fixture before recommending any reset. Preserve user customizations.
5. Reopen the affected templates in Site Editor. Verify markup validity, template resolution and editor/frontend parity for long content, empty queries and narrow screens.

> Adapted by VG WordPress Toolkit on 2026-12-14. Revised scope, instructions and checks. [WordPress Contributors](../../licenses/wordpress.txt) · [Source revisions](../../sources.json)
