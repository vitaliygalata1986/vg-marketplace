# Product catalog and templates

1. Inspect the assigned Shop page, taxonomy archive, product template and active theme overrides. For classic themes verify WooCommerce support on `after_setup_theme` and check the actual hooks and priorities in the installed templates. For block themes inspect the template and its saved customizations.
2. Use `wc_get_products()` for collections and `wc_get_product()` for a specific ID. Handle unavailable products and visibility. Preserve the catalog's pagination and ordering. Distinguish product categories (`product_cat`), global attribute taxonomies (`pa_*`) and local attribute definitions.
3. A simple product owns its purchasable state. A variable parent describes choices. Verify the actual variation belongs to the parent and matches selected attributes, including any-value options. Respect stock, backorders and variation-specific images and prices. Avoid loading every variation to render a card.
4. Prefer hooks over copying a template. If markup requires an override, use the active child theme's `woocommerce/` path matching the plugin template path below `templates/`. Preserve hook positions, escaping and accessibility. A top-level `woocommerce.php` can affect catalog template resolution.
5. For an outdated override compare the original upstream version, current plugin template and local file. Port only intentional differences onto the current contract. Update the header after reconciling changed variables and hooks. Test archives, search, single products and unavailable variants.

[WooCommerce template structure](https://developer.woocommerce.com/docs/theming/theme-development/template-structure/)
