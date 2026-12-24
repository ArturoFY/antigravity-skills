---
name: project-architect
description: >-
  Architects new projects and major features before writing code: produces
  concise technical specs, Architecture Decision Records (ADRs), repository
  folder layouts, stack trade-offs, and clean project bootstraps for TypeScript
  (Next.js/Vite/Node), Python (FastAPI), Go, and automation/CLI codebases.
  Use when starting a new repository, scaffolding an app from scratch,
  redesigning system boundaries, evaluating stack or monorepo trade-offs, or
  planning a multi-component feature. Do not use for small single-file edits,
  routine bug fixes, or pure visual/UI styling tweaks.
---

# Project Architect

Turn vague product ideas or feature requests into a crisp, buildable technical
blueprint and clean repository skeleton before writing implementation code.

## Core Principles

1. **Right-size complexity**: Default to a modular monolith before splitting
   into microservices. Introduce queues, caches, or extra packages only when
   there is a concrete bottleneck or isolation boundary.
2. **Explicit boundaries first**: Define domain modules, data ownership, and
   external integrations before choosing libraries or folder names.
3. **Zero-mystery onboarding**: Every bootstrapped repo must have deterministic
   env config (`.env.example`), one-command dev/test/lint scripts, and strict
   type/format checks from commit one.
4. **Document the "why"**: Record irreversible choices (database, auth model,
   rendering strategy, monorepo vs polyrepo) in short ADRs so future sessions do
   not undo past decisions.

## Workflow

### Phase 1: Clarify Scope & Constraints
Before proposing architecture, confirm or surface assumptions for:
- **Core user flows & non-goals** (what is explicitly out of v1).
- **Data shape & consistency needs** (relational vs document, multi-tenant,
  realtime, file storage).
- **Runtime & deployment target** (serverless/edge vs long-running container,
  local CLI, cron/worker).
- **Scale & compliance bounds** (expected traffic, PII/payments, auth model).

If requirements are underspecified on a blocking decision (e.g., BaaS vs custom
API, SQL vs NoSQL), ask at most 2–3 focused questions with a clear recommended
default.

### Phase 2: Architecture Blueprint & ADRs
Select the stack and structure using
[Stack Selection Matrix](./references/stack-selection-matrix.md) and draft the
spec/ADRs from [ADR & Spec Templates](./references/adr-and-spec-templates.md).

Always produce:
1. **System context** (actors, external services, data stores, boundaries).
2. **Domain & module map** (feature-first or vertical-slice folders with strict
   dependency direction: `UI/Transport -> Application/UseCases -> Domain <- Infra`).
3. **Data & API contract sketch** (key entities, primary endpoints/events, auth
   boundaries).
4. **Key ADRs** (3–5 bullets each: Context, Decision, Trade-offs, Reversibility).
5. **Milestone plan** (vertical slices that deliver working software end-to-end,
   never "build all DB, then all API, then all UI").

### Phase 3: Clean Repository Bootstrap
When scaffolding a new repo, wire these invariants immediately:
- **Strict config validation** at startup (Zod / Pydantic Settings / Go struct
  tags) failing fast on missing required env vars; never scatter `process.env`
  or `os.getenv` across business logic.
- **Deterministic tooling**: lockfile committed, pinned runtime version
  (`.nvmrc` / `.python-version` / `go.mod`), formatter + linter + typecheck
  configured (`biome` or `eslint+prettier`, `ruff+pyright`, `golangci-lint`).
- **Standard files**: `.gitignore`, `.env.example`, `README.md` (with 3-step
  local run instructions), and `AGENTS.md` / `GEMINI.md` capturing project-specific
  conventions and commands.
- **Feature-oriented layout**: group by domain/feature rather than dumping
  everything into giant `utils/`, `helpers/`, or `controllers/` folders.

## Anti-Patterns to Block
- Premature microservices or event buses for a single-team v1 app.
- Shared mutable database access across unrelated services without a clear owner.
- Mixing transport concerns (HTTP status codes, React state, CLI flags) inside
  core domain functions.
- Leaving `TODO` env vars undocumented or committing real secrets.
- Scaffolding boilerplate tests/files that do not compile or pass.

## Verification Checklist
Before finishing a bootstrap or architecture handoff, verify:
- [ ] Every ADR names the rejected alternative and why it was rejected.
- [ ] Module dependency direction has no circular imports.
- [ ] `.env.example` covers 100% of variables read by the config module.
- [ ] Typecheck, linter, and build commands succeed cleanly on the scaffolded
      repo (run them directly and confirm exit code 0).
- [ ] `README.md` accurately matches the actual scripts and directory tree.
