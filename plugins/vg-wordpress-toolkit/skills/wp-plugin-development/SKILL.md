---
name: wp-plugin-development
description: "Use for a custom WordPress plugin or mu-plugin, hooks, CPTs, settings, scheduled work or lifecycle changes. Skip theme-only presentation and WooCommerce core internals."
license: GPL-2.0-or-later
---

# Develop WordPress plugins

1. Read the plugin header, loader and nearby hooks. Confirm supported PHP and WP versions, dependencies, site vs network scope and whether this is an mu-plugin. For multiple entry points, locate [the detector](scripts/detect_plugins.mjs) relative to this loaded SKILL.md. With Node, run `node "<skill-directory>/scripts/detect_plugins.mjs" --root "<project-directory>"` using absolute paths. Otherwise inspect headers manually. Discovery does not prove activation.
2. Keep a small bootstrap and follow the existing namespace or unique prefix. Reuse project autoloading. Guard optional integrations after their dependencies load. Pair actions with their side effects and filters with returned values. Check priority, argument count and recursion when callbacks update objects.
3. Register portable content on `init` via `register_post_type()` and `register_taxonomy()`. Define capabilities, public visibility, rewrite slugs and REST exposure deliberately. Use metadata or options for ordinary storage. Version schema upgrades so updates work without reactivation.
4. Follow [lifecycle rules](references/lifecycle.md) for activation, deactivation and opt-in removal. Must-use plugins need a loader and an idempotent setup path independent of normal activation. Schedule recurring tasks once with matching arguments, guard concurrent work and unschedule on deactivation.
5. For admin pages use the [Settings API](references/settings-api.md), restrict screen and save handlers by capability, verify request intent, validate input and escape late. Load assets on the owning screen only.
6. Check first activation, repeat initialization, an upgrade with existing content, a denied action, missing integrations and deactivation on a disposable site. Never modify core or run destructive cleanup as a check.

> Adapted by VG WordPress Toolkit on 2026-12-14. Revised scope, instructions and checks. [WordPress Contributors](../../licenses/wordpress.txt) · [Source revisions](../../sources.json)
