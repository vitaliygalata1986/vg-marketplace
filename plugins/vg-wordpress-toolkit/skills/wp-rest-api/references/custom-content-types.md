> Adapted by VG WordPress Toolkit on 2026-12-14. Selected guidance for the installed WordPress version. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-rest-api/references/custom-content-types.md) · GPL-2.0-or-later

# Custom Content Types (summary)

## Custom post types

- Set `show_in_rest => true` in `register_post_type()` to expose in `wp/v2`.
- Use `rest_base` to change the route slug.
- Optionally set `rest_controller_class` (must extend `WP_REST_Controller`).

## Custom taxonomies

- Set `show_in_rest => true` in `register_taxonomy()`.
- Use `rest_base` and optional `rest_controller_class` (default `WP_REST_Terms_Controller`).

## Adding REST support to existing types

- Use `register_post_type_args` or `register_taxonomy_args` filters to enable `show_in_rest` for types you do not control.

## Discovery links for custom controllers

- If you use a custom controller class, use `rest_route_for_post` or `rest_route_for_term` filters to map objects to routes.
