# Error Contracts, Validation, Pagination & Idempotency

## 1. Standardized Error Envelope (RFC 9457 Compatible)

Return one predictable JSON error shape across every endpoint:

```json
{
  "type": "https://api.example.com/errors/validation-failed",
  "title": "Validation Failed",
  "status": 422,
  "code": "VALIDATION_ERROR",
  "detail": "One or more request fields are invalid.",
  "requestId": "req_01J...",
  "errors": [
    { "field": "email", "message": "Must be a valid email address" }
  ]
}
```

### Status Code Discipline
- `400 Bad Request`: Malformed syntax/JSON or missing required header.
- `401 Unauthorized`: Missing, expired, or invalid credentials.
- `403 Forbidden`: Authenticated, but lacks permission for this resource/action.
- `404 Not Found`: Resource does not exist (also return `404` instead of `403` when hiding resource existence across tenants prevents enumeration).
- `409 Conflict`: Unique constraint violation, invalid state transition, or optimistic-lock mismatch.
- `422 Unprocessable Entity`: Well-formed JSON that fails schema/domain validation.
- `429 Too Many Requests`: Rate limit exceeded (include `Retry-After` header).
- `500 Internal Server Error`: Unexpected failure—log full stack internally, return generic message + `requestId` to client.

## 2. Cursor Pagination Contract

Prefer keyset/cursor pagination over `OFFSET` for growing tables:
- Query params: `?limit=25&cursor=<opaque_base64_token>`
- Enforce `1 <= limit <= 100` (clamp or reject above max).
- Query `limit + 1` rows ordered by deterministic tie-breaker (e.g., `(created_at DESC, id DESC)`).
- Response envelope:
```json
{
  "data": [],
  "page": {
    "nextCursor": "eyJjcmVhdGVkQXQiOi...",
    "hasMore": true
  }
}
```

## 3. Idempotency for Writes & Webhooks

Use idempotency for payments, order creation, job triggers, and external webhooks:
1. Accept `Idempotency-Key` header (or provider's unique `event.id` for webhooks).
2. Store `(scope, idempotency_key, request_hash, status, response_body, expires_at)` with a unique constraint.
3. On replay:
   - Same key + same payload hash -> return stored response without re-executing side effects.
   - Same key + different payload hash -> return `409 Conflict` / `422`.
   - Key currently in-flight -> return `409 Conflict` with retry hint.
4. Keep external side effects resilient using a transactional outbox when DB write + queue/email/webhook must stay consistent.
