---
name: react-nextjs-best-practices
description: >-
  Engineering best practices for React 19, Next.js (App Router), and Vite React
  apps: Server vs Client Component boundaries, eliminating async data
  waterfalls, clean component composition, state management, bundle size
  optimization, caching/revalidation, and Server Action security. Use when
  building, refactoring, or optimizing React/Next.js components, routes, hooks,
  data fetching, or client performance. Do not use for pure visual/aesthetic
  redesign (use frontend-design or design-taste-frontend).
---

# React & Next.js Engineering Best Practices

Build fast, maintainable React and Next.js applications by keeping client
bundles lean, eliminating request waterfalls, pushing `'use client'` to the
leaves, and composing components cleanly instead of prop-drilling.

## Non-Negotiable Architecture Rules

1. **Eliminate waterfalls first (highest impact)**:
   - Start independent async fetches in parallel (`Promise.all` / `Promise.allSettled`)
     instead of sequential `await`s.
   - Wrap slow independent Server Component sections in `<Suspense fallback={...}>`
     so fast shell content streams immediately instead of blocking the whole page.
2. **Keep `'use client'` at the leaves**:
   - Default to Server Components in Next.js App Router. Only add `'use client'`
     to the smallest interactive leaf component (form, dropdown, chart), not a
     whole page or layout.
   - Pass Server Components as `children` into Client Component wrappers (modals,
     tabs, providers) so server-only subtrees stay out of the client bundle.
3. **Never leak secrets or bloat across the RSC boundary**:
   - Pass only minimal, serializable DTO fields from Server -> Client
     Components (never whole ORM records with tokens, hashes, or huge blobs).
   - Mark server-only modules with `import 'server-only'`.
4. **Minimize `useEffect` and derived state**:
   - Compute derived values directly during render (don't mirror props/state
     into another `useState` + `useEffect`).
   - Use event handlers for user-triggered actions; reserve `useEffect` strictly
     for synchronizing with external systems (subscriptions, DOM APIs, timers)
     with proper cleanup and `AbortController`.
5. **Compose instead of boolean prop explosion**:
   - Avoid components with 8+ boolean flags (`isCompact`, `showHeader`,
     `hasBorder`, `withFooter`). Use compound components, slots (`header`,
     `actions`), and explicit variants.

## Workflow

### Phase 1: Component & Data-Flow Design
- Decide for each route/section: **Server Component** (data fetching, auth
  reads, static markup) vs **Client Component** (interactive state, browser
  APIs, optimistic UI).
- Consult [Data Fetching, Caching & Bundles](./references/data-fetching-and-bundles.md)
  for parallel fetching, Server Actions, caching/revalidation, dynamic imports,
  and barrel-file pitfalls.

### Phase 2: State & Composition Hygiene
- Keep state as local as possible; lift only to the lowest common ancestor.
- Put URL-shareable state (filters, pagination, search, active tab) in search
  params (`useSearchParams` / `nuqs`), not ephemeral `useState`.
- Use server-state libraries (TanStack Query / SWR) for client-side caching,
  deduplication, and background revalidation instead of hand-rolled `useEffect`
  + `fetch` + `isLoading` boilerplate.
- Never define components inside another component's render body (destroys DOM
  state on every render).

### Phase 3: Server Actions & Forms (Next.js)
- Treat every `'use server'` function as a **public HTTP endpoint**: always
  re-verify authentication, authorization, and Zod input validation inside the
  action itself.
- Revalidate explicitly (`revalidateTag` / `revalidatePath`) after mutations and
  return typed `{ ok, data, error }` results instead of throwing raw exceptions
  for expected validation errors.

## Verification Checklist
Before finishing a React or Next.js feature/refactor, verify:
- [ ] No sequential independent `await`s in pages, layouts, or loaders.
- [ ] `'use client'` is only on interactive leaf components; no server secrets
      or oversized objects cross the RSC boundary.
- [ ] Every `'use server'` action checks auth, ownership/role, and Zod schema.
- [ ] Heavy client-only libraries (charts, rich text editors, PDF/maps) are
      loaded via `next/dynamic` or `React.lazy` with loading fallbacks.
- [ ] `typecheck`, `lint`, and production `build` succeed with zero warnings on
      hydration, hooks rules, or unused client bundles.
