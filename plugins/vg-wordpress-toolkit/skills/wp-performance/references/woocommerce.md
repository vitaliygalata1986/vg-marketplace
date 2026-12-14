> Adapted by VG WordPress Toolkit on 2026-12-14. Extracted guidance for extension developers. [Source](https://github.com/woocommerce/woocommerce/blob/aada54f1a9169e352e1bb32be99a5949dbafe6d7/.ai/skills/woocommerce-performance/sql-query-patterns.md) · GPL-2.0-or-later

# WooCommerce product queries

Examples describe WooCommerce 11.3.2. Confirm public extension API support in the installed release. Keep core unchanged and use disposable fixtures only.

## Avoid repeated product metadata reads

Start with the public product query API. Capture the generated query and the number of loads per product. Reuse a batch of products or attachment IDs when possible. Check existing priming before adding another cache layer.

WooCommerce maintains two specialized lookup tables. For a measured bottleneck inspect how the installed data store uses them.

- `wc_product_meta_lookup` holds product and variation values such as price ranges, stock status and downloadability.
- `wc_product_attributes_lookup` relates attributes and terms to products and variations. Check feature availability, regeneration state and synchronization before relying on it.

A lookup by one flag alone can return a draft, a hidden product or a variation. Preserve post status, visibility, permissions, stock and parent relationships. Verify the same IDs, counts, sorting, pagination and prices on representative fixtures. Use the actual site prefix and prepared values if a custom read is justified. Let the WooCommerce data store maintain lookup rows.

For orders, use the active order data store through WooCommerce CRUD. Product lookup tables do not model HPOS order storage. Compare timings with equivalent cache and customer states.
