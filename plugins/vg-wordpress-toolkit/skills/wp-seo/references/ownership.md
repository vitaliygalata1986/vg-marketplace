# Identify a single metadata owner

| Surface | Evidence and decision |
| --- | --- |
| XML sitemap | Inspect the effective sitemap advertised by robots.txt, its status, child indexes and canonical URLs. Check core wp-sitemap.xml and the active SEO provider. Avoid competing indexes. |
| Title, description and canonical | Inspect view source, theme title-tag support, wp_head callbacks, core canonical behavior and plugin filters. Change the owner and check counts, absolute URLs and pagination. |
| Social cards | Choose one Open Graph producer and check fallback image, dimensions, locale and empty values. |
| Archives | Evaluate category, tag, author, date, search, pagination and faceted pages independently. Keep intentional noindex pages out of indexable sitemaps. Do not block crawling of a page that must expose a noindex directive. |
| Products | Compare rendered schema entities by @id and URL. Preserve WooCommerce offer data when integrating with a plugin graph. Eliminate conflicting duplicates without stripping unrelated entities. |

For Yoast SEO, Rank Math or another provider inspect its installed version and supported filters before emitting markup. In a headless setup verify the public client's final response, including canonical host, rather than relying on WordPress admin previews.

[Core sitemaps](https://developer.wordpress.org/reference/classes/wp_sitemaps/) · [Yoast Open Graph](https://developer.yoast.com/features/opengraph/) · [Rank Math filters](https://rankmath.com/kb/filters-hooks-api-developer/)
