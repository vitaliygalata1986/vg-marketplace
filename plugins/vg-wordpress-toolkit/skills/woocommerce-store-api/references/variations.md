> Adapted by VG WordPress Toolkit on 2026-12-14. Extracted guidance for extension developers. [Source](https://github.com/woocommerce/woocommerce/blob/aada54f1a9169e352e1bb32be99a5949dbafe6d7/.ai/skills/woocommerce-store-api/variation-handling.md) · GPL-2.0-or-later

# Variation attribute handling

Examples describe WooCommerce 11.3.2. Confirm public extension API support in the installed release. Keep core unchanged and use disposable fixtures only.

## Specific values vs "Any" attributes

Each variable attribute on a variation is either a specific value (the variation pins `pa_color = blue`) or "Any" (the variation accepts any of the parent's allowed values for `pa_size`). They need different handling:

- **Specific-value attribute posted by the client** → must equal the expected slug, otherwise 400.
- **Specific-value attribute not posted** → the server fills in the expected value. The variation has a default; trust it.
- **"Any" attribute posted by the client** → must be in the parent's allowed slugs (`WC_Product_Attribute::get_slugs()`), otherwise 400.
- **"Any" attribute not posted** → 400 with "missing variation data". The server can't pick on the user's behalf — for "Color: blue, Size: any", the user has to choose a size.

`wc_get_product_variation_attributes()` returns slugs like `[ 'attribute_pa_color' => 'blue', 'attribute_pa_size' => '' ]`. The empty string is the marker for "Any".

## Slug canonicalisation

For global taxonomy attributes compare canonical term slugs strictly. A product-local attribute can have literal option values. Use the installed WooCommerce resolver for that attribute type and test case, spaces and translated labels.

Match the actual endpoint schema for attribute names, IDs and values. Verify the resulting cart item against the selected product.

## Test coverage

Any route that accepts variation references should have tests for:

1. **Variation ID input** → success, attributes validated against the variation.
2. **Variable parent + matching attributes** → success, server resolves to the correct variation.
3. **Variable parent + unmatchable attributes** → 400 with a meaningful error.
4. **Specific attribute defaulted by the server** — client sends nothing, server fills in correctly.
5. **"Any" attribute with a valid posted slug** → success.
6. **"Any" attribute with a slug not in the parent's allowed list** → 400 with allowed values listed.
7. **Mismatched specific-value posted by the client** → 400 with allowed values listed.
8. **Unposted "Any" attribute** → 400 with the missing attribute name.
9. **Simple product** → variation array clears to empty.

The variation path is where future regressions are most likely to land. Tests are the only durable lock on the reconciliation behaviour.
