> Adapted by VG WordPress Toolkit on 2026-12-14. Extracted guidance for extension developers. [Source](https://github.com/woocommerce/woocommerce/blob/aada54f1a9169e352e1bb32be99a5949dbafe6d7/.ai/skills/woocommerce-store-api/schema-design.md) · GPL-2.0-or-later

# Schema design

Examples describe WooCommerce 11.3.2. Confirm public extension API support in the installed release. Keep core unchanged and use disposable fixtures only.

## Public fields

Check the endpoint schema against actual payloads. Emit stable public values and keep cache records, internal fallback fields and private customer data out of the response. A second raw copy of a formatted field can introduce unsafe rendering. Choose a single clear representation and encode it for the client's output context.

Declaring a parameter commits the handler to its documented behavior. Specify units, accepted range, normalization and merge semantics. For example, a quantity field may be sanitized and limited to available stock. The UI should use the applied quantity from the response.

## Extension data

For endpoints that expose the extension mechanism, inspect the installed signature of `woocommerce_store_api_register_endpoint_data()`. Match the endpoint identifier, extension namespace, data and schema callbacks, and schema type. The callback arguments vary by endpoint. Return the documented shape even when optional data is absent. Query collections in batches where possible.

Test the extension with a public catalog response and a session-bound cart response as applicable. Check missing optional values, a second session, and that disabling the extension leaves the base response intact.
