# Testing Pyramid, Fixtures & Playwright Patterns

## 1. Stack Defaults

- **TypeScript / Node / React**: `vitest` + `@testing-library/react` + `msw`
  (Mock Service Worker for external HTTP) + `playwright` for E2E.
- **Python / FastAPI**: `pytest` + `pytest-asyncio` + `httpx.AsyncClient`
  (`ASGITransport`) + `respx` for mocking outbound `httpx`.
- **Go**: stdlib `testing` with table-driven subtests (`t.Run`), `httptest`,
  and `testcontainers-go` (or isolated test DB schema per test).

## 2. Database Isolation Strategies (Fast & Flake-Free)

Pick one consistent strategy per repo:
1. **Per-test transaction rollback**: Wrap each test in a SQL transaction and
   `ROLLBACK` in teardown (ultra-fast; note it doesn't test `COMMIT` triggers).
2. **Truncate + factories**: `TRUNCATE ... RESTART IDENTITY CASCADE` between
   tests with clean builder/factory functions (`makeUser({ role: 'admin' })`).
3. **Per-worker schema/DB**: When running tests in parallel, give each worker
   its own Postgres schema or SQLite file so parallel tests never collide.

Never rely on static global seed rows that multiple tests mutate.

## 3. Playwright E2E Guardrails

- **Locator priority**: `getByRole` > `getByLabel` > `getByPlaceholder` >
  `getByText` > `getByTestId`. Never use XPath or brittle CSS chains.
- **Auto-waiting**: Always use web-first assertions (`await expect(locator).toBeVisible()`)
  instead of `page.waitForTimeout(...)`.
- **Auth reuse**: Log in once in a `setup` project and save `storageState` to
  avoid repeating login UI in every E2E test.
- **Debuggability on CI**: Configure `trace: 'on-first-retry'`, `screenshot: 'only-on-failure'`,
  and `retries: process.env.CI ? 2 : 0`.

## 4. Verification-Before-Completion Gate

Before writing a final summary claiming success:
1. Run the specific test file(s) changed.
2. Run the full suite (or affected package suite in a monorepo).
3. Run static checks (`tsc --noEmit` / `ruff check` / `go vet`).
4. If any check could not be run (e.g., missing credentials or external DB),
   state that explicitly instead of implying it passed.
