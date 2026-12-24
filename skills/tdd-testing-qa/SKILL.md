---
name: tdd-testing-qa
description: >-
  Guides test-driven development (TDD), test architecture, Playwright E2E
  automation, and strict verification-before-completion across TypeScript
  (Vitest/Jest/Playwright), Python (pytest), and Go (go test). Enforces
  behavior-focused tests, minimal mocking, deterministic fixtures, and real
  command execution before claiming work is done. Use when writing unit,
  integration, or E2E tests, practicing red-green-refactor TDD, setting up a
  test suite, or verifying a feature/fix before completion.
---

# TDD, Testing & Verification QA

Write tests that prove **real user and contract behavior** rather than
mirroring implementation details, and never claim a task is complete without
fresh verification output.

## Core Principles

1. **Red -> Green -> Refactor**:
   - **Red**: Write a failing test describing the desired behavior; run it and
     confirm it fails for the *expected* reason.
   - **Green**: Write the minimal production code to make the test pass.
   - **Refactor**: Clean up duplication/clarity while keeping all tests green.
2. **Test behavior, not internals**: Assert observable outputs (return values,
   HTTP status + JSON body, DB state, rendered DOM accessible roles). Avoid
   asserting private helper call counts or internal state shape.
3. **Mock only true external boundaries**: Prefer real in-memory/ephemeral DBs
   and real domain logic over mocking every repository. Mock third-party HTTP
   APIs (Stripe, LLMs, OAuth), clocks, and randomness at the boundary.
4. **Verification before completion (non-negotiable)**: Never say "tests pass"
   or "fixed" from memory or assumptions. Run the exact test, lint, typecheck,
   and build commands *after the last edit* and read the exit code and summary.

## Choosing the Right Test Layer

Consult [Testing Pyramid & Playwright Patterns](./references/testing-pyramid-and-playwright.md)
for concrete setups across Vitest, pytest, Go, and Playwright.

| Layer | What to Test | Speed |
| :--- | :--- | :--- |
| **Unit** | Pure domain logic, parsers, validators, pricing/state machines, edge cases | <50ms |
| **Integration** | API routes + service + real DB (test container / local Postgres / SQLite), auth & RLS boundaries | 100ms–2s |
| **E2E (Playwright)** | Critical user journeys only (auth, checkout, core CRUD flow) against running app | 2–15s |

## High-Signal Test Cases to Always Include

For any new feature or endpoint, cover:
- **Happy path** with realistic data.
- **Boundary & invalid inputs** (empty strings, negative/zero numbers, max
  lengths, malformed JSON, missing required fields).
- **Authorization & tenant isolation** (unauthenticated `401`, wrong role `403`,
  cross-tenant resource access `403`/`404`).
- **Idempotency & conflict paths** (duplicate submit, unique constraint `409`,
  stale state).
- **External failure handling** (timeout / `503` from mocked upstream dependency).

## Anti-Patterns to Block
- Tests that always pass even if production code is broken (tautological mocks
  returning what the assertion checks).
- Brittle UI selectors (`.css-1x9abc`, `div > div:nth-child(3)`) instead of
  accessible locators (`getByRole`, `getByLabel`, `getByText`, `getByTestId`).
- Hardcoded `sleep(3000)` in E2E tests instead of auto-waiting assertions.
- Skipping or deleting failing tests to make CI green.

## Verification Checklist
Before finishing any implementation or test task, verify:
- [ ] Every newly added test was observed failing before the fix/feature (or
      verified to catch a deliberately broken assertion).
- [ ] Test suite runs deterministically twice in a row with no flakes.
- [ ] Linter, typecheck, unit/integration tests, and build were executed *after
      the final edit* and exited with code 0.
- [ ] Report exact commands run and pass/fail counts to the user.
