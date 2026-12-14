---
name: wp-interactivity-api
description: "Use for WordPress data-wp-* directives, @wordpress/interactivity stores, hydration and viewScriptModule behavior. Skip ordinary JavaScript and unrelated React state."
license: GPL-2.0-or-later
---

# WordPress Interactivity API

1. Check target support (core 6.5+ or a compatible active Gutenberg version) and the actual module build. Preserve working classic JavaScript when the API is unavailable.
2. Match the `data-wp-interactive` namespace to `store()` and register the view module with its real dependencies. Enable interactivity support in block metadata for server processing. For applicable non-block rendering, verify support for `wp_interactivity_process_directives()`.
3. Use `wp_interactivity_state()` for shared data and `wp_interactivity_data_wp_context()` for per-instance values. Send only public, serializable data. Render useful initial markup and ensure initial attributes agree with the client. Check [directive syntax](references/directives-quickref.md) against the target version.
4. Keep scoped state in the right context. Use generator actions for asynchronous work when required by the installed runtime, handle cancellation and stale responses, and preserve keyboard behavior. Authorize server mutations independently.
5. [Diagnose hydration](references/debugging.md) with two instances, initial rendering, slow responses, navigation and back/forward transitions. Check that one instance does not mutate its neighbor.

> Adapted by VG WordPress Toolkit on 2026-12-14. Revised scope, instructions and checks. [WordPress Contributors](../../licenses/wordpress.txt) · [Source revisions](../../sources.json)
