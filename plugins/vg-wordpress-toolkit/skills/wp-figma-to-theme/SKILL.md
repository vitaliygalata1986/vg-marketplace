---
name: wp-figma-to-theme
description: "Use when a Figma frame, screenshot or authorized design export must become editable WordPress templates. Skip standalone frontend mockups, Figma file editing and unrelated theme maintenance."
---

# Turn a Figma design into a WordPress theme

1. Identify the frame, routes, content states and viewport targets. Use an available Figma MCP for scoped design context, metadata, images and screenshots. Reuse retrieved sections under Starter limits. If access is restricted, use permitted exports, fonts and measurements. Record missing states and substitutions. Do not bypass restrictions or use a full-page screenshot as the implementation.
2. Inventory colors, typography, sizes, spacing, breakpoints and repeating components. If available, use `figma-design-to-code` for general design extraction. Decide classic or block architecture from the project and brief. Keep the existing CSS and JavaScript stack without adding React, Next.js or Tailwind to a PHP theme.
3. Build a [frame-to-content map](references/content-map.md) before coding. Assign each dynamic section to a template, field owner, editor control, data source and fallback. Prefer native WordPress content. Design ACF groups only when appropriate and gate PRO features separately.
4. Implement semantic HTML and reusable PHP parts or serialized blocks and patterns. Use theme assets for decoration and WordPress attachments for editorial images. Enqueue styles, fonts and scripts by dependency and route. Preserve navigation, keyboard behavior and responsive layout between supplied widths.
5. Verify the real rendered page at target widths including long, missing and reordered content. Use optional Playwright guidance or an available browser. Compare matching screenshots with the design for typography, crop, alignment, spacing and interactions. Report viewport evidence, residual differences and any unverified states.
