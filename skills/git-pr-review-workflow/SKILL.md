---
name: git-pr-review-workflow
description: >-
  Guides disciplined Git workflows, atomic Conventional Commits, pull request
  authoring, rigorous code reviews, safe merge-conflict resolution, git
  worktrees, and SemVer release/changelog preparation. Use when preparing
  commits or PRs, conducting a code review on a diff/branch, resolving merge
  conflicts, organizing parallel branches/worktrees, or cutting a release. Do
  not use for GitHub Actions YAML authoring (use devops-deploy-ready).
---

# Git, PR & Code Review Workflow

Keep repository history clean, PRs small and reviewable, reviews high-signal,
and merges safe without losing work.

## Core Guardrails

1. **Safety first**: Never run destructive history commands (`git push --force`
   to `main`, `git reset --hard`, `git clean -fd`) without explicit user
   confirmation. On feature branches, prefer `--force-with-lease`.
2. **Atomic, scoped changes**: One logical purpose per commit and per PR. Never
   mix unrelated refactors, formatting sweeps, or dependency bumps into a bug
   fix or feature PR.
3. **Conventional Commits**: Format messages as
   `<type>(<optional-scope>): <imperative summary>` (`feat`, `fix`, `refactor`,
   `perf`, `test`, `docs`, `chore`, `ci`, `build`). Add `!` or
   `BREAKING CHANGE:` footer for breaking changes.
4. **High-signal code reviews**: Focus on correctness, edge cases, security,
   data integrity, and maintainability—never nitpick formatting that a linter
   should enforce.

## Workflows

### 1. Preparing Commits & Pull Requests
1. Inspect `git status` and `git diff --stat` before staging; verify no
   secrets, `.env` files, debug logs, or stray build artifacts are staged.
2. Group changes into clean atomic commits (`git add -p` when needed).
3. Draft the PR description using [PR & Review Rubric](./references/pr-and-review-rubric.md):
   - **What & Why** (2–4 bullets, link issue/spec).
   - **Risk & Migration Notes** (DB migrations, env vars, breaking changes,
     rollback plan).
   - **Verification** (exact commands/tests executed + screenshots for UI).

### 2. Conducting a Code Review
When asked to review a branch, commit, or PR:
1. Read the PR intent/scope first, then inspect the full diff (`git diff
   main...HEAD` or `gh pr diff`).
2. Evaluate against [PR & Review Rubric](./references/pr-and-review-rubric.md)
   in priority order: **Correctness & Edge Cases -> Security & Auth ->
   Data/Migrations -> Performance -> Tests -> Readability**.
3. Label every comment with severity:
   - `[blocker]`: Bug, security flaw, data loss risk, or broken contract.
   - `[suggestion]`: Meaningful simplification or robustness improvement.
   - `[nit]`: Optional polish (keep minimal).
   - `[question]`: Clarifying intent or trade-off.
4. End with a clear verdict (`Approve`, `Approve with minor comments`, or
   `Request changes`) and a 1-line summary of the main blockers.

### 3. Safe Merge Conflict Resolution & Worktrees
- **Conflicts**: Before editing conflict markers, inspect *both* sides' intent
  (`git log --merge -p <file>`). Never blindly accept `--ours` or `--theirs` on
  shared logic, schemas, or lockfiles (regenerate lockfiles with the package
  manager instead of hand-editing). After resolving, re-run typecheck + tests.
- **Worktrees**: Use `git worktree add ../<repo>-<slug> -b <branch>` when
  working on a hotfix or parallel review without stashing/disturbing your active
  working tree.

### 4. Releases & Changelogs
- Derive next **SemVer** (`MAJOR.MINOR.PATCH`) from commits since the last tag
  (`git log <last-tag>..HEAD --oneline`).
- Group release notes by **Breaking Changes**, **Features**, **Fixes**, and
  **Migration / Upgrade Steps**—highlight user-facing impact, not raw file
  churn.

## Verification Checklist
Before pushing a PR or finishing a review/merge, verify:
- [ ] `git status` is clean of untracked junk and sensitive files.
- [ ] Every commit message follows Conventional Commits and explains *why* if
      non-obvious.
- [ ] Conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`) are completely absent
      (`rg "<<<<<<<"` returns nothing) and tests pass post-merge.
- [ ] Code review findings cite exact file/line locations and distinguish
      blockers from nits.
