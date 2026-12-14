# Reusable sections and ACF Blocks

For each section specify the owner, location rule, required fields, return formats, editor instructions, empty state and preview. For example, a page hero may use the page title and featured image with a Group for an optional text label and link. Use a native template part for the output. Reuse it across templates by passing normalized values to `get_template_part()` where the target supports its arguments parameter.

- Inspect an image field's actual ID, array or URL format. Prefer attachment IDs and responsive image helpers. Validate link arrays, escape href and label separately, and constrain target values.
- For Gallery, check PRO first. Preserve editor ordering and skip missing or inaccessible attachments. Fall back to a supported native gallery if required by the brief.
- For Flexible Content, map approved layout names to known template files. Read `get_sub_field()` only within the correct row and avoid nested loops that advance the parent.
- Check for a registered block type and active PRO support before exposing an ACF Block. For a compatible modern project use `block.json` with the ACF render template or callback and register it on `init`. Match the precise block name in the field group's location rule. Retain the existing registration method in older projects.
- Treat editor preview and frontend as separate render contexts. Keep instance IDs unique, honor supports and anchors, and give missing data a useful preview. Check duplicate instances and editor save/reload. Avoid assuming every block stores data as ordinary post metadata.

[ACF Block configuration](https://www.advancedcustomfields.com/resources/acf-block-configuration-via-block-json/) · [Field access](https://www.advancedcustomfields.com/resources/get_field/)
