# Antigravity Skills (`ArturoFY/antigravity-skills`)

Colección personal de **16 skills** para [Antigravity](https://antigravity.google) divididas en tres suites: **Ingeniería de Software**, **Investigación y Tesis Cuantitativa en Ingeniería**, y **Diseño de Interiores CAD/3D (SketchUp + AutoCAD + Render IA)**.

Cada skill sigue el patrón de **progressive disclosure** (`SKILL.md` conciso + `references/` y `scripts/` ejecutables bajo demanda).

## 1. Suite de Ingeniería de Software (10 skills)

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

## 2. Suite de Investigación y Tesis en Ingeniería (5 skills)

| Skill | Propósito | Referencias y scripts incluidos |
| :--- | :--- | :--- |
| [`thesis-architect`](./skills/thesis-architect/SKILL.md) | Plan de Tesis y Tesis Cuantitativa (Reglamento 2024): título ≤20 palabras, Cap. I–V, Matriz de Consistencia y Operacionalización | `quantitative-thesis-structure-2024.md`, `consistency-and-operationalization-matrices.md` |
| [`literature-review-synthesizer`](./skills/literature-review-synthesizer/SKILL.md) | Marco Teórico (antecedentes int./nac., bases teóricas, marco conceptual), PRISMA ligero y verificación real de DOIs | `prisma-and-synthesis-matrix.md`, `scripts/verify_doi.py` |
| [`citation-format-master`](./skills/citation-format-master/SKILL.md) | Formateo y auditoría de citas, referencias, tablas y figuras en **APA 7ª ed.** e **IEEE** (+ ISO 690 / Vancouver, Word y LaTeX/BibTeX) | `apa7-ieee-format-guide.md`, `scripts/audit_citations.py` |
| [`similarity-originality-auditor`](./skills/similarity-originality-auditor/SKILL.md) | Pre-auditoría de similitud textual (n-gramas + fragmentos exactos) contra fuentes locales y parafraseo académico legítimo | `paraphrasing-and-ethics.md`, `scripts/check_similarity.py` |
| [`thesis-data-results-defense`](./skills/thesis-data-results-defense/SKILL.md) | Cap. V Resultados, validez/confiabilidad (Cronbach/KR-20/Aiken), normalidad y pruebas estadísticas, Discusión, Conclusiones y sustentación | `statistical-tests-and-reliability.md`, `discussion-conclusions-and-defense.md` |

## 3. Suite de Diseño de Interiores CAD / 3D (1 skill)

| Skill | Propósito | Referencias incluidas |
| :--- | :--- | :--- |
| [`interior-cad-pipeline`](./skills/interior-cad-pipeline/SKILL.md) | Flujo completo de interiorismo: PDF de plano → 3D en **SketchUp 2025** → renders fotorrealistas con **Google Gemini** → planos 2D en **AutoCAD 2024** (usa [`interior-cad-mcp`](https://github.com/ArturoFY/interior-cad-mcp)) | `interior-ergonomics-and-cad-standards.md` |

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
