# Multi-Stage Dockerfile & Compose Patterns

## 1. `.dockerignore` Baseline
```text
.git
.github
.env
.env.*
node_modules
.next
dist
.venv
__pycache__
*.pyc
coverage
*.log
```

## 2. Node.js / TypeScript / Next.js (Standalone)
- **Builder stage**: `node:22-slim`, enable `corepack`, copy `package.json` +
  `pnpm-lock.yaml`, run `pnpm install --frozen-lockfile`, copy source, run
  `pnpm build`.
- **Next.js**: set `output: "standalone"` in `next.config.*` and copy only
  `.next/standalone`, `.next/static`, and `public` into the runner stage.
- **Runner stage**: `node:22-slim`, set `NODE_ENV=production`, `USER node`,
  `CMD ["node", "server.js"]` (avoid `npm start` as PID 1 so `SIGTERM` reaches
  Node directly).

## 3. Python / FastAPI (`uv`)
- **Builder stage**: `ghcr.io/astral-sh/uv:python3.12-bookworm-slim`, set
  `UV_COMPILE_BYTECODE=1` and `UV_LINK_MODE=copy`, copy `pyproject.toml` +
  `uv.lock`, run `uv sync --frozen --no-dev --no-install-project`, copy app,
  run `uv sync --frozen --no-dev`.
- **Runner stage**: `python:3.12-slim-bookworm`, create non-root user
  (`useradd -r -u 10001 app`), copy `.venv` and `app/`, put `.venv/bin` on
  `PATH`, `USER app`.
- Run with `uvicorn app.main:app --host 0.0.0.0 --port 8000 --proxy-headers`
  (or gunicorn/uvicorn workers sized to CPU limits, never hardcoded huge counts).

## 4. Go Service
- **Builder stage**: `golang:1.24-alpine` (or version matching `go.mod`),
  `CGO_ENABLED=0`, copy `go.mod` + `go.sum`, `go mod download`, build with
  `-trimpath -ldflags="-s -w" -o /out/app ./cmd/app`.
- **Runner stage**: `gcr.io/distroless/static-debian12:nonroot`, copy
  `/out/app`, `USER nonroot:nonroot`, `ENTRYPOINT ["/app"]`.

## 5. `docker-compose.yml` Local Dev Stack Rules
- Pin service image tags (`postgres:16-alpine`, `redis:7-alpine`), never `:latest`.
- Add `healthcheck:` on DB/Redis and use `depends_on: { db: { condition: service_healthy } }`.
- Bind local-only ports to `127.0.0.1:5432:5432` so dev DBs aren't exposed on LAN.
- Use named volumes for DB persistence; keep secrets in `.env` (gitignored) with
  safe local defaults in `.env.example`.
