# PR Template & Code Review Rubric

## 1. Concise PR Description Template

```markdown
## Summary
- What changed and why (link ticket/spec).

## Changes
- Key modules/endpoints/schemas touched.

## Verification
- [ ] `pnpm typecheck` / `ruff check` / `go test ./...`
- [ ] Automated tests added or updated (list key cases)
- [ ] Manual / UI verification (if applicable)

## Risk & Rollout
- New env vars or migrations required: None / <details>
- Rollback strategy: Revert PR / <details>
```

## 2. Code Review Priority Checklist

1. **Correctness & Edge Cases**:
   - Null/empty/zero/negative inputs, off-by-one pagination, timezone/UTC drift.
   - Error paths: are errors swallowed, leaked with stack traces, or leaving
     partial state behind?
   - Concurrency: double submits, race conditions, missing transactions.
2. **Security & Access Control**:
   - Auth + tenant/owner checks on every new route or Server Action.
   - Input validation at boundaries; no raw SQL interpolation or secret leaks.
3. **Database & Migrations**:
   - Backward-compatible with currently running app version?
   - New foreign keys and query filters indexed?
4. **Tests**:
   - Do tests actually assert behavior and fail if the new logic is broken?
   - Are unhappy paths (400/401/403/404/409) covered?
5. **Maintainability & Scope**:
   - Does the PR stay focused on one goal?
   - Are names, types, and abstractions clear without over-engineering?

## 3. Lockfile Conflict Rule

Never manually edit conflict markers inside `pnpm-lock.yaml`, `package-lock.json`,
`yarn.lock`, or `uv.lock`:
1. Resolve `package.json` / `pyproject.toml` cleanly first.
2. Run the package manager (`pnpm install` / `npm install` / `uv lock`) to
   regenerate a valid lockfile.
3. Verify tests and build pass with the regenerated lockfile.
