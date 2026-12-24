---
name: backend-api-craft
description: >-
  Designs, builds, and refactors production-grade backend APIs and services in
  Node.js/TypeScript, Python/FastAPI, and Go. Enforces strict boundary
  validation (Zod/Pydantic/structs), layered service boundaries, standardized
  error contracts (RFC 9457 / typed errors), idempotency, pagination, rate
  limiting, and structured observability. Use when creating REST/RPC endpoints,
  webhooks, background workers, middlewares, or refactoring messy controllers.
  Do not use for database schema migrations or RLS policies (use
  database-auth-architect) or Docker/CI setup (use devops-deploy-ready).
---

# Backend API Craft

Build predictable, resilient backend services that validate all untrusted input
at the edge, fail with clean error contracts, and remain easy to debug under
load.

## Non-Negotiable Architecture Rules

1. **Thin transport layer**: Route handlers / controllers only parse inputs,
   invoke a domain/service method, and map results or typed errors to HTTP
   responses. Zero raw SQL or multi-step business logic inside route handlers.
2. **Validate every boundary**: Parse params, query strings, headers, request
   bodies, webhook payloads, and external API responses with schemas (Zod,
   Pydantic v2, or Go validator/decoders). Strip unknown fields on input; never
   pass raw request objects directly into ORM `create`/`update` calls.
3. **Explicit response DTOs**: Never serialize raw database models directly to
   clients (prevents leaking password hashes, internal flags, or PII).
4. **Centralized error mapping**: Throw/return typed domain errors
   (`NotFoundError`, `ConflictError`, `ValidationError`, `ForbiddenError`) and
   translate them in one global error handler using a consistent JSON envelope.
5. **Bounded everything**: Every list endpoint has pagination + max page size;
   every outbound HTTP/DB call has an explicit timeout; every retry uses bounded
   exponential backoff + jitter.

## Endpoint Design Procedure

1. **Define the contract first**:
   - Method + resource path (or RPC verb), status codes, request schema,
     response DTO, and auth/role requirement.
   - Consult [Error Contracts & Validation](./references/error-contracts-and-validation.md)
     for status code semantics, RFC 9457 problem JSON, cursor pagination, and
     idempotency keys.
2. **Implement layered flow**:
   - `Handler/Router`: decode + validate input -> extract `authContext` and
     `requestId` -> call `Service`.
   - `Service`: enforce business invariants, authorization checks, transaction
     boundaries, and external calls.
   - `Repository/Store`: execute parameterized queries, handle unique/FK
     constraint conflicts, return domain types.
3. **Wire resilience & observability**:
   - Consult [Observability & Resilience](./references/observability-and-resilience.md)
     for structured logging, correlation IDs, webhook signature verification,
     timeouts, and rate limiting.
4. **Write contract tests**:
   - Cover at least: happy path, validation failure (`400`/`422`),
     unauthenticated (`401`) / unauthorized (`403`), conflict/not-found
     (`404`/`409`), and idempotent replay for mutating or webhook endpoints.

## Stack-Specific Defaults

- **Node.js / TypeScript** (Hono, Fastify, Express, Next.js Route Handlers):
  - Validate with Zod; prefer `safeParse` or framework schema plugins.
  - Use `pino` for JSON structured logs with `reqId`; never `console.log` in
    request paths.
  - Propagate `AbortSignal` / `AbortSignal.timeout(ms)` to outbound `fetch`.
- **Python / FastAPI**:
  - Separate `CreateSchema` / `UpdateSchema` / `ResponseSchema` in Pydantic v2
    with `extra="forbid"` on write payloads.
  - Never block the `async` event loop with synchronous I/O (`requests`,
    blocking DB drivers, heavy CPU); use `httpx.AsyncClient`, async drivers, or
    `def` endpoints/threadpool offload.
  - Inject dependencies cleanly via `Depends()` for auth, DB session, and config.
- **Go**:
  - Always thread `ctx context.Context` through every handler, service, DB, and
    HTTP call; honor `ctx.Done()`.
  - Wrap errors with `%w` (`fmt.Errorf("create order: %w", err)`) and classify
    via `errors.Is` / `errors.As` at the HTTP boundary.
  - Always set `ReadHeaderTimeout`, `ReadTimeout`, `WriteTimeout`, and
    `IdleTimeout` on `http.Server` and `Timeout` on `http.Client`.

## Verification Checklist
Before marking an endpoint or service complete, verify:
- [ ] Malformed JSON, wrong types, and unexpected extra fields return a clean
      `400`/`422` without stack traces.
- [ ] Mutating endpoints (`POST`/`PUT`/`PATCH`/`DELETE`) enforce ownership or
      role checks inside the service layer, not only by trusting client-sent
      `userId`.
- [ ] Outbound HTTP calls have explicit timeouts and never log secrets/tokens.
- [ ] List endpoints enforce a hard upper limit on `limit`/`pageSize`.
- [ ] Automated tests for happy path and error branches pass locally.
