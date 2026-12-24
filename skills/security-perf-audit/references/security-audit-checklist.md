# Security Audit Checklist (High-Signal Checks)

## 1. Access Control & Auth (Most Common P0s)
- [ ] **IDOR / BOLA**: Every read/update/delete by `:id` verifies ownership or tenant membership (`WHERE id = $1 AND org_id = $2`).
- [ ] **Next.js Server Actions & API Routes**: Every `'use server'` action re-verifies auth + permissions (never rely solely on UI hiding or middleware alone).
- [ ] **Mass Assignment**: Request payloads are validated with strict schemas (allowlist fields) so users cannot inject `role: "admin"`, `isPro: true`, or `orgId`.
- [ ] **Supabase / Firebase**: RLS enabled on every public table; Firestore rules deny by default and block mutation of privileged fields; no `service_role` or Admin credentials in client code.
- [ ] **Auth Hardening**: Rate limiting on login/OTP/password-reset; constant-time token/HMAC comparisons; no account-takeover via unverified OAuth email linking.

## 2. Secrets & Sensitive Data Exposure
- [ ] Search for hardcoded keys/tokens (`rg -n "(sk_live|AKIA|AIza|ghp_|xoxb-|BEGIN PRIVATE KEY|service_role)"`).
- [ ] Verify `.env`, `.env.local`, `*.pem`, `serviceAccountKey.json` are in `.gitignore` and untracked (`git ls-files`).
- [ ] Verify no server secrets are prefixed `NEXT_PUBLIC_` or `VITE_`.
- [ ] Ensure logs and error responses redact `Authorization`, cookies, API keys, passwords, and stack traces in production.

## 3. Injection, XSS & SSRF
- [ ] **SQLi**: Zero template-literal or `%s`/`f""` interpolation into SQL queries (check Prisma `$queryRawUnsafe`, Drizzle `sql.raw`, psycopg `execute(f"...")`).
- [ ] **XSS**: Audit `dangerouslySetInnerHTML`, `innerHTML`, `v-html`, and `javascript:` URLs in `href`/`src`; sanitize untrusted HTML with DOMPurify.
- [ ] **Command Injection**: Avoid `shell=True` / `exec(cmd)` with user input; pass argument arrays (`execFile`, `subprocess.run([...])`).
- [ ] **SSRF**: Any server-side fetch of user-supplied URLs (webhooks, link previews, image proxies) blocks private/link-local IPs (`127.0.0.0/8`, `10.0.0.0/8`, `169.254.169.254`, `::1`) after DNS resolution and restricts redirects.
- [ ] **File Uploads**: Validate MIME + magic bytes, enforce max size, randomize stored filenames (no path traversal `../`), serve user uploads from isolated domain or `Content-Disposition: attachment`.

## 4. Transport, Headers & Supply Chain
- [ ] **CORS**: Never combine `Access-Control-Allow-Origin: *` (or reflected arbitrary `Origin`) with `Access-Control-Allow-Credentials: true`.
- [ ] **Security Headers**: `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Frame-Ancestors` / `X-Frame-Options`, and a sane `Content-Security-Policy`.
- [ ] **Webhooks**: Raw-body signature verification + timestamp replay window.
- [ ] **Dependencies**: Check for known Critical/High CVEs (`pnpm audit` / `npm audit` / `pip-audit` / `govulncheck`).
