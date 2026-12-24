# Antigravity Skills (`ArturoFY/antigravity-skills`)

Colección personal de **skills** para [Antigravity](https://antigravity.google) diseñadas para proyectos full-stack (TypeScript/React/Next.js/Vite), backends (Node.js, Python/FastAPI, Go), bases de datos/BaaS (PostgreSQL, Supabase, Firebase, Prisma/Drizzle), automatizaciones/CLIs, seguridad/performance y DevOps.

Cada skill sigue el patrón de **progressive disclosure** (`SKILL.md` conciso + documentación detallada bajo `references/` que solo se lee bajo demanda).

## Skills incluidas

| Skill | Propósito | Referencias incluidas |
| :--- | :--- | :--- |
| [`project-architect`](./skills/project-architect/SKILL.md) | Arquitectura, specs técnicas, ADRs, trade-offs de stack y bootstrap limpio de repos | `stack-selection-matrix.md`, `adr-and-spec-templates.md` |
| [`backend-api-craft`](./skills/backend-api-craft/SKILL.md) | APIs en capas (Node/TS, FastAPI, Go), validación en bordes, errores RFC 9457, idempotencia y observabilidad | `error-contracts-and-validation.md`, `observability-and-resilience.md` |
| [`database-auth-architect`](./skills/database-auth-architect/SKILL.md) | Modelado Postgres/Supabase/Firebase, Prisma/Drizzle, migraciones zero-downtime, índices, RLS y RBAC | `postgres-migrations-and-indexing.md`, `auth-rls-and-rbac-patterns.md` |
| [`automation-cli-builder`](./skills/automation-cli-builder/SKILL.md) | CLIs ergonómicas (`--dry-run`, `--json`, exit codes), bots, crons y scraping resiliente con checkpoints | `cli-ergonomics-and-exit-codes.md`, `scraping-and-pipeline-resilience.md` |
| [`security-perf-audit`](./skills/security-perf-audit/SKILL.md) | Auditoría de seguridad (OWASP, IDOR, secretos, headers) + performance (`EXPLAIN ANALYZE`, N+1, caching) | `security-audit-checklist.md`, `performance-profiling-playbook.md` |
| [`devops-deploy-ready`](./skills/devops-deploy-ready/SKILL.md) | Dockerfiles multi-stage (non-root), `docker-compose`, GitHub Actions CI/CD, healthchecks y graceful shutdown | `dockerfile-and-compose-patterns.md`, `cicd-and-production-readiness.md` |
| [`systematic-debugging`](./skills/systematic-debugging/SKILL.md) | Debugging por causa raíz, reproducción mínima, hipótesis verificables, `git bisect` y tests de regresión | `root-cause-patterns.md` |
| [`tdd-testing-qa`](./skills/tdd-testing-qa/SKILL.md) | TDD (Red-Green-Refactor), Vitest/pytest/Go test, Playwright E2E y gate de verificación antes de cerrar | `testing-pyramid-and-playwright.md` |
| [`git-pr-review-workflow`](./skills/git-pr-review-workflow/SKILL.md) | Conventional Commits, PRs claros, code review priorizado, resolución segura de conflictos, worktrees y releases | `pr-and-review-rubric.md` |
| [`react-nextjs-best-practices`](./skills/react-nextjs-best-practices/SKILL.md) | React 19 / Next.js App Router: RSC vs Client, eliminación de waterfalls, composición, caching y bundle size | `data-fetching-and-bundles.md` |

---

## Instalación y sincronización en tu PC

Antigravity descubre skills globales automáticamente desde `~/.gemini/config/skills/`.

### Windows (PowerShell)

```powershell
git clone https://github.com/ArturoFY/antigravity-skills.git
cd antigravity-skills
.\scripts\sync.ps1
```

Para actualizar en el futuro:

```powershell
.\scripts\sync.ps1 -Pull
```

### Linux / macOS

```bash
git clone https://github.com/ArturoFY/antigravity-skills.git
cd antigravity-skills
chmod +x scripts/sync.sh
./scripts/sync.sh          # copia las skills a ~/.gemini/config/skills
# o usa --link para symlinks (se actualizan al instante con git pull):
./scripts/sync.sh --link
```

Para instalar en un proyecto específico (`.agents/skills/`):

```bash
./scripts/sync.sh --target /ruta/a/tu/proyecto/.agents/skills
```

## Uso en Antigravity Remote

Estas skills se sincronizan también como custom skills en tu cuenta de Antigravity Remote. Si editas alguna skill aquí y quieres reflejar el cambio en Remote, pide al agente que actualice la skill desde este repositorio (o usa `update_skill` / `save_skill`).
