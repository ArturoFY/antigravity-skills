# High-Frequency Root-Cause Patterns

Use this reference during Phase 2 when the cause is not immediately obvious
from the stack trace.

## 1. Async, Concurrency & Flaky Tests
- **Unawaited promise / fire-and-forget**: Mutation finishes after test exits or
  response returns; look for missing `await`, `forEach(async ...)`, or floating
  timers.
- **Race condition / stale response**: Two requests fire in parallel and the
  older one resolves second, overwriting newer UI or DB state. Fix with
  `AbortController`, request sequence IDs, or optimistic locking (`version`).
- **Shared test state**: Tests pass individually (`vitest run foo.test.ts`) but
  fail together due to shared DB rows, global singletons, mutated fixtures, or
  unrestored mocks (`vi.restoreAllMocks()`).

## 2. Environment, Build & Dependency Drift
- **Stale build artifacts**: Running compiled `dist/` or `.next/` that doesn't
  reflect recent source edits, or old Docker layers.
- **Env var mismatch**: Missing `.env`, trailing whitespace/CRLF in secrets,
  `NEXT_PUBLIC_*` baked at build time vs runtime env.
- **Silent type/JSON coercion**: `"false"` (truthy string) from env vars,
  `undefined` vs `null` in JSON/SQL, JS `Number` precision loss on 64-bit IDs.

## 3. Database & ORM Traps
- **Timezone & date boundaries**: Mixing local time with UTC (`timestamp` vs
  `timestamptz`), DST shifts, or `DATE()` truncation in different timezones.
- **Transaction visibility**: Background worker reads a row ID enqueued *before*
  the outer SQL transaction committed -> worker gets "not found".
- **RLS / Auth context**: Query works in SQL editor (superuser) but returns 0
  rows in app because RLS policy filters it out for the authenticated role.

## 4. Fast `git bisect` Recipe
When a bug is a regression with a known-good commit:
```bash
git bisect start
git bisect bad HEAD
git bisect good <known-good-sha>
git bisect run <deterministic-test-command>
git bisect reset
```
