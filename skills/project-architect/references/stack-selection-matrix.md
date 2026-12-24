# Stack Selection Matrix & Repo Layouts

Use this reference when evaluating stack choices or choosing a repository
structure for a new project.

## 1. Choosing the Stack

| Project Shape | Recommended Default | When to Switch |
| :--- | :--- | :--- |
| Full-stack SaaS / SEO + Dashboard | Next.js (App Router, TS) + Postgres + Drizzle/Prisma | Switch to Vite + React SPA + separate API when backend is Python/Go or heavy long-running jobs dominate |
| Fast MVP with Auth + Realtime + Storage | Vite/Next.js + Supabase (Postgres + RLS) or Firebase | Switch to custom API when complex server-side orchestration, third-party webhooks, or strict domain isolation are needed |
| High-throughput / Concurrent Backend or CLI | Go (`net/http` / `chi`, `sqlc` or `pgx`) | Switch to Node/TS when sharing Zod schemas/types with a TS frontend matters more than raw concurrency |
| Data, AI/LLM, ML, or Scraping Backend | Python 3.12+ (`uv`, FastAPI, Pydantic v2, `httpx`) | Pair with worker queue (Redis/ARQ or Cloud Tasks) for long jobs >30s |
| Automation / Internal CLI | TypeScript (`tsx`/Node 22 + `commander`/`citty`) or Python (`uv` + `typer`) | Use Go when distributing a single zero-dependency binary |

## 2. Monorepo vs Polyrepo

- **Single repo (no workspace tool)** when there is 1 deployable app (e.g., Next.js full-stack or single FastAPI service).
- **Monorepo (`pnpm` workspaces + Turborepo)** when 2+ TypeScript packages share types/schemas/UI (e.g., `apps/web`, `apps/api`, `packages/shared`).
- **Simple multi-dir repo** (`frontend/`, `backend/`, `infra/`) when frontend is TS and backend is Python/Go—avoid forcing JS monorepo build tools onto Python/Go unless necessary.
- **Polyrepo** only when independent release lifecycles, strict repo permissions, or separate teams require it.

## 3. Canonical Folder Layouts

### TypeScript Backend / Modular Monolith
```text
src/
├── config/          # Validated env schema (single source of truth)
├── modules/
│   └── <domain>/    # Feature vertical slice
│       ├── routes.ts       # HTTP/transport adapter
│       ├── service.ts      # Use cases & orchestration
│       ├── repository.ts   # Persistence queries
│       ├── schema.ts       # Zod input/output contracts
│       └── *.test.ts       # Co-located tests
├── shared/          # Cross-cutting primitives (errors, logger, db client)
└── index.ts         # Composition root & graceful shutdown
```

### Python FastAPI Service (`uv`)
```text
app/
├── core/            # settings.py (pydantic-settings), logging, errors
├── db/              # session, base models, migrations/ (alembic)
├── domains/
│   └── <domain>/    # router.py, schemas.py, service.py, repo.py
└── main.py          # App factory + lifespan hook
tests/               # Mirrors domains/ with pytest fixtures
pyproject.toml       # uv, ruff, pyright, pytest config
```

### Go Service / CLI
```text
cmd/<app>/main.go    # Composition root, wiring, signal handling
internal/
├── config/          # Env parsing & validation
├── <domain>/        # handler.go, service.go, store.go, types.go
└── platform/        # db, logger, httpserver, middleware
migrations/          # Versioned SQL migrations
```

## 4. Mandatory First-Commit Hygiene

- Pin versions: `.nvmrc` / `packageManager` field, `.python-version` + `uv.lock`, or `go.mod`.
- Add `Makefile` or `package.json` scripts with uniform names: `dev`, `build`, `lint`, `typecheck`, `test`.
- Add a minimal `AGENTS.md` at the repo root listing architecture rules, test commands, and forbidden patterns.
