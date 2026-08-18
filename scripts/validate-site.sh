#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STAGE="$(mktemp -d "${TMPDIR:-/tmp}/ontology-wiki-validate.XXXXXX")"
cleanup() {
  find "$STAGE" -depth -delete 2>/dev/null || true
}
trap cleanup EXIT

cd "$ROOT"
python3 scripts/validate-knowledge.py
python3 scripts/validate-source-knowledge.py
python3 scripts/evaluate-retrieval.py
python3 -m unittest discover -s tests -p 'test_*.py'
python3 -m mkdocs build --strict --site-dir "$STAGE"
python3 scripts/check-site.py "$STAGE"
test -s "$STAGE/index.html"
test -s "$STAGE/search/search_index.json"
test -s "$STAGE/llm-assisted/controlled-architecture/index.html"
test -s "$STAGE/knowledge/index.html"
test -s "$STAGE/knowledge/sources/src-lenat-guha/index.html"
test -s "$STAGE/robots.txt"
python3 - "$STAGE" <<'PY'
import http.server
import socketserver
import sys
import threading
import urllib.request
from functools import partial
from pathlib import Path

stage = Path(sys.argv[1])
handler = partial(http.server.SimpleHTTPRequestHandler, directory=stage)
with socketserver.TCPServer(("127.0.0.1", 0), handler) as server:
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    for path in ("/", "/llm-assisted/controlled-architecture/"):
        with urllib.request.urlopen(base + path) as response:
            assert response.status == 200
            assert b"Ontology" in response.read()
    server.shutdown()
print("Local HTTP smoke checks passed.")
PY
