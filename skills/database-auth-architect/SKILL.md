---
name: database-auth-architect
description: >-
  Designs data models, safe zero-downtime migrations, indexes, query plans,
  and authentication/authorization architectures across PostgreSQL, Supabase
  (RLS), Firebase (Firestore Security Rules & Auth), Prisma, and Drizzle ORM.
  Use when designing schemas, writing SQL/ORM migrations, debugging N+1 or slow
  queries, setting up multi-tenant isolation, Row-Level Security (RLS), JWT/session
  auth, OAuth, or RBAC/ABAC permissions. Do not use for general REST endpoint
  scaffolding (use backend-api-craft) or full-app security audits (use
  security-perf-audit).
---

# Database & Auth Architect

Design schemas that enforce data integrity at the database layer, migrate
safely without locking production traffic, and make authorization impossible to
bypass by accident.

## Core Data Modeling Invariants

1. **Enforce integrity in the database, not only in app code**: Use `NOT NULL`,
   foreign keys, `UNIQUE` constraints, and `CHECK` constraints for invariants
   (e.g., `amount_cents >= 0`, valid status enums).
2. **Use exact types**:
   - Money -> integer minor units (`bigint` cents) or `numeric(12,2)`, never `float`/`double`.
   - Timestamps -> `timestamptz` (UTC always), never naive `timestamp`.
   - IDs -> `uuid` (UUIDv7 preferred for B-tree locality) or `bigint generated always as identity`; expose opaque public IDs if enumeration matters.
3. **Index for access patterns**: Add indexes on foreign keys, composite
   filter+sort columns (equality columns first, range/sort column last), and
   partial indexes (`WHERE deleted_at IS NULL`) for hot subsets.
4. **Never trust client identity**: Derive `user_id` and `tenant_id` from
   verified server sessions, signed JWTs, or database RLS (`auth.uid()`), never
   from request body/query params.

## Workflow

### Phase 1: Schema & Query Design
1. Map entities, cardinality, ownership (`tenant_id` / `user_id`), and hot read
   vs write paths.
2. Choose relational (PostgreSQL via Prisma/Drizzle/SQL) when joins, ACID
   transactions, reporting, or strict relational integrity dominate; choose
   Firestore when realtime document sync and offline client SDKs are primary.
3. Consult [Postgres Migrations & Indexing](./references/postgres-migrations-and-indexing.md)
   for zero-downtime expand-and-contract migrations, connection pooling, Prisma
   vs Drizzle gotchas, and N+1 elimination.

### Phase 2: Auth & Multi-Tenant Authorization
1. Define the trust model:
   - **Cookie sessions (HTTP-only, Secure, SameSite=Lax)** for browser web apps.
   - **Short-lived JWTs + rotating refresh tokens** for mobile/third-party APIs.
   - **Supabase RLS / Firestore Rules** whenever clients talk directly to the
     database.
2. Consult [Auth, RLS & RBAC Patterns](./references/auth-rls-and-rbac-patterns.md)
   for RLS performance traps, Firestore rules testing, password hashing, and
   multi-tenant RBAC patterns.
3. Enforce **deny-by-default**: every table/collection starts inaccessible until
   an explicit policy grants minimum required access.

### Phase 3: Safe Migration & Verification
1. Inspect the generated SQL migration before applying—never run blind
   `db push` against production.
2. Ensure destructive changes (dropping/renaming columns, adding `NOT NULL` on
   populated tables, changing types) follow expand -> backfill -> switch ->
   contract across separate deploys.
3. Test migrations against realistic data volumes and verify index usage with
   `EXPLAIN (ANALYZE, BUFFERS)`.

## Verification Checklist
Before finishing any schema, migration, or auth change, verify:
- [ ] Every foreign key used in joins/deletes has an explicit index (Postgres
      does NOT auto-index FK columns).
- [ ] Migrations are forward-safe and have a rollback or non-breaking fallback
      plan; no long `ACCESS EXCLUSIVE` locks on large tables.
- [ ] RLS is enabled AND forced where appropriate on every Supabase public-schema
      table; policies tested as anon, authenticated owner, and cross-tenant user.
- [ ] Firestore rules deny reads/writes by default and validate both `auth` and
      immutable/privileged fields (e.g., `role`, `plan`, `ownerId`).
- [ ] Connection pooling (PgBouncer / Supabase Transaction Pooler) is configured
      for serverless runtimes (Next.js / Edge / Cloud Run).
