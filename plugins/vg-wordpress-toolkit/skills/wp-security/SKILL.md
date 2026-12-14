---
name: wp-security
description: "Use for defensive implementation or review of WordPress forms, capabilities, nonces, admin AJAX, REST, uploads and wp-config.php handling. Skip generic infrastructure reviews and unrelated web stacks."
---

# Protect WordPress request handlers

1. Map entry point, actor, object, operation and trust boundary. Check [capabilities](references/capabilities.md) for each privileged operation, including the actual object ID. Match multisite scope. A nonce protects request intent and cannot grant authorization. Use [nonce checks](references/nonces.md) for state-changing cookie-based UI requests.
2. For forms, handle only intended actions and methods. In `admin-ajax.php` distinguish `wp_ajax_*` and deliberately public `wp_ajax_nopriv_*`. For REST require an appropriate `permission_callback`. Public handlers need limited data and abuse controls. Reject invalid input before mutation and return controlled errors.
3. Validate type, range, ownership and allowlisted choices. Unslash WordPress-slashed input once, sanitize for storage and escape late with `esc_html`, `esc_attr`, `esc_url` or a restricted `wp_kses` policy. Use WordPress APIs or prepared SQL with allowlisted identifiers. Apply the [upload checklist](references/uploads.md) and require permission on the parent object. Keep private media outside public paths or behind authorized delivery.
4. Review only necessary configuration signals. Never print salts, tokens, raw `wp-config.php`, user records or full logs. Keep credentials external to versioned code, disable public debug output and verify the provenance, maintenance and privileges of dependencies before recommending a change.
5. Check allowed and denied cases with controlled local fixtures. Verify that denied requests leave data unchanged. Report concrete remediation, observed behavior and remaining uncertainty. No live probing or real data changes.

> Adapted by VG WordPress Toolkit on 2026-12-14. Selected references adapted. [Rizvi](../../licenses/security.txt) · [Source revisions](../../sources.json)
