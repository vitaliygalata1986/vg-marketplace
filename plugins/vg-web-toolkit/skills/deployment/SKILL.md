---
name: deployment
description: Check that a web project is ready to deploy to its existing or explicitly selected platform. Use for production builds, environment configuration, CI/CD, hosting settings, container builds, or release preparation.
---

# Deployment Readiness

1. Read the project guides, lockfiles, runtime and build configuration, CI workflows, and platform files. Identify which package and artifact are deployed, the expected runtime versions, environment, entry point, and deployment mechanism. Choose platform-specific checks only for the platform in use.
2. Run the documented production build and relevant project checks in a safe local environment. Use the existing package manager and dependencies. If the build invokes remote services, uploads artifacts, or runs migrations, confirm the action is authorized before running it. Verify the built artifact with a relevant smoke check where feasible.
3. Inventory required configuration by variable name, build-time versus runtime use, and target environment. Keep secret values out of logs, client bundles, container layers, and the handoff. Check public prefixes and CI permissions where relevant.
4. Verify that routing, serving or start commands, health checks, and static assets match the target. If Docker is in use, inspect build context, runtime user and ports, and build secrets handling. If Vercel is in use, check project root, framework settings, environment targets and the deployment model. Use already configured tools.
5. Record build and smoke-check evidence, remaining prerequisites, and any migration or rollback sequence that matters. Publishing artifacts, pushing Git refs, changing live settings, and deploying require explicit user authorization.

- [Docker build best practices](https://docs.docker.com/build/building/best-practices/)
- [GitHub Actions deployment environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)
- [Next.js self-hosting](https://nextjs.org/docs/app/guides/self-hosting)
- [Vercel project configuration](https://vercel.com/docs/project-configuration)
