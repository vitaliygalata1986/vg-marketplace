---
name: figma-design-to-code
description: Implement a web design from a Figma frame, component, or authorized export. Use when translating a design into HTML, CSS, JavaScript, React, or Next.js and comparing the rendered result with the design.
---

# Figma Design to Code

## Read the design

Identify the requested frame or component, variants, target viewports, and interactions. Read project guides and inspect existing design tokens, styles, components, and available assets. Use the project's stack and styling conventions.

Use the configured Figma MCP when available and the user has access to the design. Work with the requested frame or smallest useful section. Inspect the current tool definitions before calling them.

- Prefer `get_design_context` when available. Use the returned render or `get_screenshot` as the visual target. Consult `get_metadata` when the hierarchy or child IDs are needed. Reuse already obtained context and request only the missing information.
- On Starter or with restricted seats, tools and quotas depend on the account, file permissions, and client. If full design context is unavailable, combine available metadata and screenshots. If MCP reads are blocked or the quota is exhausted, use authorized exports, design notes, and measurements supplied by the user. Continue work supported by the available evidence and state material gaps.
- Record the visible structure, width and height behavior, layout constraints, gaps, colors, typography, and states. Use variables, styles, or mapped components where available. Inspect original raster and vector assets through approved tools or supplied exports. Keep temporary asset URLs out of the implementation and use the project's asset pipeline.
- Use known font families, weights and values when supplied. For missing typography, choose a compatible available substitute, name it in the handoff, and distinguish measured values from visual estimates.

## Implement and compare

Translate the layout into semantic HTML and CSS. Reuse project components and tokens. Implement interactive states through the project's JavaScript, React, or Next.js components when present. Use responsive layout constraints that preserve the design intent across widths. Keep full-page or frame screenshots as comparison evidence and use native markup and individual assets for the UI.

Compare the running page against the reference at matching desktop and mobile sizes, then exercise relevant breakpoints, keyboard navigation, and interactive states. Use Playwright or the available browser tooling and the [browser verification workflow](../playwright-verification/SKILL.md). Report which views were compared and any remaining differences, including unavailable assets or substituted fonts.

- [Figma MCP tools and prompts](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/)
- [Figma MCP rate limits and access](https://developers.figma.com/docs/figma-mcp-server/plans-access-and-permissions/)
