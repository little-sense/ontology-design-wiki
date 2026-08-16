# LLM Wiki Agent Instructions

## Purpose

This project builds a local-first Markdown wiki from immutable reference files in
`references/`. The wiki is a compounding knowledge artifact, not a throwaway RAG
demo.

## Directory Structure

- `references/`: user-provided raw sources. Never modify these files.
- `.llm_wiki/manifest.json`: source hashes, extraction status, warnings, and
  pages touched.
- `.llm_wiki/extracted/`: normalized Markdown extracted from sources.
- `.llm_wiki/plans/`: LLM update plans and failed raw plan responses.
- `.llm_wiki/lint_reports/`: generated lint reports.
- `wiki/index.md`: current map of wiki pages.
- `wiki/log.md`: append-only chronological ingest log.
- `wiki/sources/`: one page per source.
- `wiki/entities/`, `wiki/concepts/`, `wiki/claims/`, `wiki/questions/`,
  `wiki/synthesis/`: maintained knowledge pages.
- `data/`: machine-readable taxonomy and canonical-page catalog.
- `research/source-registry.json`: stable provenance, authority,
  applicability, and freshness metadata for immutable sources.
- `schemas/`: validation contracts for governed knowledge data.
- `profiles/`: local-context examples; they do not become policy automatically.
- Repository-root HTML and `publication-manifest.json`: generated output;
  never edit these by hand.

## Operating Rules

- Raw sources are immutable.
- Wiki pages are LLM-maintained, but human edits must be preserved where
  possible.
- Never invent source-backed claims.
- Prefer updating existing pages over creating duplicates.
- Use Obsidian-compatible links such as `[[Concept Name]]` and
  `[[sources/example-source]]`.
- Every source-derived statement should cite a source page with a wiki link.
- `wiki/log.md` is append-only; do not rewrite prior entries.
- Re-run `llm-wiki lint` after meaningful wiki edits.
- Treat `wiki/` as staging and `docs/` as canonical reviewed guidance.
  Extraction and model output are proposals, not approvals.
- Keep stable `SRC-...`, `TOP-...`, and `KB-...` identifiers; never recycle
  them.
- Update the source registry and catalog with relevant changes, then run the
  knowledge, retrieval, publication-drift, and site checks.

## Workflows

Ingest sources with:

```bash
llm-wiki ingest references/ --no-llm
```

Query the wiki with:

```bash
llm-wiki query "question" --no-llm
```

Lint the wiki with:

```bash
llm-wiki lint
```
