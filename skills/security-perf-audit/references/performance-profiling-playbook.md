# Performance Profiling Playbook

Always baseline before touching code, change one bottleneck at a time, and
re-measure.

## 1. Database & Query Bottlenecks (Usually #1 Win)

- **Find N+1 loops**: Search for ORM/DB calls inside `for`, `.map`, or resolvers. Replace with batched `IN`/`ANY($1)` queries, joins, or DataLoader.
- **Inspect query plans**: Run `EXPLAIN (ANALYZE, BUFFERS)` on top slow queries and look for:
  - `Seq Scan` on large tables (>10k rows) filtering on unindexed columns.
  - `Rows Removed by Filter` much larger than returned rows.
  - `Sort Method: external merge Disk` (missing index matching `ORDER BY`).
  - High `shared hit/read` buffer counts from fetching unused wide columns (`SELECT *` on tables with huge `jsonb`/`text` blobs).
- **Replace deep `OFFSET`**: `OFFSET 50000` scans and discards 50k rows—switch to cursor/keyset pagination.
- **Check connection pool saturation**: Watch wait times for DB connections; ensure external API calls never execute inside DB transactions.

## 2. Backend & Runtime Hotspots

- **Waterfall awaits**: Replace independent sequential `await a(); await b();` with `Promise.all([a(), b()])` / `asyncio.gather(...)` / Go `errgroup`.
- **Event loop blocking**:
  - Node.js: move heavy crypto/compression/parsing off hot loop or use async/worker threads; avoid catastrophic regex backtracking (ReDoS).
  - FastAPI: verify `async def` handlers do not invoke blocking sync drivers or `requests`.
- **Memory & streaming**: Stream large CSV/JSON/file uploads/downloads instead of loading full payloads into RAM (`fs.createReadStream`, `StreamingResponse`, `io.Copy`).
- **Payload size**: Enable gzip/brotli compression on responses >1KB and trim unused fields from API DTOs.

## 3. Caching Strategy (Apply Only Where Safe)

1. Prefer fixing slow queries before hiding them behind a cache.
2. Choose cache layer deliberately:
   - Static / public reads -> HTTP `Cache-Control` / CDN (`s-maxage`, `stale-while-revalidate`) + `ETag`.
   - Shared expensive computations / sessions / rate limits -> Redis with explicit TTL + jitter (prevents thundering herd).
   - Never cache tenant-private responses in shared caches without keying strictly by `tenantId`/`userId` (and never set `public` Cache-Control on authenticated responses).
3. Define invalidation clearly (TTL-based vs explicit write-through invalidation) before adding Redis.

## 4. Frontend & Bundle Performance (Next.js / Vite)

- Audit client bundle size (`next build` route sizes / `vite-bundle-visualizer`); dynamically import heavy charts, editors, and PDF libs.
- Keep data fetching parallel and server-side where possible; avoid `useEffect` fetch waterfalls.
- Guard Core Web Vitals: reserve explicit `width`/`height` for images/media (CLS), prioritize hero LCP asset, and paginate/virtualize lists >100 rows.
