---
name: wp-woocommerce-development
description: "Use for WooCommerce products, catalogs, template overrides, cart, classic or block checkout, My Account, orders, HPOS, wc/v3 and custom extensions. Skip non-store sites and route-specific Store API work."
---

# Build WooCommerce stores and extensions

1. Establish WooCommerce availability and versions, theme type, actual cart and checkout page content, order store and plugins that already own behavior. A classic theme can run Checkout Block. Never edit core, install paid extensions automatically or assume a gateway is in test mode.
2. Use [catalog and template guidance](references/catalog.md) for product data, variations, category archives, single product cards and overrides. Prefer public hooks, supported filters and block extension points. Use the correct context for account endpoints.
3. Trace [cart and checkout](references/checkout.md) through the active rendering path. Keep prices, coupons, shipping and taxes authoritative on the server. Use [Store API guidance](../woocommerce-store-api/SKILL.md) for storefront contracts.
4. Follow [extension and order rules](references/extensions.md) for CRUD, order items, HPOS, status changes, REST and compatibility declarations. Keep custom business behavior in an extension independent of the theme.
5. Verify guest and customer behavior, stock transitions, totals and authorization with isolated fixtures. Suppress mail, fulfillment and webhooks in tests. No real orders or payments without explicit permission. Stop at a safe preview when the environment is uncertain.
