> Adapted by VG WordPress Toolkit on 2026-12-14. Selected guidance for the installed WordPress version. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-performance/references/cron.md) · GPL-2.0-or-later

# WP-Cron performance

Use this file when cron causes spikes or request-time slowness.

Backend-only tools:

- Inspect `wp cron event list` on an authorized target.
- Running jobs can trigger mail, fulfillment or billing. Reproduce only the relevant hook in an isolated test with external effects disabled.

Reference:

- WP-CLI cron command package: https://github.com/wp-cli/cron-command

Fix patterns:

- De-duplicate scheduled events and reduce frequency where possible.
- Ensure tasks are idempotent and short.
- Move heavy work off-request; cron that runs on page load can hurt TTFB.
