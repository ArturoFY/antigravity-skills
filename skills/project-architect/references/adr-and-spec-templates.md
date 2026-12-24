# Technical Spec & ADR Templates

Keep specs and ADRs short enough to read in 2 minutes. Prefer tables and
bullet lists over long prose.

## 1. Lightweight Technical Spec (`docs/specs/<feature>.md`)

```markdown
# Spec: <Feature or Project Name>

## 1. Problem & Goal
- **Problem**: What user or system pain this solves.
- **Success criteria**: Measurable outcomes for v1.
- **Non-goals**: Explicitly deferred items.

## 2. Architecture & Data Flow
- Actors, services, and data stores involved.
- Short Mermaid diagram if >=3 components interact.

## 3. Data Model & Contracts
- Core entities, ownership, and key constraints (uniqueness, FKs, TTL).
- Public API endpoints or CLI commands with input/output shapes.

## 4. Edge Cases, Security & Failure Modes
- Auth/authorization boundary for every action.
- Idempotency, retries, rate limits, partial failures, and rollback plan.

## 5. Vertical Delivery Milestones
1. Slice 1 (Walking skeleton): end-to-end minimal flow + CI passing.
2. Slice 2: core business rules + error handling.
3. Slice 3: hardening, observability, and deploy readiness.
```

## 2. Architecture Decision Record (`docs/adr/0001-<slug>.md`)

```markdown
# ADR-0001: <Short Decision Title>

- **Status**: Proposed | Accepted | Superseded by ADR-XXXX
- **Date**: YYYY-MM-DD

## Context
What technical constraint or product requirement forces a decision right now?

## Decision
What we chose, stated clearly in 1–3 sentences.

## Alternatives Considered
- **Option A**: Pros / why rejected.
- **Option B**: Pros / why rejected.

## Consequences & Reversibility
- Positive outcomes and accepted trade-offs.
- Cost to reverse later (Low / Medium / High) and migration escape hatch.
```
