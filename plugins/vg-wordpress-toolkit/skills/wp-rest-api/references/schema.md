> Adapted by VG WordPress Toolkit on 2026-12-14. Selected guidance for the installed WordPress version. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-rest-api/references/schema.md) · GPL-2.0-or-later

# Schema and Argument Validation (summary)

## JSON Schema in WordPress

- REST API uses JSON Schema (draft 4 subset) for resource and argument definitions.
- Provide schema via `get_item_schema()` on controllers or `schema` callbacks on routes.
- Schema enables discovery (`OPTIONS`) and validation.

## Validation + sanitization

- Use `rest_validate_value_from_schema( $value, $schema )` then `rest_sanitize_value_from_schema( $value, $schema )`.
- Preserve schema checks when customizing callbacks. Use `rest_validate_request_arg` where appropriate.
- `WP_REST_Controller::get_endpoint_args_for_item_schema()` wires validation automatically.

## Schema caching

- Cache the generated schema on the controller instance (`$this->schema`) to avoid recomputation.

## Formats and types

- Common formats: `date-time`, `uri`, `email`, `ip`, `uuid`, `hex-color`.
- For `array` and `object` types, you must define `items` or `properties` schemas.
