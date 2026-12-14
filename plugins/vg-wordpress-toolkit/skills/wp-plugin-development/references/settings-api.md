> Adapted by VG WordPress Toolkit on 2026-12-14. Selected guidance for the installed WordPress version. [Source](https://github.com/WordPress/agent-skills/blob/e6d9f2b65f9d18c991c697423268418bf73cd498/skills/wp-plugin-development/references/settings-api.md) · GPL-2.0-or-later

# Settings API (admin options)

Use this file when adding settings pages or storing user-configurable options.

Core APIs:

- `register_setting()`
- `add_settings_section()`
- `add_settings_field()`

Upstream references:

- Settings API overview: https://developer.wordpress.org/plugins/settings/settings-api/
- Register settings: https://developer.wordpress.org/plugins/settings/registration/
- Add settings fields: https://developer.wordpress.org/plugins/settings/settings-fields/

Practical guardrails:

- Use `sanitize_callback` to validate/sanitize data.
- Use capability checks (commonly `manage_options`) for settings screens and saves.
- Escape values on output (`esc_attr`, `esc_html`, etc.).
