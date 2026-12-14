# Third-Party Notices

Full notices travel with each plugin. [SKILLS.md](SKILLS.md) identifies sources and scope. The repository has no umbrella license for the VG-authored material.

## VG WordPress Toolkit 0.1.0

| Source | Credit | License copy | Pinned Git revision |
| --- | --- | --- | --- |
| [WordPress/agent-skills](https://github.com/WordPress/agent-skills/tree/e6d9f2b65f9d18c991c697423268418bf73cd498) | WordPress Contributors | [GPL-2.0-or-later](plugins/vg-wordpress-toolkit/licenses/wordpress.txt) | `e6d9f2b65f9d18c991c697423268418bf73cd498` |
| [woocommerce/woocommerce](https://github.com/woocommerce/woocommerce/tree/aada54f1a9169e352e1bb32be99a5949dbafe6d7) | WooCommerce Contributors | [GPL-2.0-or-later](plugins/vg-wordpress-toolkit/licenses/woocommerce.txt) | `aada54f1a9169e352e1bb32be99a5949dbafe6d7` |
| [Lonsdale201/wp-agent-skills](https://github.com/Lonsdale201/wp-agent-skills/tree/7eac3b10c3b5ace12908c3616d3b3b985942d771) | Soczó Kristóf, Lonsdale201 and wp-agent-skills contributors | [MIT](plugins/vg-wordpress-toolkit/licenses/lonsdale.txt) | `7eac3b10c3b5ace12908c3616d3b3b985942d771` |
| [wpultimatesecurity/wordpress-security-skills](https://github.com/wpultimatesecurity/wordpress-security-skills/tree/a0ba3ab3d524f033e2c985a771f22577b6f4bda8) | Rizvi | [MIT](plugins/vg-wordpress-toolkit/licenses/security.txt) | `a0ba3ab3d524f033e2c985a771f22577b6f4bda8` |

The [source manifest](plugins/vg-wordpress-toolkit/sources.json) maps each adapted skill to the original directories. Vitaliy Galata maintains these adaptations, dated 2026-12-14. The GPL-derived instructions, selected references and Node source are distributed in editable form under GPL-2.0-or-later. The WordPress notice includes the full GPL v2 text. The WooCommerce license retains its historical notices. MIT notices cover the corresponding selected material.

- WordPress Contributors document AI-assisted drafting and contributor review. We combined routing with project inspection, narrowed triggers, adapted three file readers and their shared traversal, selected references and folded PHPStan, Playground and wp-env into language and testing workflows. Upstream installation tools and automatic WP-CLI probes are excluded.
- WooCommerce 11.3.2 contributed Store API conventions and product lookup guidance. Changes focus on public extension points, visibility and safe fixtures. No WooCommerce core checkout is required.
- Soczó Kristóf's classic theme and ACF materials are grouped into topic references. We removed cross-package dependencies, fixed version assumptions and the ACF test plugin. No ACF PRO code or assets are bundled.
- Rizvi's permission, nonce and file-upload checklists are scoped to WordPress UI operations. The package excludes runnable PHP examples and scanners.
- The five original workflows cover store development, MySQL/MariaDB, Figma implementation, site migration and WordPress SEO. Their documentation sources are linked in the catalog.

## VG Web Toolkit 0.1.0

License copies for these skills are in their respective skill directories.

| Upstream author or maintainer | Material | License copies |
| --- | --- | --- |
| Vercel Engineering, originally created by Shuding at Vercel | `vercel-react-best-practices` 1.0.0 | [MIT notice](plugins/vg-web-toolkit/skills/vercel-react-best-practices/LICENSE) |
| Lauren Tan | `typescript-best-practices` from pstack | [MIT](plugins/vg-web-toolkit/skills/typescript-best-practices/LICENSE) |
| Supabase | `supabase-postgres-best-practices` 1.1.1 | [MIT](plugins/vg-web-toolkit/skills/supabase-postgres-best-practices/LICENSE) |
| MongoDB | `mongodb-schema-design`, `mongodb-query-optimizer`, `mongodb-connection` 1.1.0 | [Schema design](plugins/vg-web-toolkit/skills/mongodb-schema-design/LICENSE), [Optimizer](plugins/vg-web-toolkit/skills/mongodb-query-optimizer/LICENSE), [Connection](plugins/vg-web-toolkit/skills/mongodb-connection/LICENSE), all Apache-2.0 |
| Addy Osmani | `api-and-interface-design`, `planning-and-task-breakdown`, `documentation-and-adrs` | [API design](plugins/vg-web-toolkit/skills/api-and-interface-design/LICENSE), [Planning](plugins/vg-web-toolkit/skills/planning-and-task-breakdown/LICENSE), [Documentation](plugins/vg-web-toolkit/skills/documentation-and-adrs/LICENSE), all MIT |
| Shinsuke Kagawa | `testing` | [MIT](plugins/vg-web-toolkit/skills/testing/LICENSE) |
| OpenAI | `security-best-practices` | [Apache-2.0](plugins/vg-web-toolkit/skills/security-best-practices/LICENSE.txt) |
| Addy Osmani | `accessibility`, `seo`, `performance` 2.0 | [Accessibility](plugins/vg-web-toolkit/skills/accessibility/LICENSE), [SEO](plugins/vg-web-toolkit/skills/seo/LICENSE), [Performance](plugins/vg-web-toolkit/skills/performance/LICENSE), all MIT |

## Vercel React Best Practices

[Vercel's upstream catalog](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/README.md#license) and the upstream skill frontmatter declare MIT. The snapshot has no separate copyright line or license file for this skill. The bundled notice reproduces the standard MIT grant and disclaimer and preserves the original attribution without assigning an unverified copyright date or holder. The actual bundled rule snapshot was verified against the [original marketplace snapshot](https://github.com/vitaliygalata1986/uptime-marketplace/tree/32a4645e466f6a5c68603843c328566dafaf1c1d/plugins/uptime-toolkit/skills/vercel-react-best-practices). The Vercel repository reference documents the origin and declared terms. [SPDX MIT text](https://spdx.org/licenses/MIT.html)

## Figma

The VG implementation is original guidance written from Figma's developer documentation. The reviewed Figma source did not provide a clear redistribution grant for the official design-to-code skill. Figma offers the original separately through its own distribution. [Official skill](https://skills.sh/figma/mcp-server-guide/figma-design-to-code) · [Figma plugin setup for Codex](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/#codex)
