> Adapted by VG WordPress Toolkit on 2026-12-14. Replaced upstream targets with package-local routes and conditional checks. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wordpress-router/references/decision-tree.md) · GPL-2.0-or-later

# Choose the smallest applicable workflow

Use task intent and the owning files together. Never load all the skills just because WordPress is installed.

| Evidence | Scope |
| --- | --- |
| PHP templates and style.css, possibly theme.json | [Classic themes](../../wp-classic-themes/SKILL.md). Check child inheritance first. |
| A resolved templates/index.html or block-templates/index.html | [Block themes](../../wp-block-themes/SKILL.md). Follow saved template overrides. |
| A block.json registration, edit/save code or dynamic render | [Gutenberg](../../wp-block-development/SKILL.md). Add [interactivity](../../wp-interactivity-api/SKILL.md) for directives or store work only. |
| Plugin header, mu-plugin loader, CPT or admin settings | [Plugin development](../../wp-plugin-development/SKILL.md) and [PHP conventions](../../php-code-style/SKILL.md) for PHP work. |
| ACF field groups, registered fields or requested ACF architecture | [ACF](../../wp-acf-development/SKILL.md). If unavailable, retain native WP data sources. |
| WooCommerce products, orders, hooks or checkout | [WooCommerce](../../wp-woocommerce-development/SKILL.md). For wc/store routes use [Store API](../../woocommerce-store-api/SKILL.md). |
| Core REST or custom namespaces and headless consumers | [REST](../../wp-rest-api/SKILL.md). Keep client-specific work in the client package. |
| Figma frame or export for a WP site | [Design to theme](../../wp-figma-to-theme/SKILL.md). Select the theme branch after inspecting project requirements. |
| Site or domain move | [Migration](../../wp-migration/SKILL.md). Use [WP-CLI](../../wp-wpcli-and-ops/SKILL.md) only for command work. |
| Slow site or storage changes | [Performance](../../wp-performance/SKILL.md) for measurement, [MySQL/MariaDB](../../wp-mysql-best-practices/SKILL.md) for queries and schema. |
| WP-specific verification, hardening or indexing | [Testing](../../wp-testing/SKILL.md), [security](../../wp-security/SKILL.md) or [SEO](../../wp-seo/SKILL.md) as requested. |

For a greenfield project respect the requested architecture. If the choice changes the deliverable and no evidence resolves it, ask once. On mixed sites, a registered plugin can be inactive. Confirm add-on and edition availability separately.
