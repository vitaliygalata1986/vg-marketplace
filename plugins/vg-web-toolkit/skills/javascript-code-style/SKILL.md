---
name: javascript-code-style
description: Write, refactor, or review browser or Node.js JavaScript for maintainability, module boundaries, async behavior, and error handling. Use for JavaScript source without requiring a framework or a TypeScript migration.
---

# JavaScript Code Style

## Establish the runtime

Read scoped project instructions, README, manifests, lockfiles, runtime and browser targets, and existing scripts or lint configuration. In a plain HTML project, check script loading and supported browsers. For Node.js, check the package boundary, `type`, file extensions, and the actual loader. Preserve the existing ESM or CommonJS conventions and exported API.

## Implement

- Keep domain logic in focused functions and side effects close to the boundary that owns them. Reuse existing utilities when their behavior matches. Give names to inputs, results, and decisions that matter to callers.
- Prefer straightforward control flow. Normalize input where it enters the application. Preserve meaningful differences between absent, empty, zero, and false values. Handle expected failures where recovery or translation is possible and retain their cause when propagating errors.
- Await or intentionally handle every promise that matters to the operation. Run independent work concurrently when its failure and resource costs are understood. Preserve ordering for dependent work and bound concurrency when workload can grow.
- Handle cancellation and cleanup when the runtime or feature needs them. Check HTTP response status before processing a Fetch response. Preserve established timeout and retry semantics and avoid duplicate side effects.
- Use language and platform features available to the supported runtime. Keep browser-only DOM code and server-only filesystem or secret access within their respective entry points.

Verify the changed behavior through the normal caller using available project checks. Use the project's configured tools and commands where present. For TypeScript-specific contracts, see [TypeScript best practices](../typescript-best-practices/SKILL.md).

- [MDN JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
- [MDN Using promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)
- [Node.js module and package resolution](https://nodejs.org/api/packages.html)
