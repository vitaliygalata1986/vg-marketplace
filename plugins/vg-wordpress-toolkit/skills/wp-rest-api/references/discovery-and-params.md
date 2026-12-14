> Adapted by VG WordPress Toolkit on 2026-12-14. Selected guidance for the installed WordPress version. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-rest-api/references/discovery-and-params.md) · GPL-2.0-or-later

# Discovery and Global Parameters (summary)

## API discovery

- REST API root is discovered via the `Link` header: `rel="https://api.w.org/"`.
- HTML pages also include a `<link rel="https://api.w.org/" href="...">` element.
- For non-pretty permalinks, use `?rest_route=/`.

## Global parameters

- `_fields` limits response fields (supports nested meta keys).
- `_embed` includes linked resources in `_embedded`.
- `_method` or `X-HTTP-Method-Override` allows POST to simulate PUT/DELETE.
- `_envelope` puts headers/status in the response body.
- `_jsonp` enables JSONP for legacy clients.

## Pagination

- Collections accept `page`, `per_page` (1-100), and `offset`.
- Pagination headers: `X-WP-Total` and `X-WP-TotalPages`.
