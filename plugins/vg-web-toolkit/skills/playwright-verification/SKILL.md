---
name: playwright-verification
description: Verify rendered web pages and user flows with an available Playwright browser. Use for browser-visible changes, responsive layout, visual comparison, or end-to-end behavior including user-facing effects of API changes.
---

# Browser Verification with Playwright

1. Identify the affected routes, expected results and test data from the request and diff. Read the project guides, manifests and browser-test configuration. Reuse the running test environment or start the documented local app and only the services the flow needs. Use a fresh browser context and safe test data for mutations.
2. Use a configured Playwright MCP when available and requested or appropriate. Otherwise use the project's installed Playwright runner or another available browser for equivalent checks when the request permits it. Report the tool actually used. When a specific tool is required and unavailable, report which browser checks remain unverified.
3. Navigate through the changed user flow. Verify links, form submissions, validation, loading and errors where relevant. For persistence, reload and confirm visible saved state. Prefer role and accessible-name locators and observable assertions over fixed delays.
4. For layout changes, inspect representative desktop and mobile widths and sizes near affected breakpoints. Compare screenshots with the supplied design at comparable dimensions. Inspect DOM or computed measurements when checking clipping, overlap and horizontal scroll. Check keyboard and focus behavior for changed controls.
5. Inspect unexpected console errors and relevant network responses, including missing resources. Identify which dependencies were real or mocked and redact private data from logs, screenshots and traces.
6. After authorized fixes, rerun the affected scenario. Report routes, viewports, asserted outcomes and any remaining limitations. Record which checks actually ran in a browser.

[Playwright best practices](https://playwright.dev/docs/best-practices)
