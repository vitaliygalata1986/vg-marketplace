[English](README.md) | [Українська](README.uk.md)

# VG Marketplace

Vitaliy Galata maintains two independent Codex plugins in one marketplace. Install either plugin or use both. The 42 skills use the project’s existing stack and tooling.

| Plugin | Version | Skills | Focus |
| --- | --- | --- | --- |
| [VG Web Toolkit](plugins/vg-web-toolkit/.codex-plugin/plugin.json) | 0.1.0 | 23 | Plan, build, review, test and document web applications |
| [VG WordPress Toolkit](plugins/vg-wordpress-toolkit/.codex-plugin/plugin.json) | 0.1.0 | 19 | Build and maintain WordPress sites, plugins and stores |

[Skill catalog, activation and sources](SKILLS.md) · [Licenses](THIRD_PARTY_NOTICES.md) · [Changelog](CHANGELOG.md)

## Local installation

From the repository root, register the [marketplace](.agents/plugins/marketplace.json) once and list its plugins. Skip registration if the same local source is already configured.

```bash
codex plugin marketplace add "$PWD"
codex plugin list --marketplace vg-marketplace --available --json
```

Run the line for each plugin you want. Start a new session afterwards and check the skill picker.

```bash
codex plugin add vg-wordpress-toolkit@vg-marketplace
codex plugin add vg-web-toolkit@vg-marketplace
```

For discovery without registration, use session-only settings from the repository root.

```bash
codex plugin list \
  -c 'marketplaces.vg-marketplace.source_type="local"' \
  -c "marketplaces.vg-marketplace.source=\"$PWD\"" \
  --marketplace vg-marketplace --available --json
```

## Updates

For a local source, update the checkout and restart Codex. For a registered Git source, refresh the snapshot with `codex plugin marketplace upgrade vg-marketplace`. If a cached plugin remains stale, reinstall only the affected plugin from the updated source. The example refreshes WordPress. Substitute `vg-web-toolkit` to refresh Web.

```bash
codex plugin remove vg-wordpress-toolkit@vg-marketplace
codex plugin add vg-wordpress-toolkit@vg-marketplace
```

## Using both plugins

- Implement a Figma frame as a classic PHP theme. Use `wp-figma-to-theme` and `wp-classic-themes` for editable sections, `figma-design-to-code` for design context and `playwright-verification` for viewport comparisons.
- Connect Next.js to WordPress. Apply `wp-rest-api` to permissions and response fields and `nextjs-best-practices` to client routing and cache behavior.
- Profile a slow catalog. Combine `wp-performance` for server queries with `performance` for browser traces.

Skills are selected by task and project evidence. Both plugins work without MCP. Use configured Figma, Playwright, GitHub, Context7 or WordPress tools only with appropriate access. Use local files, approved exports or available runners otherwise. Neither plugin installs dependencies, connects accounts or authorizes production changes.

## VG WordPress Toolkit

WordPress, PHP, MySQL, MariaDB, HTML5, CSS3, JavaScript, REST API, ACF Free/PRO, WooCommerce, Gutenberg, Interactivity API, WP-CLI, Composer, WPCS, PHP_CodeSniffer, PHPStan, PHPUnit, Playground, wp-env.

| Category | Skill | Use |
| --- | --- | --- |
| Architecture | [wp-project-triage](plugins/vg-wordpress-toolkit/skills/wp-project-triage/SKILL.md) | Classify mixed WordPress trees and route ambiguous work |
| Plugins | [wp-plugin-development](plugins/vg-wordpress-toolkit/skills/wp-plugin-development/SKILL.md) | Custom and must-use plugins, settings, hooks and CPTs |
| API | [wp-rest-api](plugins/vg-wordpress-toolkit/skills/wp-rest-api/SKILL.md) | WordPress REST routes, permissions and headless contracts |
| Themes | [wp-block-themes](plugins/vg-wordpress-toolkit/skills/wp-block-themes/SKILL.md) | Block templates, Site Editor and theme.json |
| Blocks | [wp-block-development](plugins/vg-wordpress-toolkit/skills/wp-block-development/SKILL.md) | Gutenberg block registration, rendering and migrations |
| Blocks | [wp-interactivity-api](plugins/vg-wordpress-toolkit/skills/wp-interactivity-api/SKILL.md) | Interactivity API directives, state and hydration |
| Operations | [wp-wpcli-and-ops](plugins/vg-wordpress-toolkit/skills/wp-wpcli-and-ops/SKILL.md) | WP-CLI, multisite, cron and cache operations |
| Performance | [wp-performance](plugins/vg-wordpress-toolkit/skills/wp-performance/SKILL.md) | WordPress latency, queries, caches and store bottlenecks |
| Commerce | [woocommerce-store-api](plugins/vg-wordpress-toolkit/skills/woocommerce-store-api/SKILL.md) | Store API contracts, cart sessions and variations |
| Themes | [wp-classic-themes](plugins/vg-wordpress-toolkit/skills/wp-classic-themes/SKILL.md) | Classic PHP themes, template hierarchy, The Loop and assets |
| Content | [wp-acf-development](plugins/vg-wordpress-toolkit/skills/wp-acf-development/SKILL.md) | ACF groups, Local JSON, PHP and editable sections |
| PHP | [php-code-style](plugins/vg-wordpress-toolkit/skills/php-code-style/SKILL.md) | WordPress coding standards, typing and PHPStan |
| Security | [wp-security](plugins/vg-wordpress-toolkit/skills/wp-security/SKILL.md) | WordPress permissions, nonces, forms, AJAX and uploads |
| Testing | [wp-testing](plugins/vg-wordpress-toolkit/skills/wp-testing/SKILL.md) | Verify WordPress, PHP, admin, REST and store behavior |
| Commerce | [wp-woocommerce-development](plugins/vg-wordpress-toolkit/skills/wp-woocommerce-development/SKILL.md) | Products, checkout, account, orders, HPOS and extensions |
| Database | [wp-mysql-best-practices](plugins/vg-wordpress-toolkit/skills/wp-mysql-best-practices/SKILL.md) | WP_Query, postmeta, wpdb, indexes and migrations |
| Operations | [wp-migration](plugins/vg-wordpress-toolkit/skills/wp-migration/SKILL.md) | Site moves, serialized URLs, backups and rollback |
| Design | [wp-figma-to-theme](plugins/vg-wordpress-toolkit/skills/wp-figma-to-theme/SKILL.md) | Convert Figma designs into editable WordPress themes |
| SEO | [wp-seo](plugins/vg-wordpress-toolkit/skills/wp-seo/SKILL.md) | Metadata, sitemaps and product schema ownership |

## VG Web Toolkit

HTML, CSS, JavaScript, TypeScript, React, Next.js, Node.js, REST, OpenAPI, PostgreSQL, MongoDB, Git, Figma, Playwright.

| Category | Skill | Use |
| --- | --- | --- |
| Workflow | [code-review](plugins/vg-web-toolkit/skills/code-review/SKILL.md) | Review a concrete diff and rank findings |
| Workflow | [commit](plugins/vg-web-toolkit/skills/commit/SKILL.md) | Create an authorized local Git commit |
| Testing | [playwright-verification](plugins/vg-web-toolkit/skills/playwright-verification/SKILL.md) | Verify browser behavior, layout, and visible results |
| Workflow | [standup](plugins/vg-web-toolkit/skills/standup/SKILL.md) | Summarize verified changes from Git history |
| API | [openapi](plugins/vg-web-toolkit/skills/openapi/SKILL.md) | Keep a machine-readable REST contract accurate |
| Language | [javascript-code-style](plugins/vg-web-toolkit/skills/javascript-code-style/SKILL.md) | Browser and Node.js modules, asynchronous behavior, and errors |
| Next.js | [nextjs-best-practices](plugins/vg-web-toolkit/skills/nextjs-best-practices/SKILL.md) | Version-specific routing, caching, server behavior, and metadata |
| Design | [figma-design-to-code](plugins/vg-web-toolkit/skills/figma-design-to-code/SKILL.md) | Translate a design into responsive code and compare it in a browser |
| Release | [deployment](plugins/vg-web-toolkit/skills/deployment/SKILL.md) | Verify production build, configuration, and release readiness |
| React | [vercel-react-best-practices](plugins/vg-web-toolkit/skills/vercel-react-best-practices/SKILL.md) | Rendering, data fetching, and bundle performance |
| Language | [typescript-best-practices](plugins/vg-web-toolkit/skills/typescript-best-practices/SKILL.md) | Type safety, narrowing, and runtime boundaries |
| PostgreSQL | [supabase-postgres-best-practices](plugins/vg-web-toolkit/skills/supabase-postgres-best-practices/SKILL.md) | SQL, schemas, indexes, migration safety, and connection pools |
| MongoDB | [mongodb-schema-design](plugins/vg-web-toolkit/skills/mongodb-schema-design/SKILL.md) | Document modeling, validation, and schema evolution |
| MongoDB | [mongodb-query-optimizer](plugins/vg-web-toolkit/skills/mongodb-query-optimizer/SKILL.md) | Query plans, aggregation, and indexes |
| MongoDB | [mongodb-connection](plugins/vg-web-toolkit/skills/mongodb-connection/SKILL.md) | Driver lifecycle, connection reuse, timeouts, and pools |
| API | [api-and-interface-design](plugins/vg-web-toolkit/skills/api-and-interface-design/SKILL.md) | Design REST behavior and compatibility |
| Workflow | [planning-and-task-breakdown](plugins/vg-web-toolkit/skills/planning-and-task-breakdown/SKILL.md) | Scope, dependencies, implementation order, and acceptance criteria |
| Testing | [testing](plugins/vg-web-toolkit/skills/testing/SKILL.md) | Plan and execute focused unit, integration, API, and E2E tests |
| Quality | [security-best-practices](plugins/vg-web-toolkit/skills/security-best-practices/SKILL.md) | Defensive web security review |
| Quality | [accessibility](plugins/vg-web-toolkit/skills/accessibility/SKILL.md) | Accessibility checks and WCAG guidance |
| Quality | [seo](plugins/vg-web-toolkit/skills/seo/SKILL.md) | Technical SEO for pages intended for indexing |
| Quality | [performance](plugins/vg-web-toolkit/skills/performance/SKILL.md) | Measure and diagnose browser performance |
| Documentation | [documentation-and-adrs](plugins/vg-web-toolkit/skills/documentation-and-adrs/SKILL.md) | Maintain READMEs, architecture decisions, setup, and usage guides |

## Repository structure

```text
.agents/plugins/marketplace.json
plugins/
├── vg-web-toolkit/
│   ├── .codex-plugin/plugin.json
│   └── skills/
└── vg-wordpress-toolkit/
    ├── .codex-plugin/plugin.json
    ├── skills/
    ├── lib/
    ├── licenses/
    └── sources.json
scripts/
├── validate.py
└── test_marketplace.py
```

Each skill has an English `SKILL.md` with a matching directory name, a scoped description and optional references or scripts. When adding a skill, review source and license, record the exact revision, update both catalogs and READMEs, then run the checks. See [OpenAI packaging](https://developers.openai.com/plugins/build/plugins) and the [Agent Skills specification](https://agentskills.io/specification).

## Verification

Use Python 3.9+ and PyYAML for static validation. Node.js runs the WordPress helper tests. The last command uses Codex CLI in a temporary home under the repository. It installs local copies there, checks discovery and runs helpers against synthetic fixtures. It does not invoke a model or operate a live site. If PHP CLI is available, the fixture suite also syntax-checks the bundled PHP examples without executing them.

```bash
python3 -B scripts/validate.py
TMPDIR="$PWD" python3 -B -m unittest discover -s plugins/vg-web-toolkit/skills/code-review/scripts -v
python3 -B plugins/vg-web-toolkit/skills/code-review/scripts/static_checks.py --worktree
python3 -B scripts/test_marketplace.py
python3 -B scripts/test_marketplace.py --codex
```
