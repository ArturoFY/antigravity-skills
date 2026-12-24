# Scraping, Bots & Batch Pipeline Resilience

## 1. Concurrency, Rate Limiting & Retries

- **Bounded concurrency**: Use a semaphore / worker pool (e.g., `asyncio.Semaphore(N)`, `p-limit`, or Go `errgroup.SetLimit(N)`). Never spawn unbounded `Promise.all(urls.map(fetch))`.
- **Per-host rate limiting**: Enforce minimum interval or token bucket per domain; add small random jitter so requests don't look like a synchronized burst.
- **Retry policy**:
  - Retry on timeouts, connection resets, `429`, `500`, `502`, `503`, `504`.
  - Honor `Retry-After` header whenever present.
  - Stop retrying immediately on `400`, `401`, `403`, `404` (record as permanent failure).
- **Explicit timeouts**: Separate connect timeout (e.g., 5s) and read timeout (e.g., 15–30s).

## 2. Checkpointing & Dead-Letter Pattern

For any batch >50 items, keep local state in **SQLite** (WAL mode) or append-only **JSONL**:
- **SQLite state table**: `items(id PRIMARY KEY, status, attempts, last_error, payload_json, updated_at)`
  - Lets you resume seamlessly, inspect failures with SQL, and re-run only `status = 'failed'`.
- **Dead-letter file** (`failures-<runId>.jsonl`): Each line stores `{ itemId, error, attempts, timestamp }` so one bad record never aborts a 10,000-item pipeline.

## 3. Extraction & Parsing Hygiene

- Validate every extracted record with Pydantic/Zod before writing to the sink; log schema drift warnings immediately when selectors return `null` on >X% of pages (early detection of site layout changes).
- Save raw HTML/JSON fixtures for 2–3 representative pages in `tests/fixtures/` so parser unit tests run offline in milliseconds without hitting live sites.
- Normalize encodings, whitespace, currency strings, and dates (to ISO-8601 UTC) in one dedicated transform step.

## 4. Bot & Cron Operational Safeguards

- **Overlap lock**: For cron jobs, wrap execution with `flock -n /tmp/<job>.lock` (or DB advisory lock) so a slow run never overlaps with the next scheduled tick.
- **Alert fatigue control**: Aggregate errors into one summary alert per run (or throttle repeated alerts) instead of spamming 500 Telegram/Discord messages inside a loop.
- **Message rate limits**: Queue outgoing bot messages through a rate-limited sender (Telegram ~30 msg/s global, 1 msg/s per chat; Discord respects `X-RateLimit-Remaining` buckets).
