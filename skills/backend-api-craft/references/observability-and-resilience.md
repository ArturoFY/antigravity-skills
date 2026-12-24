# Observability, Webhooks & Resilience Patterns

## 1. Structured Logging & Correlation

Every log line in production must be structured JSON containing:
- `timestamp`, `level`, `msg`
- `requestId` (read incoming `X-Request-Id` if safe/alphanumeric, else generate UUIDv7/ULID and echo it back in response headers)
- `method`, `route` (template like `/orders/:id`, not raw path with IDs), `status`, `durationMs`
- `userId` / `tenantId` (when authenticated)

**Never log**: `Authorization` headers, cookies, API keys, passwords, raw JWTs, credit card numbers, or full unredacted PII bodies. Configure redaction keys at logger initialization.

## 2. Outbound Calls, Timeouts & Retries

- **Always set timeouts**: e.g., connect 2–5s, total request 5–15s depending on SLA.
- **Retry only transient failures**: network errors, `408`, `429`, `502`, `503`, `504`. Never blindly retry non-idempotent `POST` without an idempotency key or `4xx` client errors.
- **Backoff**: exponential with full jitter (`sleep = random(0, min(cap, base * 2^attempt))`), max 3–5 attempts; honor `Retry-After` on `429`/`503`.
- **Circuit breaking / bulkheads**: bound concurrency to flaky third-party APIs so one slow dependency cannot exhaust worker pools or DB connections.

## 3. Webhook Ingestion Checklist

When receiving webhooks (Stripe, GitHub, Clerk, etc.):
1. Read the **raw request bytes** before JSON parsing to verify the HMAC/signature header using constant-time comparison (`crypto.timingSafeEqual` / `hmac.compare_digest`).
2. Reject stale timestamps (e.g., >5 minutes old) to block replay attacks.
3. Persist/deduplicate by provider `event_id` in a unique table before acting.
4. Acknowledge `2xx` fast (<2–5s); offload heavy processing to a background worker/queue.

## 4. Rate Limiting

Apply layered limits at the API gateway or middleware:
- Auth/sensitive endpoints (`/login`, `/reset-password`, `/otp`): strict per-IP + per-account limit.
- General authenticated API: token bucket / sliding window keyed by `userId` or `apiKeyId`.
- Always return `429` with `Retry-After` and standard `RateLimit-*` headers.
