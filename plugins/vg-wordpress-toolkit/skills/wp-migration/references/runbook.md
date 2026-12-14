# Site transfer and recovery

## Before any transfer

Record site owner, approved targets, previous DNS values and TTL, URL mapping, TLS termination, redirects, PHP modules and server limits. Inventory database, themes, plugins, mu-plugins, drop-ins, uploads, hidden rewrite files, cron, queues and offloaded assets. Identify environment-specific config and secrets by name only.

Back up files and database consistently. Encrypt and restrict access to archives, store outside the web root and confirm checksums and restoration on an isolated target. For active stores agree on a write freeze, final synchronization, order reconciliation and a single active scheduler. Define who authorizes switching traffic and who can reverse it.

## Rehearsal

1. Disable outgoing email, payment gateways, webhooks, indexing and scheduled writes on the isolated copy. Map database credentials, prefix, salts policy and filesystem ownership to the destination. Account for hard-coded URLs and reverse proxy headers.
2. Restore a matched snapshot. Test URL mapping, media paths, serialized fields and multisite domain mappings. Verify through a private preview before requesting a DNS change.
3. Check certificate chain, redirects and mixed content. Confirm server rewrites (Apache or Nginx) before one authorized rewrite refresh if needed. Invalidate only relevant destination caches. Smoke-test representative routes, login, safe form delivery to a sink and image sizes.

## Cutover and rollback

No live switch without explicit approval. Reconcile final writes, then change the agreed routing and monitor error rates, checkout, logs and DNS propagation. Keep the source recoverable. On data divergence, TLS failure, broken authentication or the agreed error threshold, stop writes and reconcile new transactions before reverting traffic. Recover the matched files, database and environment configuration. Verify URLs and newly accepted orders again before re-enabling jobs. Never overwrite newer orders with an older dump.
