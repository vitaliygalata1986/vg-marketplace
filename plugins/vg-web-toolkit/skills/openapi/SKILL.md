---
name: openapi
description: Create, update, and verify an OpenAPI contract for REST APIs, including JavaScript, TypeScript, Node.js and Next.js. Use when documenting endpoints, changing an existing contract, or checking its agreement with implementation.
---

# Maintain an OpenAPI Contract

## Find the source of truth

Read the applicable project guides, API routes, public types, validation schemas, configuration and build scripts. Determine whether the canonical contract is written by hand, generated from code, or used to generate code. Keep the project's OpenAPI dialect and toolchain unless a migration was requested. For a new contract, choose an OpenAPI version supported by its consumers, validators and generators.

Use the framework and router actually installed. In Next.js, distinguish App Router HTTP Route Handlers from Pages Router API routes. Trace any base paths, rewrites and shared guards that change what clients can call. Follow the equivalent router and middleware chain in Node.js servers using other frameworks or native HTTP.

## Match the public wire format

- Compare method and path pairs with exposed routes. Use stable, unique operation IDs where clients are generated. Mark templated path parameters as required.
- Record actual query, header, path and cookie parameters, including limits, defaults and serialization. Describe request bodies under their actual media types. Use the project's pagination and filter conventions.
- Match response status, headers, payloads and media types from handlers and shared middleware. Cover validation, authorization and rate-limit responses where applicable. Represent empty responses without content and describe file responses using the selected OpenAPI dialect.
- Define security schemes for actual credentials and use operation-level overrides for different access rules. Describe public payloads as serialized and avoid internal models or genuine credentials in examples.
- Use the schema semantics of the selected specification version. Check required versus nullable, references, enums and compatibility with existing clients.

## Synchronize and verify

Edit the canonical source, then run the documented generator from its expected directory when generation is part of the project. Use installed tooling and review generated client or documentation changes when they are committed. Add or update Swagger UI only if the task calls for it.

Run the project's validator or linter if available. Check local references and compare changed method/path pairs and representative requests and responses with the actual handlers or authorized tests. Check existing consumers for breaking changes to status codes, required fields or serialization. Report the artifact paths, generation and validation results, and any unverified behavior.

- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)
- [Next.js Route Handlers](https://nextjs.org/docs/app/getting-started/route-handlers)
