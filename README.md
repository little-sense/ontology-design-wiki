# Ontology Design Knowledge Base

A source-grounded MkDocs field guide to ontology design and controlled
LLM-assisted ontology engineering.

## Local preview

```bash
python3 -m pip install -r requirements-docs.txt
python3 -m mkdocs serve
```

## Validate and publish GitHub Pages artifacts

```bash
scripts/validate-site.sh
scripts/build-site.sh
```

The build stages output safely, validates links, and copies only generated files
listed in `.published-files` to `docs/`. GitHub Pages should be set to deploy
from `main` and `/docs`.

Authored publication source lives in `source/`. Immutable research inputs live in
`references/`; ingestion provenance lives in `.llm_wiki/` and `wiki/`.
