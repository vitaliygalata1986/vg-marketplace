---
name: wp-seo
description: "Use when WordPress core, themes, Yoast SEO, Rank Math, WooCommerce or another plugin owns sitemaps, permalinks, metadata, canonical URLs or schema. Skip generic SEO audits without a WordPress integration."
---

# Manage WordPress search metadata

1. Inspect the request path, Reading settings, permalink structure, public post types, archive settings, active plugins, theme hooks and any headless frontend. Determine which URLs should be indexed. Keep staging protected.
2. Inspect rendered HTML, response headers, robots directives and sitemap index. Identify the generator for title, description, canonical, Open Graph, social images and JSON-LD before making changes. Follow the [ownership checklist](references/ownership.md). Never install an SEO plugin automatically or add a second generator for existing output.
3. Prefer the active provider's configuration and version-appropriate filters. Preserve `wp_head()`. Align canonical URLs with final HTTPS destinations, redirects and pagination. Check whether the indexable resource is a post, product, taxonomy, date or author archive.
4. For WooCommerce verify Product, Offer and BreadcrumbList entities against visible price, availability and currency, including variable products. Resolve duplicate schema at its source.
5. Recheck representative rendered URLs and sitemap entries after authorized changes. Use optional `seo` guidance for broader crawl checks. Report emitted markup separately from actual search-engine indexing.
