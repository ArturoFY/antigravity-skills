---
name: systematic-debugging
description: >-
  Root-cause debugging workflow for software bugs, test failures, flaky
  behavior, crashes, race conditions, and unexpected regressions across
  TypeScript/Node/React, Python, Go, SQL, and Docker/CI environments. Enforces
  reproduction first, evidence-driven hypothesis testing, minimal root-cause
  fixes, and mandatory regression tests. Use whenever diagnosing a bug,
  stack trace, failing test, production incident, or flaky CI job. Do not use
  for greenfield feature design or general security/performance audits.
---

# Systematic Debugging

Never guess-and-patch. Find and prove the **root cause** with evidence before
editing production code, then lock in the fix with a regression test.

## Iron Rules

1. **No fix without root cause**: Do not edit code to "try something" until you
   can state *why* the failure happens at a specific file, line, and state
   transition.
2. **Reproduce before fixing**: Turn every bug report into a deterministic
   command, failing test, or minimal reproduction script. If it cannot be
   reproduced yet, gather logs/state until it can.
3. **One hypothesis at a time**: Form one falsifiable hypothesis, run the
   smallest diagnostic check (log, test, `git bisect`, query plan) to confirm
   or refute it, and record what changed.
4. **Stop after 3 failed hypotheses**: If 3 consecutive fix attempts fail, stop
   patching symptoms and re-examine architectural assumptions (lifecycle,
   caching, concurrency, environment mismatch, build artifacts).
5. **Fix the cause, not the symptom**: Avoid papering over bugs with arbitrary
   `setTimeout`, blanket `try/catch` swallowing errors, or `|| ""` fallbacks
   that hide corrupt upstream state.

## 4-Phase Debugging Protocol

### Phase 1: Observe & Reproduce
- Read the **full** error message, stack trace, exit code, and surrounding
  logs—never skim past the first frame or cause chain (`Caused by:`).
- Capture exact conditions: inputs, env vars, runtime version, DB state,
  branch/commit (`git status`, `git log -n 5`).
- Check if this is a **regression**: if it worked recently, use `git diff` or
  `git bisect` to isolate the introducing commit.

### Phase 2: Isolate & Trace Data Flow
- Narrow the boundary with binary search: is the bug in input/UI, transport/API,
  business logic, database query, or external service?
- Trace the bad value **backward** from the crash site to the exact point where
  invariant was first violated.
- Consult [Root-Cause Patterns](./references/root-cause-patterns.md) for common
  traps (async races, stale closures, timezone/encoding drift, env/build cache,
  DB transaction visibility).

### Phase 3: Hypothesize & Prove
- State explicitly: *"I expect X to fail because Y at `file:line`; if I inspect
  Z, I should see W."*
- Run the diagnostic check and confirm the prediction matches reality.
- Write a **failing regression test** that reproduces the exact bug before
  applying the fix.

### Phase 4: Minimal Fix & Verification
- Apply the smallest, cleanest fix at the root-cause site.
- Re-run the new regression test (must flip from FAIL -> PASS) AND the relevant
  existing test suite / typecheck / build.
- Remove temporary debug logs/breakpoints and inspect `git diff` to ensure zero
  collateral edits.

## Verification Checklist
Before declaring a bug fixed, verify:
- [ ] You can explain the root cause in 1–2 sentences citing exact file/lines.
- [ ] A regression test fails without the fix and passes with the fix.
- [ ] Full relevant test suite, linter, and typecheck pass with exit code 0.
- [ ] No temporary debug prints, commented-out assertions, or workarounds
      remain in `git diff`.
