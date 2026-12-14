# Cart, checkout and customer account

Inspect the assigned pages and actual markup. A shortcode cart and a block checkout can coexist.

| Flow | Extension boundary | Evidence |
| --- | --- | --- |
| Classic cart and checkout | PHP hooks, supported field filters and template hooks | AJAX recalculation, validation and errors survive refresh |
| Cart and Checkout blocks | Supported filters, additional fields, inner blocks or Slot/Fills and Store API extension data | The block client receives and persists the expected data |
| My Account | Registered endpoint and matching menu/content hook | Logged-out redirect, current owner, forbidden access to another customer |

Check the [hook alternatives](https://developer.woocommerce.com/docs/block-development/reference/hooks/hook-alternatives/) for each classic customization before adapting it. A hook firing server-side does not prove the block renders its output.

- Make total calculations idempotent. Quantities, line items, coupons, fees, shipping packages and taxes can recalculate more than once. Avoid duplicate fees and client-supplied totals.
- Test fixed and percentage coupons, eligibility, exclusions and expiry. Preserve store rounding, tax-inclusive display and configured tax location. Use synthetic destinations in different shipping zones including no available rate.
- Use an isolated gateway and disabled external side effects for any authorized checkout test. Otherwise stop before submission. Never create a live order as a fixture.
- For account changes verify the current customer's capability and ownership, preserve nonce checks, and exclude session pages from shared caching.
