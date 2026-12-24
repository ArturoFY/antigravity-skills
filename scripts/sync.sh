#!/usr/bin/env bash
set -euo pipefail

# Syncs skills from this repository into Antigravity's global skills directory
# (~/.gemini/config/skills) so they are available across all projects on this PC.
#
# Usage:
#   ./scripts/sync.sh            # Copy skills into ~/.gemini/config/skills
#   ./scripts/sync.sh --link     # Symlink each skill (live updates after git pull)
#   ./scripts/sync.sh --pull     # Run git pull --ff-only before syncing
#   ./scripts/sync.sh --target /path/to/project/.agents/skills

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SKILLS_SRC="${REPO_ROOT}/skills"
TARGET_DIR="${HOME}/.gemini/config/skills"
MODE="copy"
DO_PULL=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --link)
      MODE="link"
      shift
      ;;
    --copy)
      MODE="copy"
      shift
      ;;
    --pull)
      DO_PULL=1
      shift
      ;;
    --target)
      TARGET_DIR="$2"
      shift 2
      ;;
    -h|--help)
      sed -n '3,11p' "$0" | sed 's/^# \{0,1\}//'
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 2
      ;;
  esac
done

if [[ "${DO_PULL}" -eq 1 ]]; then
  echo "Pulling latest skills from git..."
  git -C "${REPO_ROOT}" pull --ff-only
fi

mkdir -p "${TARGET_DIR}"

count=0
for skill_dir in "${SKILLS_SRC}"/*/; do
  [[ -f "${skill_dir}/SKILL.md" ]] || continue
  skill_name="$(basename "${skill_dir}")"
  dest="${TARGET_DIR}/${skill_name}"

  rm -rf "${dest}"
  if [[ "${MODE}" == "link" ]]; then
    ln -s "${skill_dir%/}" "${dest}"
    echo "  [linked] ${skill_name} -> ${dest}"
  else
    cp -R "${skill_dir%/}" "${dest}"
    echo "  [copied] ${skill_name} -> ${dest}"
  fi
  count=$((count + 1))
done

echo ""
echo "Synced ${count} skill(s) to ${TARGET_DIR} (mode: ${MODE})."
