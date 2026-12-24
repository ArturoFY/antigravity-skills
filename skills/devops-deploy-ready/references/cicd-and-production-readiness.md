# CI/CD & Production Readiness Reference

## 1. GitHub Actions CI Skeleton

```yaml
name: CI
on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true

jobs:
  verify:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      # Setup runtime with built-in cache (pnpm / uv / go)
      # Run lint -> typecheck -> test -> build
```

### CI Hygiene Rules
- Always set `timeout-minutes` on every job (prevents hung builds burning quota).
- Separate fast checks (`lint` + `typecheck`) from slower integration/Docker builds.
- Use GitHub Environments (`staging`, `production`) with required reviewers and
  scoped secrets for deploy jobs.
- Tag deployed Docker images with immutable `git sha` (`app:${{ github.sha }}`),
  never deploy `:latest` blindly—rolling back then means re-pointing to the
  previous SHA tag.

## 2. Healthchecks & Graceful Shutdown

- **`GET /healthz` (Liveness)**: Returns `200 OK` immediately if process event
  loop is responsive. Do NOT query external services here (prevents cascading
  restarts during temporary DB blips).
- **`GET /readyz` (Readiness)**: Runs lightweight check (`SELECT 1` with 1–2s
  timeout) and returns `200` when ready or `503` while booting or draining.
- **Shutdown sequence on `SIGTERM`**:
  1. Mark `/readyz` as unhealthy (`503`) so load balancer stops routing new traffic.
  2. Stop accepting new connections and wait for in-flight requests to finish
     (e.g., 10–25s drain timeout, shorter than orchestrator's kill grace period).
  3. Flush telemetry/logs and close DB/Redis/queue pools.
  4. Exit `0`.

## 3. Pre-Deploy & Rollback Checklist

1. **Migrations first, backward-compatible**: Deploy expand migrations before
   new code; run migrations in a single one-off job/step, not inside container
   boot for multi-replica services.
2. **Smoke test post-deploy**: Verify `/readyz` returns `200`, check error rate
   and logs for 5 minutes after rollout.
3. **Rollback ready**: Because migrations are backward-compatible and images are
   tagged by commit SHA, rollback is a single redeploy of the previous image tag.
