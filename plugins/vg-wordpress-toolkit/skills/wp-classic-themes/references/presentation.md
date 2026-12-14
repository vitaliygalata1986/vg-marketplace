# Navigation, images and responsive presentation

## HTML and menus

Use `language_attributes()`, the configured charset, a viewport meta tag, `body_class()` and a skip link to a single main landmark. Render named locations registered on `after_setup_theme` via `wp_nav_menu()`. Check `has_nav_menu()` and choose a deliberate fallback. A mobile menu toggle should be a button with a unique controlled region, synchronized `aria-expanded`, focus return on Escape and usable navigation if JavaScript fails.

## Media

Register `post-thumbnails` support and only needed `add_image_size()` crops. Prefer `the_post_thumbnail()` or `wp_get_attachment_image()` with the relevant size. Keep generated srcset, accurate sizes, width and height. Read editorial alt text and use empty alt for decoration. Handle missing attachments without broken links. Existing images may lack the new crop. Plan authorized regeneration separately.

## Styles, scripts and translations

Scope CSS to parts, use intrinsic layouts, wrapping, logical properties and breakpoints driven by content. Check zoom, keyboard focus, reduced motion, long translations and RTL. Keep the project's asset pipeline. Use dependencies, versioned handles and conditional enqueueing. The strategy array in the setup example requires WordPress 6.3 or newer. Use compatible footer loading on older versions.

Use a stable text domain matching the theme slug. Localize static strings with `__()` or escaped variants. Use `_n()` for plural forms, placeholders and translator comments for substitutions, and `wp_set_script_translations()` for applicable JS. Escape URLs, attributes and text at output. Never escape the entire HTML result of a trusted template as plain text.
