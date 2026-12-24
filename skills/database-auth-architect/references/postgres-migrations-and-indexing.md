# PostgreSQL Migrations, Indexing & ORM Discipline

## 1. Zero-Downtime Migrations (Expand & Contract)

Avoid operations that acquire long `ACCESS EXCLUSIVE` locks on populated tables:
- **Adding a column**: Adding a nullable column or column with a non-volatile `DEFAULT` is fast in Postgres 11+.
- **Adding `NOT NULL` to existing column**:
  1. `ALTER TABLE t ADD CONSTRAINT c_not_null CHECK (col IS NOT NULL) NOT VALID;`
  2. Backfill `NULL` rows in small batches (e.g., 1,000–5,000 rows per transaction).
  3. `ALTER TABLE t VALIDATE CONSTRAINT c_not_null;` (uses `SHARE UPDATE EXCLUSIVE`, does not block reads/writes).
  4. Promote to `SET NOT NULL` and drop redundant check constraint.
- **Creating indexes**: Use `CREATE INDEX CONCURRENTLY` (runs outside a transaction block) on production tables.
- **Renaming or dropping columns**: Add new column -> dual-write -> backfill -> switch reads -> stop writing old -> drop old in a later deploy.
- Always set `SET lock_timeout = '3s';` and `SET statement_timeout = '30s';` in migration scripts so a blocked migration fails fast instead of queuing all app traffic.

## 2. Composite & Partial Indexing Rules

- **Left-prefix / ESR rule**: Order composite index columns as **E**quality -> **S**ort -> **R**ange (or Equality -> Range depending on selectivity).
- **Covering indexes**: Use `INCLUDE (col1, col2)` for frequent index-only scans.
- **Partial indexes**: Shrink index size dramatically on skewed flags:
  ```sql
  CREATE INDEX idx_jobs_pending ON jobs (run_at) WHERE status = 'pending';
  ```
- **JSONB**: Prefer `jsonb_path_ops` GIN index when querying with `@>` containment.

## 3. Prisma & Drizzle Operational Guardrails

- **N+1 prevention**: Never run queries inside `for`/`Promise.all(items.map(...))` loops. Use SQL `JOIN`, `WHERE id = ANY($1)` / `inArray`, or Drizzle relational queries / Prisma `include` with explicit `select`.
- **Transactions**: Keep DB transactions short; **never** make external HTTP calls (Stripe, LLMs, webhooks) inside an open SQL transaction.
- **Serverless pooling**:
  - Use a transaction pooler URL (`?pgbouncer=true` for Prisma, `prepare: false` for `postgres.js` with Drizzle) for runtime queries.
  - Use the **direct** (session) connection URL for running migrations.
- **Soft deletes**: If using `deleted_at`, remember standard `UNIQUE (email)` conflicts with soft-deleted rows—use a partial unique index `UNIQUE (email) WHERE deleted_at IS NULL`.
