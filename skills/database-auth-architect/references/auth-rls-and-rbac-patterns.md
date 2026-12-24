# Auth, Supabase RLS, Firestore Rules & RBAC Patterns

## 1. Session & Token Security Defaults

- **Passwords**: Hash with Argon2id (preferred) or bcrypt (`cost >= 12`). Never MD5/SHA-256.
- **Browser Auth**: Prefer `HttpOnly; Secure; SameSite=Lax; Path=/` cookies over storing access tokens in `localStorage` (mitigates XSS token theft).
- **JWTs**: Always verify signature, `exp`, `iss`, `aud`, and allowed `alg` allowlist (never trust `alg: none`). Keep access tokens short-lived (5–15 min) and rotate refresh tokens with reuse detection.
- **OAuth**: Enforce PKCE + `state` parameter verification; never auto-link an unverified OAuth email to an existing password account without confirmation.

## 2. Supabase Row-Level Security (RLS) Best Practices

1. Enable RLS on **every** table exposed in the `public` schema:
   ```sql
   ALTER TABLE projects ENABLE ROW LEVEL SECURITY;
   ```
2. **Performance trap**: Wrap `auth.uid()` / `auth.jwt()` inside a scalar subquery so Postgres evaluates it once per statement (`initPlan`) instead of once per row:
   ```sql
   CREATE POLICY "members_read_projects" ON projects
   FOR SELECT TO authenticated
   USING (
     org_id IN (
       SELECT org_id FROM org_members
       WHERE user_id = (SELECT auth.uid())
     )
   );
   ```
3. **Index every column referenced in RLS predicates** (`user_id`, `org_id`, `tenant_id`).
4. Never use `service_role` key in client code or expose it in `NEXT_PUBLIC_*` / `VITE_*` variables.
5. Be careful with `SECURITY DEFINER` Postgres functions: always pin `SET search_path = ''` and validate caller identity inside the function.

## 3. Firebase Auth & Firestore Security Rules

- Start every ruleset with default deny (`allow read, write: if false;`).
- Validate **who** (`request.auth != null && request.auth.uid == resource.data.ownerId`) AND **what** (prevent client from modifying server-owned fields like `role`, `subscriptionTier`, `credits`):
  ```js
  allow update: if request.auth != null
    && request.auth.uid == resource.data.ownerId
    && !request.resource.data.diff(resource.data).affectedKeys()
        .hasAny(['role', 'plan', 'ownerId']);
  ```
- Keep admin/role claims in Firebase Auth Custom Claims (or server-only collections) and propagate changes only via Admin SDK.
- Always test rules with the Firebase Emulator Suite (`@firebase/rules-unit-testing`).

## 4. Multi-Tenant RBAC Model

For SaaS apps with organizations/workspaces:
- Tables: `users`, `organizations`, `memberships (org_id, user_id, role)`, and every tenant resource carries a non-null `org_id`.
- Scope **every** repository query by `(org_id, id)` so even a guessed resource UUID from another org returns `404`.
- Resolve permissions from a central policy map (`role -> Set<Permission>`) rather than scattering `if (user.role === 'admin' || user.role === 'owner')` across handlers.
