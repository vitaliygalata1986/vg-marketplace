> Adapted by VG WordPress Toolkit on 2026-12-14. Selected guidance for the installed WordPress version. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-plugin-development/references/lifecycle.md) · GPL-2.0-or-later

# Activation, deactivation, uninstall

Use this file for lifecycle changes and data cleanup.

## Activation / deactivation hooks

- `register_activation_hook( __FILE__, 'callback' )`
- `register_deactivation_hook( __FILE__, 'callback' )`

Guardrails:

- These hooks must be registered at top-level (not inside other hooks).
- If you flush rewrite rules, ensure rules are registered first (often via a shared function called both on `init` and activation).

Upstream reference:

- https://developer.wordpress.org/plugins/plugin-basics/activation-deactivation-hooks/

## Uninstall

Preferred approaches:

- `uninstall.php` (runs only on uninstall)
- `register_uninstall_hook()`

Guardrails:

- In `uninstall.php`, check `WP_UNINSTALL_PLUGIN`. Keep stored content unless deletion is explicitly authorized.

Upstream reference:

- https://developer.wordpress.org/plugins/plugin-basics/uninstall-methods/
