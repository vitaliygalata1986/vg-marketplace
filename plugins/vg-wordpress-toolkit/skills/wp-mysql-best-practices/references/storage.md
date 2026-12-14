# Storage decisions

The conventional wp_ names below describe a schema, never a literal deployment prefix.

| Data | Conventional tables | Preferred access |
| --- | --- | --- |
| Posts, attachments and CPTs | wp_posts, wp_postmeta | WP_Query, get_post, get_post_meta and update_post_meta |
| Accounts and profiles | wp_users, wp_usermeta | WP_User_Query, user and metadata APIs |
| Terms and membership | wp_terms, wp_term_taxonomy, wp_term_relationships, wp_termmeta | get_terms, wp_get_object_terms, wp_set_object_terms |
| Site settings | wp_options | get_option, update_option and delete_option when authorized |
| Regenerable values | options or persistent cache | get_transient, set_transient and targeted invalidation |

Prefer `$wpdb->posts`, `$wpdb->users` and similar properties. Use `$wpdb->prefix` for a site-specific custom table, `$wpdb->base_prefix` only for deliberately shared data. On multisite check the active blog, network options and user scope. Always restore after switching blogs.

Before adding large autoloaded values measure total bytes and largest owners using version-aware WordPress or WP-CLI tools. Modern versions can use multiple autoload values. Trace readers before changing policy. Keep seldom-read data out of the hot path and retain recoverable backups. A transient can disappear before expiry. Treat false as a miss, regenerate safely and never store the only copy there.
