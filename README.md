# VG Web Toolkit

VG Web Toolkit is a Codex plugin by Vitaliy Galata for planning, building, reviewing, testing, and preparing web projects for release. VG Marketplace is the repository-local catalog that makes the plugin discoverable in Codex.

The toolkit covers HTML, CSS, browser JavaScript, TypeScript, React, Next.js, Node.js, REST and OpenAPI, PostgreSQL, MongoDB, Git, Figma, and Playwright. The skills use the stack and tools already available to each project.

## Skills

| Category | Skill | Use |
| --- | --- | --- |
| Language | [javascript-code-style](plugins/vg-web-toolkit/skills/javascript-code-style/SKILL.md) | Browser and Node.js modules, asynchronous behavior, and errors |
| Language | [typescript-best-practices](plugins/vg-web-toolkit/skills/typescript-best-practices/SKILL.md) | Type safety, narrowing, and runtime boundaries |
| React | [vercel-react-best-practices](plugins/vg-web-toolkit/skills/vercel-react-best-practices/SKILL.md) | Rendering, data fetching, and bundle performance |
| Next.js | [nextjs-best-practices](plugins/vg-web-toolkit/skills/nextjs-best-practices/SKILL.md) | Version-specific routing, caching, server behavior, and metadata |
| Design | [figma-design-to-code](plugins/vg-web-toolkit/skills/figma-design-to-code/SKILL.md) | Translate a design into responsive code and compare it in a browser |
| PostgreSQL | [supabase-postgres-best-practices](plugins/vg-web-toolkit/skills/supabase-postgres-best-practices/SKILL.md) | SQL, schemas, indexes, migration safety, and connection pools |
| MongoDB | [mongodb-schema-design](plugins/vg-web-toolkit/skills/mongodb-schema-design/SKILL.md) | Document modeling, validation, and schema evolution |
| MongoDB | [mongodb-query-optimizer](plugins/vg-web-toolkit/skills/mongodb-query-optimizer/SKILL.md) | Query plans, aggregation, and indexes |
| MongoDB | [mongodb-connection](plugins/vg-web-toolkit/skills/mongodb-connection/SKILL.md) | Driver lifecycle, connection reuse, timeouts, and pools |
| API | [api-and-interface-design](plugins/vg-web-toolkit/skills/api-and-interface-design/SKILL.md) | Design REST behavior and compatibility |
| API | [openapi](plugins/vg-web-toolkit/skills/openapi/SKILL.md) | Keep a machine-readable REST contract accurate |
| Workflow | [project planning and task breakdown](plugins/vg-web-toolkit/skills/planning-and-task-breakdown/SKILL.md) | Scope, dependencies, implementation order, and acceptance criteria |
| Workflow | [code-review](plugins/vg-web-toolkit/skills/code-review/SKILL.md) | Review a concrete diff and rank findings |
| Workflow | [commit](plugins/vg-web-toolkit/skills/commit/SKILL.md) | Create an authorized local Git commit |
| Workflow | [standup](plugins/vg-web-toolkit/skills/standup/SKILL.md) | Summarize verified changes from Git history |
| Testing | [testing](plugins/vg-web-toolkit/skills/testing/SKILL.md) | Plan and execute focused unit, integration, API, and E2E tests |
| Testing | [playwright-verification](plugins/vg-web-toolkit/skills/playwright-verification/SKILL.md) | Verify browser behavior, layout, and visible results |
| Quality | [security-best-practices](plugins/vg-web-toolkit/skills/security-best-practices/SKILL.md) | Defensive web security review |
| Quality | [accessibility](plugins/vg-web-toolkit/skills/accessibility/SKILL.md) | Accessibility checks and WCAG guidance |
| Quality | [seo](plugins/vg-web-toolkit/skills/seo/SKILL.md) | Technical SEO for pages intended for indexing |
| Quality | [performance](plugins/vg-web-toolkit/skills/performance/SKILL.md) | Measure and diagnose browser performance |
| Release | [deployment](plugins/vg-web-toolkit/skills/deployment/SKILL.md) | Verify production build, configuration, and release readiness |
| Documentation | [documentation-and-adrs](plugins/vg-web-toolkit/skills/documentation-and-adrs/SKILL.md) | Maintain READMEs, architecture decisions, setup, and usage guides |

See [SKILLS.md](SKILLS.md) for activation rules, dependencies, source revisions, and adaptations. [Third-party notices](THIRD_PARTY_NOTICES.md) records redistribution terms.

## Repository structure

The [marketplace catalog](.agents/plugins/marketplace.json) points to the [plugin manifest](plugins/vg-web-toolkit/.codex-plugin/plugin.json). Each skill has its own directory under `plugins/vg-web-toolkit/skills/`. Resources and license files sit with the skill that uses them.

<details>
<summary>Complete repository tree</summary>

```text
.
├── .agents
│   └── plugins
│       └── marketplace.json
├── plugins
│   └── vg-web-toolkit
│       ├── .codex-plugin
│       │   └── plugin.json
│       └── skills
│           ├── accessibility
│           │   ├── references
│           │   │   ├── A11Y-PATTERNS.md
│           │   │   ├── AUDIT-GUIDE.md
│           │   │   └── WCAG.md
│           │   ├── LICENSE
│           │   └── SKILL.md
│           ├── api-and-interface-design
│           │   ├── references
│           │   │   └── REST-PATTERNS.md
│           │   ├── LICENSE
│           │   └── SKILL.md
│           ├── code-review
│           │   ├── agents
│           │   │   └── openai.yaml
│           │   ├── references
│           │   │   └── review-checklist.md
│           │   ├── scripts
│           │   │   ├── static_checks.py
│           │   │   └── test_static_checks.py
│           │   └── SKILL.md
│           ├── commit
│           │   └── SKILL.md
│           ├── deployment
│           │   └── SKILL.md
│           ├── documentation-and-adrs
│           │   ├── references
│           │   │   ├── ADR.md
│           │   │   └── MAINTENANCE.md
│           │   ├── LICENSE
│           │   └── SKILL.md
│           ├── figma-design-to-code
│           │   └── SKILL.md
│           ├── javascript-code-style
│           │   └── SKILL.md
│           ├── mongodb-connection
│           │   ├── references
│           │   │   └── monitoring-guide.md
│           │   ├── LICENSE
│           │   └── SKILL.md
│           ├── mongodb-query-optimizer
│           │   ├── references
│           │   │   ├── aggregation-optimization.md
│           │   │   ├── antipattern-examples.md
│           │   │   ├── core-indexing-principles.md
│           │   │   └── update-query-examples.md
│           │   ├── LICENSE
│           │   └── SKILL.md
│           ├── mongodb-schema-design
│           │   ├── references
│           │   │   ├── antipattern-excessive-lookups.md
│           │   │   ├── antipattern-unnecessary-collections.md
│           │   │   ├── antipattern-unnecessary-indexes.md
│           │   │   ├── fundamental-document-model.md
│           │   │   ├── fundamental-document-size.md
│           │   │   ├── fundamental-embed-vs-reference.md
│           │   │   ├── fundamental-schema-validation.md
│           │   │   ├── pattern-approximation.md
│           │   │   ├── pattern-archive.md
│           │   │   ├── pattern-attribute.md
│           │   │   ├── pattern-bucket.md
│           │   │   ├── pattern-computed.md
│           │   │   ├── pattern-document-versioning.md
│           │   │   ├── pattern-extended-reference.md
│           │   │   ├── pattern-outlier.md
│           │   │   ├── pattern-polymorphic.md
│           │   │   ├── pattern-schema-versioning.md
│           │   │   ├── pattern-time-series-collections.md
│           │   │   ├── source-query-stats.md
│           │   │   └── source-slow-query-logs.md
│           │   ├── LICENSE
│           │   └── SKILL.md
│           ├── nextjs-best-practices
│           │   └── SKILL.md
│           ├── openapi
│           │   ├── agents
│           │   │   └── openai.yaml
│           │   └── SKILL.md
│           ├── performance
│           │   ├── references
│           │   │   ├── MEASUREMENT.md
│           │   │   ├── OPTIMIZATION.md
│           │   │   └── RUM.md
│           │   ├── LICENSE
│           │   └── SKILL.md
│           ├── planning-and-task-breakdown
│           │   ├── references
│           │   │   └── TASK-TEMPLATE.md
│           │   ├── LICENSE
│           │   └── SKILL.md
│           ├── playwright-verification
│           │   └── SKILL.md
│           ├── security-best-practices
│           │   ├── agents
│           │   │   └── openai.yaml
│           │   ├── references
│           │   │   ├── javascript-express-web-server-security.md
│           │   │   ├── javascript-general-web-frontend-security.md
│           │   │   ├── javascript-typescript-nextjs-web-server-security.md
│           │   │   └── javascript-typescript-react-web-frontend-security.md
│           │   ├── LICENSE.txt
│           │   └── SKILL.md
│           ├── seo
│           │   ├── references
│           │   │   ├── STRUCTURED-DATA.md
│           │   │   └── TECHNICAL-SEO.md
│           │   ├── LICENSE
│           │   └── SKILL.md
│           ├── standup
│           │   └── SKILL.md
│           ├── supabase-postgres-best-practices
│           │   ├── references
│           │   │   ├── _sections.md
│           │   │   ├── advanced-full-text-search.md
│           │   │   ├── advanced-jsonb-indexing.md
│           │   │   ├── conn-idle-timeout.md
│           │   │   ├── conn-limits.md
│           │   │   ├── conn-pooling.md
│           │   │   ├── conn-prepared-statements.md
│           │   │   ├── data-batch-inserts.md
│           │   │   ├── data-n-plus-one.md
│           │   │   ├── data-pagination.md
│           │   │   ├── data-upsert.md
│           │   │   ├── lock-advisory.md
│           │   │   ├── lock-deadlock-prevention.md
│           │   │   ├── lock-short-transactions.md
│           │   │   ├── lock-skip-locked.md
│           │   │   ├── monitor-explain-analyze.md
│           │   │   ├── monitor-pg-stat-statements.md
│           │   │   ├── monitor-vacuum-analyze.md
│           │   │   ├── query-composite-indexes.md
│           │   │   ├── query-covering-indexes.md
│           │   │   ├── query-index-types.md
│           │   │   ├── query-missing-indexes.md
│           │   │   ├── query-partial-indexes.md
│           │   │   ├── schema-constraints.md
│           │   │   ├── schema-data-types.md
│           │   │   ├── schema-foreign-key-indexes.md
│           │   │   ├── schema-lowercase-identifiers.md
│           │   │   ├── schema-partitioning.md
│           │   │   ├── schema-primary-keys.md
│           │   │   ├── security-privileges.md
│           │   │   ├── security-rls-basics.md
│           │   │   └── security-rls-performance.md
│           │   ├── LICENSE
│           │   └── SKILL.md
│           ├── testing
│           │   ├── references
│           │   │   └── typescript.md
│           │   ├── LICENSE
│           │   └── SKILL.md
│           ├── typescript-best-practices
│           │   ├── references
│           │   │   └── patterns.md
│           │   ├── LICENSE
│           │   └── SKILL.md
│           └── vercel-react-best-practices
│               ├── rules
│               │   ├── _sections.md
│               │   ├── _template.md
│               │   ├── advanced-effect-event-deps.md
│               │   ├── advanced-event-handler-refs.md
│               │   ├── advanced-init-once.md
│               │   ├── advanced-use-latest.md
│               │   ├── async-api-routes.md
│               │   ├── async-cheap-condition-before-await.md
│               │   ├── async-defer-await.md
│               │   ├── async-dependencies.md
│               │   ├── async-parallel.md
│               │   ├── async-suspense-boundaries.md
│               │   ├── bundle-analyzable-paths.md
│               │   ├── bundle-barrel-imports.md
│               │   ├── bundle-conditional.md
│               │   ├── bundle-defer-third-party.md
│               │   ├── bundle-dynamic-imports.md
│               │   ├── bundle-preload.md
│               │   ├── client-event-listeners.md
│               │   ├── client-localstorage-schema.md
│               │   ├── client-passive-event-listeners.md
│               │   ├── client-swr-dedup.md
│               │   ├── js-batch-dom-css.md
│               │   ├── js-cache-function-results.md
│               │   ├── js-cache-property-access.md
│               │   ├── js-cache-storage.md
│               │   ├── js-combine-iterations.md
│               │   ├── js-early-exit.md
│               │   ├── js-flatmap-filter.md
│               │   ├── js-hoist-regexp.md
│               │   ├── js-index-maps.md
│               │   ├── js-length-check-first.md
│               │   ├── js-min-max-loop.md
│               │   ├── js-request-idle-callback.md
│               │   ├── js-set-map-lookups.md
│               │   ├── js-tosorted-immutable.md
│               │   ├── rendering-activity.md
│               │   ├── rendering-animate-svg-wrapper.md
│               │   ├── rendering-conditional-render.md
│               │   ├── rendering-content-visibility.md
│               │   ├── rendering-hoist-jsx.md
│               │   ├── rendering-hydration-no-flicker.md
│               │   ├── rendering-hydration-suppress-warning.md
│               │   ├── rendering-resource-hints.md
│               │   ├── rendering-script-defer-async.md
│               │   ├── rendering-svg-precision.md
│               │   ├── rendering-usetransition-loading.md
│               │   ├── rerender-defer-reads.md
│               │   ├── rerender-dependencies.md
│               │   ├── rerender-derived-state-no-effect.md
│               │   ├── rerender-derived-state.md
│               │   ├── rerender-functional-setstate.md
│               │   ├── rerender-lazy-state-init.md
│               │   ├── rerender-memo-with-default-value.md
│               │   ├── rerender-memo.md
│               │   ├── rerender-move-effect-to-event.md
│               │   ├── rerender-no-inline-components.md
│               │   ├── rerender-simple-expression-in-memo.md
│               │   ├── rerender-split-combined-hooks.md
│               │   ├── rerender-transitions.md
│               │   ├── rerender-use-deferred-value.md
│               │   ├── rerender-use-ref-transient-values.md
│               │   ├── server-after-nonblocking.md
│               │   ├── server-auth-actions.md
│               │   ├── server-cache-lru.md
│               │   ├── server-cache-react.md
│               │   ├── server-dedup-props.md
│               │   ├── server-hoist-static-io.md
│               │   ├── server-no-shared-module-state.md
│               │   ├── server-parallel-fetching.md
│               │   ├── server-parallel-nested-fetching.md
│               │   └── server-serialization.md
│               ├── AGENTS.md
│               ├── LICENSE
│               ├── README.md
│               ├── SKILL.md
│               └── metadata.json
├── scripts
│   └── validate.py
├── CHANGELOG.md
├── README.md
├── SKILLS.md
└── THIRD_PARTY_NOTICES.md
```

</details>

## Local installation

Use a recent Codex CLI or the Codex surface in the ChatGPT desktop app. From the root of your local copy, register the catalog and install the plugin:

```bash
codex plugin marketplace add "$PWD"
codex plugin list --marketplace vg-marketplace --available --json
codex plugin add vg-web-toolkit@vg-marketplace
```

These commands register and install the local package in your Codex environment. In the desktop app, open this repository as a project, restart the app if needed, and open **Plugins → VG Marketplace → VG Web Toolkit → Install**. A repository-local marketplace is also discoverable from supported desktop clients when the repository is open. Start a new session after installation and use the skill picker to verify the skills are available.

To check discovery from this directory before installation, use session-only marketplace settings:

```bash
codex plugin list \
  -c 'marketplaces.vg-marketplace.source_type="local"' \
  -c "marketplaces.vg-marketplace.source=\"$PWD\"" \
  --marketplace vg-marketplace --available --json
```

The discovery command was checked with Codex CLI 0.175.0. For the install surface and local path behavior, see [OpenAI's packaging guide](https://developers.openai.com/plugins/build/plugins).

## Updating a local installation

Update the files in the registered local source and start a new Codex session. In the desktop app, restart to pick up changes. If an installed copy still reflects old files, reinstall from the same source:

```bash
codex plugin remove vg-web-toolkit@vg-marketplace
codex plugin add vg-web-toolkit@vg-marketplace
```

For a marketplace registered from a Git URL, refresh its snapshot first with `codex plugin marketplace upgrade vg-marketplace`. Use a new plugin version when distributing a release.

## Using the skills

Type `$` in Codex and select the installed skill, or describe the job and let Codex choose an applicable skill. The relevant workflow is selected from both the task and the affected project stack.

- “Use VG Web Toolkit to review my working changes. Give severity-ranked findings with file locations.”
- “Use `openapi` to update the contract for these changed route handlers and check the documented responses.”
- “Implement this Figma frame using the existing components and compare the mobile and desktop layouts. Use the supplied export if the file is restricted.”
- “Check whether this Node.js project is ready for its existing Docker deployment and run the local production build.”

## Skills, plugins, MCP, and project instructions

| Concept | Role |
| --- | --- |
| Skill | Task-specific guidance in `SKILL.md`, with optional examples, scripts, and references |
| Plugin | A package that exposes skills and can also bundle integrations, hooks, or other capabilities |
| Marketplace | A catalog that points Codex to plugin packages and defines availability |
| MCP | An optional connection to tools or data. Examples include Figma, Playwright, shadcn, Context7, GitHub, Supabase, and Vercel |
| `AGENTS.md` | Repository or directory guidance for work in that scope, including conventions and required checks |

VG Web Toolkit bundles skills. Its manifest requires no MCP server, account connection, or package-manager installation. Individual workflows can use already configured tools with the appropriate project access. When an integration is unavailable, use the workflow's documented fallback and report any missing evidence.

## Adding a skill

1. Create `plugins/vg-web-toolkit/skills/<name>/SKILL.md`. Use a lowercase hyphenated directory name and the same frontmatter `name`. Write a focused `description` that identifies the task and applicable stack.
2. Keep the entrypoint short. Put detailed examples in `references/` and link them where they apply. Add scripts or assets when the workflow needs them.
3. For upstream material, inspect the pinned source and necessary files before importing. Preserve its license and attribution. Document the source, revision, dependency and changes in [SKILLS.md](SKILLS.md) and [Third-party notices](THIRD_PARTY_NOTICES.md).
4. Run the package checks and update the catalog table and repository tree in this README. New skill directories are discovered from the plugin's `skills` path. See the [Agent Skills specification](https://agentskills.io/specification).

## Validation

Run from the repository root with Python 3.9 or newer. The structural validator uses PyYAML to parse frontmatter. PyYAML is a development-tool dependency only. The review helper and its tests use Python's standard library and Git.

```bash
python3 -B scripts/validate.py
python3 -B -m unittest discover -s plugins/vg-web-toolkit/skills/code-review/scripts -v
python3 -B plugins/vg-web-toolkit/skills/code-review/scripts/static_checks.py --worktree
```

For local smoke testing after installation, start a clean session in each representative project and ask for the relevant task. Confirm selection and output using the [scenario matrix](SKILLS.md#verification-scenarios). Installation and model-driven skill selection are separate from the static checks.

See the [changelog](CHANGELOG.md) for release history.
