---
name: accessibility
description: Review or improve browser UI accessibility. Use for semantic HTML, keyboard navigation, focus, accessible names and forms, color contrast, assistive technology behavior, or a WCAG review.
license: MIT
metadata:
  author: web-quality-skills
  version: "2.0"
---

# Accessibility

1. Identify the affected pages, components, states, and target standard. Use the current project components and styling. Read the relevant sections of the [WCAG criteria reference](references/WCAG.md) and verify criteria against the standard when making conformance claims.
2. Inspect rendered headings, landmarks, control names, roles, states, text alternatives, and labels. Prefer native elements. Check contrast, reflow and zoom, focus visibility, keyboard order, error recovery, and live status updates where they apply.
3. Exercise the affected flow with the keyboard. Check dialog focus on open and close, form errors, and any interactions that require dragging or pointer precision. Inspect an accessibility tree or use the project's available screen reader where possible. Read [component patterns](references/A11Y-PATTERNS.md) for implementation examples.
4. Use existing Lighthouse, axe, Playwright, or browser tooling for repeatable evidence when available. Read [audit examples and checklists](references/AUDIT-GUIDE.md) for targeted details. Automated results cover only part of WCAG. Report which states and manual checks were observed, what changed, and what remains unverified.

[WCAG 2.2](https://www.w3.org/TR/WCAG22/)
