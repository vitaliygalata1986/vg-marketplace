---
name: wp-rest-api
description: "Use for WordPress REST routes, WP_REST_Controller, REST fields, permissions and headless WordPress contracts. Skip standalone Next.js endpoints and WooCommerce Store API routes."
license: GPL-2.0-or-later
---

# WordPress REST API

1. Identify the producer, consumers, supported WP versions, current namespace and authentication. Inspect the relevant registered routes or an authorized local REST index. Use [existing content types](references/custom-content-types.md) when their behavior already matches.
2. Register [routes and endpoints](references/routes-and-endpoints.md) on `rest_api_init`. Use `register_post_meta` with an explicit type, single/multiple semantics and `show_in_rest` only for intended fields. Check custom-fields support for the post type. Use `register_rest_field` for computed values with bounded work and a schema.
3. Define a [request schema](references/schema.md). Set a `permission_callback` for every endpoint. Authorize the requested object, including ownership and status. Public reads must exclude private data. For cookie auth use the `wp_rest` nonce and the current user. Keep external application credentials on an authorized server over HTTPS.
4. Return stable objects and status codes, including `WP_Error` for controlled failures. Respect context, pagination, [discovery and filters](references/discovery-and-params.md). Bound embedded resources. Keep private previews out of shared caches.
5. For a headless consumer trace the actual response into its fetch, rendering and invalidation code. Apply Next.js guidance only to that client. Verify empty and paginated responses, missing and private content, invalid arguments and successful and denied access with local fixtures. Use OpenAPI guidance only for a requested contract.

> Adapted by VG WordPress Toolkit on 2026-12-14. Revised scope, instructions and checks. [WordPress Contributors](../../licenses/wordpress.txt) · [Source revisions](../../sources.json)
