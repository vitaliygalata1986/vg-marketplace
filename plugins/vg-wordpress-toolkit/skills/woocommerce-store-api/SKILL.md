---
name: woocommerce-store-api
description: "Use for WooCommerce /wc/store/v1 cart, checkout and product consumers, Store API extensions, variation handling and response schemas. Skip administrative wc/v3, core WP REST and shortcode-only styling."
license: GPL-2.0-or-later
---

# WooCommerce Store API

1. Confirm the installed WooCommerce version, actual requests and client (Cart/Checkout blocks, custom storefront or integration). Inspect the public extension points available there. Preserve core files. Do not require a WooCommerce monorepo checkout.
2. Prefer supported Store API registration for extension data under a unique namespace with a data callback and matching [schema](references/schema.md). Confirm registration timing (e.g. `woocommerce_blocks_loaded`), endpoint identifiers and whether the extensibility API exists. Keep private data out of public responses. For independent privileged resources use an authorized, versioned API.
3. Follow [route semantics](references/routes.md). Preserve store currency units, totals, error status and response envelopes. Respect the endpoint's nonce or Cart-Token requirements. Keep tokens scoped to the correct client and out of logs. Never ship administrative keys to a browser.
4. Reconcile [variation attributes](references/variations.md) against server-side product identity, availability and selected attributes. Recompute pricing and totals server-side. Handle stale carts and retries without duplicate mutation.
5. Verify isolated guest and signed-in sessions, invalid combinations, schema parity and stale tokens with synthetic data. Stop before real checkout, order creation or payment without explicit authorization. Use a sandbox with external effects disabled.

> Adapted by VG WordPress Toolkit on 2026-12-14. Revised scope, instructions and checks. [WooCommerce Contributors](../../licenses/woocommerce.txt) · [Source revisions](../../sources.json)
