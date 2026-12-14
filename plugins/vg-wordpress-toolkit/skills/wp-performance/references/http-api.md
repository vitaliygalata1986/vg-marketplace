> Adapted by VG WordPress Toolkit on 2026-12-14. Selected guidance for the installed WordPress version. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-performance/references/http-api.md) · GPL-2.0-or-later

# HTTP API (remote requests)

Use this file when profiling shows slow external requests (`wp_remote_get`, etc.).

Fix patterns:

- Add timeouts and fail-fast behavior.
- Cache responses where appropriate (transients/object cache).
- Batch requests and avoid calling remote APIs on every page load.
- Move heavy remote work to async (cron/queue) where possible.

Tooling:

- Query Monitor can report HTTP API calls (including timing) via REST envelope info.
