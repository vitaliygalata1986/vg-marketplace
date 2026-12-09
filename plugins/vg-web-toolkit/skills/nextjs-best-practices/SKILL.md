---
name: nextjs-best-practices
description: Implement or review Next.js features using the installed version's conventions. Use in Next.js projects for routing, Server and Client Components, fetching, streaming, caching, mutations, metadata, or images.
---

# Next.js Best Practices

## Identify project conventions

Read the applicable guides, package manifest and lockfile, Next.js configuration, and the affected route. Check the versions actually resolved for Next.js and React. Use the documentation bundled with the installed Next.js version when present, including the local `next/dist/docs/` directory when provided. Otherwise use the official documentation or source tag for the installed release. Confirm which router, runtime, and feature flags the route uses. Keep Pages Router conventions for routes that already use them.

## App Router decisions

- **Routes and boundaries.** Use the existing file conventions for layouts, pages, loading, errors, and route parameters. Keep server-only code and data on the server. Add a Client Component boundary when browser APIs, event handlers, or client hooks are needed. Pass only the props the browser needs and verify that they are serializable.
- **Data and streaming.** Fetch at the appropriate server or client boundary and preserve authorization. Place Suspense and loading states where users benefit from independent content appearing as it becomes available. Check error and empty states and any deployment proxy that can buffer a streamed response.
- **Caching.** Read the installed version's defaults and active cache configuration. Choose cache scope from the data's freshness, identity and authorization requirements. Verify the cache key and invalidation after mutations. Keep per-user results out of shared caches unless the isolation is explicit and verified.
- **Mutations and HTTP endpoints.** Use Server Actions where they fit the app's mutation flow and Route Handlers for HTTP endpoints in the App Router. Treat either entry point as a server boundary. Check authorization and input there, confirm runtime support, and return the route's actual response and caching semantics.
- **Metadata and images.** Use App Router metadata exports or file conventions where supported. Verify the rendered title, description, canonical and social metadata when part of the task. Apply the project's existing image strategy. For `next/image`, check configured sources, dimensions, responsive sizing and optimization support for the deployment mode.

Run relevant existing checks and verify changed routes through their normal entry points. For React rendering, bundle and component performance, use [Vercel React Best Practices](../vercel-react-best-practices/SKILL.md) when relevant.

- [Version-matched docs for coding agents](https://nextjs.org/docs/app/guides/ai-agents)
- [Next.js App Router](https://nextjs.org/docs/app)
- [Next.js release tags](https://github.com/vercel/next.js/tags)
