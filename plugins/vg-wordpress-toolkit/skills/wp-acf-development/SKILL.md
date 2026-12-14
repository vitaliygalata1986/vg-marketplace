---
name: wp-acf-development
description: "Use for Advanced Custom Fields groups, Local JSON, ACF PHP registration, field rendering and ACF PRO features in WordPress. Skip projects without ACF unless its integration is explicitly requested. Never assume PRO."
---

# Model and render editable ACF content

1. Inspect plugin headers, activation evidence, field exports, registered field types and templates. Distinguish a development copy from active Free or PRO. If unavailable, preserve native content and guard optional calls with `function_exists()`. Do not install ACF, copy paid code or bypass licensing.
2. Map each editable section to its object, editor, location rules, cardinality, return format and fallback. Conditions within a location group are AND, alternative groups are OR. Choose one owner for [Field Groups, Local JSON or PHP](references/field-groups.md). Preserve keys and review synchronization before changing stored content. Expose fields through REST only by explicit design.
3. Use [value shapes and rendering](references/rendering.md) for `get_field()`, Group and media. Prefer a retrieved value plus contextual escaping over `the_field()` where the output context matters. Preserve meaningful false, zero and empty values. Verify the object ID outside the main loop. For [Relationship and Post Object](references/relations.md) validate IDs, return type and visibility.
4. Only when PRO and the feature are confirmed, use [Repeater, Flexible Content and Gallery](references/complex.md), [Options Pages](references/options.md) or [ACF Blocks](references/sections.md). Keep an allowlist of layouts. Route unknown or empty rows to a safe fallback.
5. Test an editor creating and reordering content on a disposable site, then compare frontend output, translated labels, absent fields, protected relations, missing images and deactivated-plugin behavior. Never overwrite remote field groups automatically.

> Adapted by VG WordPress Toolkit on 2026-12-14. Selected references adapted. [Soczó Kristóf, Lonsdale201 and wp-agent-skills contributors](../../licenses/lonsdale.txt) · [Source revisions](../../sources.json)
