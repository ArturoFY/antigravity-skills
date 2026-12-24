# React & Next.js Data Fetching, Caching & Bundle Patterns

## 1. Killing Request Waterfalls

```ts
// Bad: sequential waterfall (~2x latency)
const user = await getUser(id);
const projects = await getProjects(id);

// Good: parallel fetch
const [user, projects] = await Promise.all([
  getUser(id),
  getProjects(id),
]);
```

- Deduplicate repeated per-request reads (e.g., `getCurrentUser()`) with React's
  `cache()` so layouts and nested Server Components share one DB hit per render.
- Preload non-blocking sections by rendering sibling async Server Components
  inside independent `<Suspense>` boundaries.

## 2. Bundle Size & Tree-Shaking Discipline

- **Avoid barrel-file re-exports (`index.ts`) for large icon/component kits**
  when bundlers can't tree-shake them cleanly, or configure
  `optimizePackageImports` in `next.config.*`.
- **Dynamic imports for heavy client widgets**:
  ```tsx
  const HeavyChart = dynamic(() => import('./HeavyChart'), {
    ssr: false,
    loading: () => <ChartSkeleton />,
  });
  ```
- Keep date/utility dependencies slim (`date-fns` named imports or native
  `Intl.DateTimeFormat`, never `moment`).
- Defer non-critical third-party scripts (analytics, chat widgets) via
  `next/script` with `strategy="afterInteractive"` or `lazyOnload`.

## 3. Caching & Revalidation Hygiene (Next.js App Router)

- Be explicit about freshness:
  - User-specific / authenticated data -> uncached per-request (or keyed
    strictly by `userId`/`tenantId`, never shared across users).
  - Public/reference data -> explicit cache TTL + tag (`revalidateTag('posts')`)
    invalidated inside the mutating Server Action or route handler.
- Never call `redirect()` inside a `try/catch` block without re-throwing (Next.js
  implements `redirect()` by throwing a special internal error).

## 4. Rendering & Re-render Performance

- Stabilize list keys with immutable unique IDs—never array `index` for
  reorderable/filterable lists.
- Virtualize tables/lists with >100–200 complex rows (`@tanstack/react-virtual`).
- Use `useTransition` for non-urgent filter/search updates so typing stays
  responsive (protects INP).
- Avoid creating giant monolithic Context providers that hold fast-changing
  values alongside static actions; split state and dispatch contexts or use a
  scoped store (Zustand) with selectors.
