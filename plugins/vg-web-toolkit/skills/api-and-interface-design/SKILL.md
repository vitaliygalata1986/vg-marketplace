---
name: api-and-interface-design
description: Design or evolve a REST API's public behavior. Use for resource boundaries, HTTP semantics, validation, error contracts, pagination, filtering, versioning, or compatibility with existing API clients.
license: MIT
metadata:
  author: Addy Osmani
---

# API and Interface Design

1. Read project guidance, existing endpoints, representative callers, and any contract. Record the resource, permitted operations, and invariants. Reuse the existing router, validation mechanism, public types, and API conventions.
2. Choose methods and responses based on the operation. Preserve safe reads, define replacement versus partial-update semantics, and distinguish an accepted job from a completed operation. Match meaningful status codes, headers, and bodies to the clients' needs. Define server-side validation, authorization, a consistent error format, and size limits on relevant inputs.
3. For collection APIs, define stable ordering, a bounded page size, and allowlisted filters and sort keys. Choose a cursor or offset based on the workload and compatibility requirements. Include the tie-breaker when a cursor follows a field with repeated values.
4. For mutations, specify concurrency, retry, and duplicate-request behavior when clients depend on it. Decide how omitted fields and explicit nulls differ. Keep breaking changes explicit, and plan the migration or deprecation of affected clients.
5. Verify the design with a small set of client examples and existing contract or integration tests. Use the [REST patterns](references/REST-PATTERNS.md) for errors, pagination, filtering, and durable idempotency. Use [OpenAPI](../openapi/SKILL.md) when changing the machine-readable contract.

[Microsoft RESTful web API design](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)
