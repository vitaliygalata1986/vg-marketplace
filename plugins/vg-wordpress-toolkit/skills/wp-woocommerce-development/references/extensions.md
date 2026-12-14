# Extension lifecycle, order storage and APIs

Load after dependencies are available and provide a safe absent-WooCommerce path. Use a unique plugin namespace, documented hooks and public services. Check callback order and recursion on repeated saves.

## Orders

Read via `wc_get_order()` and `wc_get_orders()`. Check the returned object and access to the requested order before reading customer details. Use getters, setters, order item APIs and `update_meta_data()` followed by an intentional `save()` for authorized writes. Handle refunds separately. Avoid raw posts and postmeta operations on orders.

Check the active storage backend and synchronization status. Compatibility mode can leave a secondary copy. Test the extension with HPOS and legacy data stores when both are supported. Only after verification declare compatibility via the supported `FeaturesUtil::declare_compatibility` API on `before_woocommerce_init`, passing the actual plugin file. Guard availability.

## Service integration

- Use authenticated WooCommerce REST (`wc/v3`) for administrative integration, with scoped credentials kept on the server. Bound pagination, handle failures and avoid blindly retrying order creation.
- Use Store API for public catalog and customer cart interactions. Keep sessions separate. Verify authorization and private response handling.
- Make webhook and scheduled task processing idempotent. Handle out-of-order status events. Log sanitized identifiers and outcomes without billing or payment details.

[HPOS guide](https://developer.woocommerce.com/docs/features/orders/high-performance-order-storage/recipe-book/) · [CRUD objects](https://developer.woocommerce.com/docs/best-practices/data-management/crud-objects/) · [REST API](https://developer.woocommerce.com/docs/apis/rest-api/)
