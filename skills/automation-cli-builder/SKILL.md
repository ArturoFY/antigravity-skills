---
name: automation-cli-builder
description: >-
  Builds reliable CLIs, bots, scheduled cron jobs, data pipelines, and
  resilient web scrapers/crawlers in Python (uv/Typer/httpx/Playwright),
  Node.js/TypeScript (Commander/tsx), and Go (Cobra/flag). Enforces unix-friendly
  CLI UX (--dry-run, --json, stdout/stderr separation, exit codes), rate
  limiting, exponential backoff, checkpoint/resume state, and idempotent sinks.
  Use when building command-line tools, Telegram/Discord/Slack bots, ETL/sync
  scripts, batch jobs, or scraping pipelines. Do not use for interactive browser
  apps or web servers (use backend-api-craft).
---

# Automation, Bot & CLI Builder

Design automations and command-line tools that are safe to re-run, scriptable
in pipelines, observable when unattended, and resilient to flaky networks and
partial failures.

## Core Design Rules

1. **Safe by default**: Every destructive or external-mutating automation
   supports `--dry-run` (prints planned actions without executing) and avoids
   hidden side effects.
2. **Idempotent & resumable**: Running the job twice produces the same final
   state (upsert keys / deduplication). Long batch jobs persist checkpoints so a
   crash at item 8,000 resumes at 8,001 instead of restarting from 0.
3. **Clean stream separation**: Write machine-readable data (`--json`, CSV,
   tables) strictly to `stdout`; write progress logs, warnings, and errors to
   `stderr` so pipes (`mycli list --json | jq ...`) never break.
4. **Respect limits & fail loudly**: Bound concurrency, rate-limit external
   requests, set explicit per-request and total job timeouts, and return
   meaningful non-zero exit codes on failure.

## Workflow

### Phase 1: Choose the Right Runtime & Pattern
- **CLI tool**:
  - Python (`uv` + `typer` + `rich`) for data/AI/scraping workflows.
  - TypeScript (Node 22 + `commander`/`citty`) when sharing JS/TS SDKs.
  - Go (`cobra` or stdlib `flag`) for fast single-binary distribution.
- **Scraping / Extraction**:
  - Prefer official APIs or embedded JSON (`__NEXT_DATA__`, JSON-LD, XHR
    endpoints) over DOM parsing; prefer HTTP (`httpx`/`fetch`) + HTML parser
    (`selectolax`/`beautifulsoup4`/`cheerio`) over headless browsers; reach for
    Playwright only when JS rendering is genuinely required.
  - Respect site terms, `robots.txt` where applicable, and never implement
    CAPTCHA bypasses.
- **Bots & Cron Jobs**:
  - Decouple trigger/transport (cron, Telegram/Discord/Slack webhook) from core
    job logic so the same job can be invoked manually from the CLI with
    `--dry-run` for debugging.
  - Prevent overlapping cron runs via file lock (`flock`) or distributed lease.

### Phase 2: Implement Guardrails
- Consult [CLI Ergonomics & Exit Codes](./references/cli-ergonomics-and-exit-codes.md)
  for flags, exit code conventions, config precedence, and signal handling.
- Consult [Scraping & Pipeline Resilience](./references/scraping-and-pipeline-resilience.md)
  for token-bucket throttling, retries, SQLite/JSONL checkpoints, dead-letter
  queues, and atomic file writes.

### Phase 3: Observability for Unattended Runs
Every automation run must emit a compact end-of-run summary (to `stderr` or
structured log):
- `runId`, `startedAt`, `durationMs`
- `processed`, `succeeded`, `skipped`, `failed` counts
- Path to dead-letter / error report if `failed > 0`
- Non-zero exit code when failure threshold is exceeded (so cron/CI alerts fire).

## Verification Checklist
Before delivering any CLI, bot, or automation, verify:
- [ ] `--help` documents every subcommand, flag, env var, and an example.
- [ ] `--dry-run` performs zero writes/mutations and prints what would happen.
- [ ] `--json` outputs valid JSON to `stdout` with zero log pollution (verify
      with `cmd --json | jq .`).
- [ ] Re-running the automation on the same input does not duplicate records.
- [ ] Killing with `SIGINT` (`Ctrl+C`) flushes checkpoint/state cleanly and exits
      with code `130`.
- [ ] Simulated transient failure (timeout / `429` / `503`) retries with backoff
      and routes permanent failures to a dead-letter log without crashing the
      entire batch.
