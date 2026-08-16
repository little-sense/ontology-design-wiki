#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STAGE="$(mktemp -d "${TMPDIR:-/tmp}/ontology-wiki-site.XXXXXX")"
cleanup() {
  find "$STAGE" -depth -delete 2>/dev/null || true
}
trap cleanup EXIT

cd "$ROOT"
python3 -m mkdocs build --strict --site-dir "$STAGE"
python3 scripts/check-site.py "$STAGE"
if [[ "${1:-}" == "--check" ]]; then
  python3 scripts/publish-root.py "$STAGE" "$ROOT" --check
elif [[ $# -eq 0 ]]; then
  python3 scripts/publish-root.py "$STAGE" "$ROOT"
else
  echo "usage: scripts/build-site.sh [--check]" >&2
  exit 2
fi
