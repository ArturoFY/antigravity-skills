# CLI Ergonomics, Config Precedence & Exit Codes

## 1. Standard Flags Every Serious CLI Should Support

- `-h, --help`: Clear usage, options, env var mappings, and 2–3 copy-paste examples.
- `--version`: Print semantic version and exit 0.
- `--json`: Output deterministic machine-readable JSON (or NDJSON for streams) to `stdout`.
- `--dry-run`: Compute and display planned operations without mutating state.
- `--quiet` / `--verbose` (`-q` / `-v`): Control diagnostic verbosity on `stderr`.
- `--yes` / `--non-interactive`: Skip confirmation prompts when running in CI/cron (and auto-detect `!isatty(stdin)` to fail fast instead of hanging on prompts).
- Respect `NO_COLOR=1` and non-TTY `stdout` (disable ANSI spinners/colors automatically when piped).

## 2. Configuration Precedence (Highest to Lowest)

1. Explicit CLI flags (`--output`, `--concurrency`)
2. Environment variables (`MYCLI_API_KEY`, `MYCLI_CONCURRENCY`)
3. Local project config file (`.myclirc.json` / `mycli.toml`)
4. User config file (`$XDG_CONFIG_HOME/mycli/config.toml`)
5. Sensible built-in defaults

Never accept secrets exclusively as positional CLI arguments (they leak into `ps aux` and shell history); prefer env vars, `--token-file`, or stdin (`--token-stdin`).

## 3. Exit Code Conventions

| Code | Meaning |
| :--- | :--- |
| `0` | Success |
| `1` | General runtime / operational error |
| `2` | Invalid CLI usage, bad flags, or missing required args |
| `3` | Configuration or authentication error |
| `4` | Partial batch failure (some items routed to dead-letter file) |
| `130` | Terminated by `SIGINT` (`Ctrl+C`) |

## 4. Signal Handling & Atomic Outputs

- Trap `SIGINT` and `SIGTERM`: stop accepting new work, wait briefly for in-flight writes, flush checkpoint state, and exit cleanly.
- **Atomic file writes**: Write output to `<target>.tmp.<pid>` in the same directory, `fsync`, then `rename()` over `<target>` so a crash never leaves half-written corrupt JSON/CSV files.
