> Adapted by VG WordPress Toolkit on 2026-12-14. Extracted guidance for extension developers. [Source](https://github.com/woocommerce/woocommerce/blob/aada54f1a9169e352e1bb32be99a5949dbafe6d7/.ai/skills/woocommerce-store-api/rest-conventions.md) · GPL-2.0-or-later

# REST URL and response conventions

Examples describe WooCommerce 11.3.2. Confirm public extension API support in the installed release. Keep core unchanged and use disposable fixtures only.

## Where data goes

| Where | What it's for |
| --- | --- |
| **Path** (`/items/{key}`) | Identifies *which* resource. Required for any single-resource operation. |
| **Body** (JSON) | Payload for create/update. POST, PUT, PATCH. |
| **Query string** (`?since=...`) | Filters, pagination, sort options on GET. |

Keep GET safe and free of side effects. Use query parameters for filters. For writes follow the endpoint schema and validate request sources deliberately. WordPress can merge parameters from several locations.

## Status and retries

Inspect the installed endpoint's response contract. A cart mutation can return an updated cart even after removal. Distinguish a missing route from a missing product, malformed client input, expired authorization and a cart conflict. Preserve structured errors and reconcile against the latest server cart on a conflict.

Use WooCommerce's native line identity. For extension-owned identifiers define which normalized variation attributes and extension data are significant. Repeated add-to-cart requests can increase quantity. A stable line key does not make a write idempotent. Reconcile the server response before retrying an ambiguous request. Verify duplicate submissions, changed quantities, concurrent tabs and lost responses with disposable carts.
