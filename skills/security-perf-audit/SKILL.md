---
name: security-perf-audit
description: >-
  Performs systematic security audits (OWASP Top 10, secrets/env leaks,
  IDOR/broken access control, SQLi/XSS/SSRF, auth/CORS/CSP headers, dependency
  CVEs) and performance audits (slow SQL queries via EXPLAIN ANALYZE, N+1
  loops, memory/event-loop blocking, bundle bloat, caching strategy) across
  TypeScript/Next.js/Node, Python/FastAPI, Go, Postgres, Supabase, and Firebase
  apps. Produces a prioritized P0–P3 report with file/line evidence and
  verified fixes. Use before production launches, during security/performance
  reviews, or when diagnosing latency, memory, or vulnerability issues.
---

# Security & Performance Audit

Audit codebases with evidence first—never guess bottlenecks or report generic
advice. Every finding must cite exact file paths, line numbers, concrete
exploitation or latency impact, and a minimal fix.

## Operating Rules

1. **Measure before optimizing**: Never micro-optimize cold code. Identify the
   dominant latency/memory/query contributor with real timings, `EXPLAIN
   (ANALYZE, BUFFERS)`, or profiler/bundle output before proposing rewrites.
2. **Prioritize by real exploitability & blast radius**:
   - `P0 (Critical)`: Exploitable data breach, auth bypass, RCE, hardcoded live
     secrets, missing RLS/IDOR exposing other tenants' data, or severe outage
     risk. Block release until fixed.
   - `P1 (High)`: High-impact vulnerability (SSRF, stored XSS, weak token
     validation, missing rate limits on auth) or major bottleneck (>500ms p95,
     N+1 scaling linearly with rows).
   - `P2 (Medium)`: Defense-in-depth gaps (headers, overly permissive CORS,
     missing indexes on growing tables, redundant renders/fetches).
   - `P3 (Low)`: Hardening polish, dead dependencies, minor caching tweaks.
3. **Verify every fix**: Pair each security fix with a negative regression test
   (proving the attack/cross-tenant access now fails) and each perf fix with a
   before/after measurement.

## Audit Workflow

### Phase 1: Reconnaissance & Attack Surface Map
Quickly inventory:
- Public vs authenticated entry points (routes, Server Actions, webhooks,
  RPCs, public storage buckets, RLS/Firestore rules).
- Client-exposed env vars (`NEXT_PUBLIC_*`, `VITE_*`) and secret handling.
- External sinks: SQL/ORM calls, shell execution, outbound HTTP (`fetch`/URLs
  from user input), file uploads, HTML rendering.
- Dependencies (`package.json`, `pyproject.toml`, `go.mod`).

### Phase 2: Security Audit Pass
Run through [Security Audit Checklist](./references/security-audit-checklist.md)
with targeted codebase searches (`rg`) and dependency audit commands
(`npm audit` / `pnpm audit` / `pip-audit` / `govulncheck` where available).
Focus first on the highest-frequency real bugs:
- Broken object-level authorization (**IDOR** / missing `tenant_id` or `user_id`
  scope in queries and Next.js Server Actions).
- Secret leaks in git history, client bundles, logs, or error responses.
- Injection (raw SQL string interpolation, `dangerouslySetInnerHTML`, unsafe
  `eval`/subprocess shell=True, SSRF via unvalidated redirect/URL fetch).
- Supabase tables missing RLS or Firestore rules missing field-level guards.

### Phase 3: Performance Audit Pass
Run through [Performance Profiling Playbook](./references/performance-profiling-playbook.md)
covering:
- **Database**: N+1 queries, missing indexes, unbounded `SELECT *` / `OFFSET`
  scans, sequential scans in `EXPLAIN (ANALYZE, BUFFERS)`.
- **Backend runtime**: Sync I/O on async event loops (Node/FastAPI),
  unbounded in-memory buffering of large files/streams, missing connection pool
  limits, redundant sequential `await`s that can run in parallel.
- **Frontend/Edge**: Oversized client bundles, accidental `'use client'` on
  heavy trees, request waterfalls, uncached static/reference fetches, missing
  image dimensions/optimization.

### Phase 4: Structured Report & Remediation
Deliver findings in a compact table sorted `P0 -> P3`:

| Sev | Category | Location | Impact / Evidence | Concrete Fix |
| :--- | :--- | :--- | :--- | :--- |

If the user asked to fix issues (not audit-only), patch `P0` and `P1` items
first, re-run tests/audits/benchmarks, and report before vs after evidence.

## Verification Checklist
Before completing an audit or remediation, verify:
- [ ] Every reported finding cites an exact file and line range (no
      speculative/generic filler).
- [ ] Secret scan checked tracked files and `.env*` gitignore rules without
      printing real secret values in output.
- [ ] Security fixes include a test proving unauthorized/malicious input is
      rejected.
- [ ] Performance fixes report concrete before/after metrics (query plan cost,
      query count, latency, or bundle KB).
