---
name: typescript-best-practices
description: "Write or review TypeScript types, runtime validation boundaries, and strictness in a project that uses TypeScript. Apply to TypeScript-specific work in a mixed JavaScript and TypeScript codebase."
license: MIT
metadata:
  author: Lauren Tan
---

# TypeScript best practices

Inspect the installed TypeScript version, applicable tsconfig (including inherited options), workspace instructions and existing conventions. Match the check command used by the project. Keep new code compatible with existing strictness. For dedicated strictness work, identify migration impact before changing compiler options.

| Rule | Summary |
|------|---------|
| Discriminated unions | Model variants with a `kind` literal discriminant so impossible states can't be represented. No optional-field bags. |
| Branded types | Brand primitives with `& { readonly __brand: "X" }` so they can't be mixed up. Validate once at creation. |
| `unknown` over `any` | External data is `unknown`. `any` disables type checking everywhere it touches. |
| No `as` casts | Prefer inference and narrowing. Keep unavoidable assertions narrow and justify the runtime invariant. |
| Narrowing hierarchy | Discriminant switch > `in` operator > `typeof`/`instanceof` > user-defined type guard > `as`. |
| Type guards | Must verify the claim. A lying guard is worse than `as` because the bug hides behind a name that says it's safe. Name them `isX` or `hasX`. |
| Exhaustiveness | Inline `const _exhaustive: never = x;` in default arms so the compiler errors when a new variant is added. |
| `satisfies` over `as` | Validates the value without widening literal types. |
| Boundary validation | Validate where data crosses in; trust types inside. See the **boundary-discipline** principle skill. |
| Schema-derived types | Reach for `Pick`/`Omit`/`Parameters`/`ReturnType`/`Awaited`/`typeof` before declaring a new interface. |
| Object args | Pass objects, not positional, so argument order is self-documenting. Skip on hot paths (per-frame render, tokenizers, parsers). |

Read [the typing patterns](references/patterns.md) for examples relevant to the task.
