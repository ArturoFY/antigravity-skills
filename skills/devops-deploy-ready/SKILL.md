---
name: devops-deploy-ready
description: >-
  Containerizes applications and builds production-ready CI/CD and deployment
  pipelines: multi-stage slim Dockerfiles (non-root, layer-cached),
  docker-compose local stacks, GitHub Actions CI/CD (lint, typecheck, test,
  build, deploy), health/readiness probes, graceful shutdown, env/secret
  management, and pre-deploy release checklists for Node.js/Next.js,
  Python/FastAPI, and Go services. Use when writing Dockerfiles, docker-compose
  files, GitHub Actions workflows, or preparing an app for production deploy.
  Do not use for application feature coding or schema design.
---

# DevOps & Deploy Ready

Ship reproducible containers and automated CI/CD pipelines that fail fast in
PRs, start cleanly in production, shut down without dropping requests, and can
be rolled back in minutes.

## Non-Negotiable Production Defaults

1. **Multi-stage, minimal, non-root containers**: Never ship build toolchains,
   devDependencies, `.git`, or `.env` files into the final runtime image. Run as
   an unprivileged user (`USER app` / `USER node` / `nonroot`).
2. **Deterministic builds**: Always copy lockfiles first for layer caching and
   install with frozen lockfile flags (`pnpm install --frozen-lockfile`, `npm
   ci`, `uv sync --frozen`, `go mod download`).
3. **Health & graceful shutdown**: Every HTTP service exposes separate liveness
   (`/healthz`) and readiness (`/readyz`, checks DB/critical deps) endpoints and
   handles `SIGTERM`/`SIGINT` by draining in-flight requests and closing DB
   pools before exiting.
4. **Least-privilege CI/CD**: Pin GitHub Actions by SHA or major release tag,
   declare minimal `permissions:` per job, add `concurrency:` to cancel stale PR
   runs, and never echo secrets into logs.

## Workflow

### Phase 1: Containerization & Local Stack
1. Always pair a `Dockerfile` with a strict `.dockerignore` (exclude `.git`,
   `node_modules`, `.venv`, `.env*`, build artifacts, logs, tests if unused at
   runtime).
2. Consult [Dockerfile & Compose Patterns](./references/dockerfile-and-compose-patterns.md)
   for stack-specific multi-stage templates (Next.js standalone, Node/TS, Python
   `uv`/FastAPI, Go static binary) and `docker-compose.yml` healthchecks.
3. Verify the container locally: build it, run it with only `.env.example`-style
   runtime env vars, check `id` is non-root, and curl `/healthz` + `/readyz`.

### Phase 2: CI/CD Pipeline (GitHub Actions)
1. Consult [CI/CD & Production Readiness](./references/cicd-and-production-readiness.md)
   for workflow structure, caching, migration ordering, and rollback patterns.
2. Every PR pipeline runs fast checks in parallel:
   - `lint` + `format check` + `typecheck`
   - `unit / integration tests` (with ephemeral Postgres/Redis service
     containers when needed)
   - `build` (verifies app/Docker image compiles cleanly)
3. Deploy pipeline runs only on `main` (or version tags) after CI passes,
   separating **build once -> run migrations safely -> roll out immutable image
   -> smoke test `/readyz`**.

### Phase 3: Production Readiness Gate
Before declaring a service deploy-ready, check:
- Env validation fails fast at boot with clear error messages if a required var
  is missing.
- Database migrations are decoupled from multi-replica app startup (run as a
  pre-deploy job/step, never racing across 5 replicas simultaneously).
- Reverse proxy / platform settings match app timeouts (keep-alive timeout,
  trusted proxy headers `X-Forwarded-For` / `X-Forwarded-Proto`).

## Verification Checklist
Before finishing container or CI/CD work, verify:
- [ ] `.dockerignore` excludes `.git`, `.env*`, `node_modules`, `.venv`, and
      caches.
- [ ] `docker build` succeeds cleanly and final image runs as non-root
      (`docker run --rm --entrypoint id <image>`).
- [ ] Sending `SIGTERM` to the running container triggers clean shutdown within
      the grace window (exit code 0, not killed by `SIGKILL` after 10s).
- [ ] GitHub Actions YAML has explicit `permissions:`, `concurrency:`,
      dependency caching, and pinned base/runtime versions.
- [ ] Pre-deploy smoke test and rollback steps are documented in `README.md` or
      runbook.
