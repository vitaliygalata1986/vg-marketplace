---
name: documentation-and-adrs
description: Write or reconcile repository documentation such as READMEs, setup and run instructions, environment variable guides, examples, changelogs, and architecture decision records. Use when documentation is the deliverable or must accompany an authorized change.
license: MIT
metadata:
  author: Addy Osmani
---

# Documentation and ADRs

1. Identify the reader and what they need to accomplish. Locate the document that owns the information and follow the project's headings, tone, and location conventions.
2. Verify instructions against the current repository. Derive package manager, working directories, runtime versions, commands, and examples from configuration, manifests, scripts and actual entry points. Document environment variable names, purpose, requiredness, and safe example values.
3. Update linked or duplicated instructions only where the task requires consistency. Preserve important conditions, documented decisions, and uncertainty. Use an ADR for a decision with lasting trade-offs when the project keeps ADRs or the user requests one.
4. Check links and examples and run safe, relevant steps where possible. State what evidence came from the source and what was executed. For machine-readable REST contracts, use [OpenAPI](../openapi/SKILL.md).

- [README, changelog, and maintenance patterns](references/MAINTENANCE.md)
- [When and how to write an ADR](references/ADR.md)
