---
name: wp-classic-themes
description: "Use for creating a classic WordPress theme from scratch, PHP template hierarchy, The Loop, template parts, child themes and responsive theme assets. Skip block templates and headless-only clients."
---

# Build and maintain classic PHP themes

1. Confirm PHP templates, parent and child, supported WordPress/PHP versions and Reading settings. A hybrid theme may use `theme.json`. Resolve an inherited block index before assuming classic rendering. Never edit WordPress core or a third-party parent when a child override is appropriate.
2. For a new standalone theme create `style.css` with a valid Theme Name, version and text domain, and a working `index.php` fallback. For a child, set `Template` to the exact parent directory. Follow [structure, setup and enqueue examples](references/structure.md). Keep `functions.php` small. Use actions for setup and filters that return the expected value. Retain project conventions and WordPress Coding Standards.
3. Trace the [template hierarchy](references/hierarchy.md). Separate `front-page.php` from `home.php`. Add `page.php`, `single.php`, `archive.php`, `search.php` and `404.php` as needed. Use `get_header()` and `get_footer()`. Preserve `wp_head()`, `wp_body_open()` and `wp_footer()` in `header.php` and `footer.php`.
4. Use the main query for primary content. Pass explicit inputs to `get_template_part()` under `template-parts/`. Follow [The Loop](references/loop.md) for secondary `WP_Query` calls, restoring post data, empty states and pagination. Keep portable custom post types and taxonomies in a site plugin. Use specific archive and single templates for their presentation.
5. Implement [responsive navigation, media and localization](references/presentation.md) in the current HTML5, CSS and JavaScript stack. Only add ACF when the project and task call for it.
6. Verify the selected templates with the actual front-page configuration, missing menu and media, no search results, child overrides, singular content, paginated archives and a real 404 response. Check phone and desktop layouts.

> Adapted by VG WordPress Toolkit on 2026-12-14. Selected references adapted. [Soczó Kristóf, Lonsdale201 and wp-agent-skills contributors](../../licenses/lonsdale.txt) · [Source revisions](../../sources.json)
