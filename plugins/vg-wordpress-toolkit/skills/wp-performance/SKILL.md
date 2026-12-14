---
name: wp-performance
description: "Use for WordPress backend latency, WP_Query, autoloaded options, object/page caches, cron, conditional assets or WooCommerce performance. Skip generic browser-only profiling."
license: GPL-2.0-or-later
---

# Measure WordPress performance

1. Identify the affected page, data volume, user state and versions. Compare the same route, cache state and fixture before and after. Separate page cache hits, PHP generation time, query count, external calls and browser metrics. Use existing authorized Query Monitor, Server-Timing, WP-CLI profile/doctor or sanitized traces. Avoid installing tools, enabling production debug or collecting private headers.
2. For repeated database work inspect query shape, metadata priming, option size and autoload status using the target version. Follow [WordPress database guidance](../wp-mysql-best-practices/SKILL.md) for plans. For WooCommerce verify [product lookup tables](references/woocommerce.md) and prefer CRUD with bounded collections. Check built-in batching before adding priming. Never assume HPOS orders are posts.
3. Identify page-cache exclusions for authenticated pages, cart, account and checkout. Inspect [object caching](references/object-cache.md), Redis only if present, transients, invalidation on writes and cache keys including site, locale and visibility. Prevent stampedes and cross-user reuse. Never flush production caches without authorization.
4. Trace [WP-Cron](references/cron.md), WooCommerce scheduled actions and [external requests](references/http-api.md) for backlog or repeated work. Avoid triggering live events as diagnostics.
5. Load scripts and styles only on relevant screens. Prefer responsive WordPress image APIs with accurate dimensions and sizes. Keep the LCP image eager and defer offscreen media where appropriate. Use optional browser performance guidance for Core Web Vitals. Report measured deltas separately from unverified hypotheses.

> Adapted by VG WordPress Toolkit on 2026-12-14. Revised scope, instructions and checks. [WordPress Contributors](../../licenses/wordpress.txt) · [WooCommerce Contributors](../../licenses/woocommerce.txt) · [Source revisions](../../sources.json)
