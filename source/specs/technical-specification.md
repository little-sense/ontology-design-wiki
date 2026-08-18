---
title: Technical Specification
description: Architecture, build, validation, and GitHub Pages publication design.
status: approved
---

# Technical Specification

## Architecture

The repository has four deliberately separate layers:

| Layer | Path | Responsibility |
|---|---|---|
| Immutable corpus | `references/` | Original research inputs; never edited |
| Ingestion/provenance | `.llm_wiki/`, `wiki/` | Extracted text, manifest, source stubs, index, log |
| Editorial source | `source/` | Human/agent-maintained public knowledge pages |
| Published site | `docs/` HTML/assets | Generated MkDocs output served by GitHub Pages |

Editorial source does not overwrite ingestion artifacts. Literature notes map
stable public titles to source files and selected generated source pages.

## MkDocs Configuration

- Configuration: `mkdocs.yml`
- Source: `source/`
- Theme: Material for MkDocs
- Plugins: built-in search; page topic metadata remains available to editors
  without relying on a deprecated tag-rendering API
- Markdown extensions: admonition, attributes, definition lists, footnotes,
  tables, task lists, tabbed content, details, superfences, and table of contents
  permalinks
- Canonical site URL: `https://little-sense.github.io/ontology-design-wiki/`
- Repository/edit links: GitHub repository on `main`, `source/` edit path
- Navigation: explicit and editorially ordered; unlisted operational files are
  excluded from public nav rather than silently becoming the information
  architecture.

## `/docs` Publication Strategy

MkDocs normally writes to `site/`. Pointing `site_dir` directly at the tracked
`docs/` deployment folder is unsafe because a failed build can leave partial output. The publication
script therefore:

1. Creates a unique temporary staging directory.
2. Runs `mkdocs build --strict --site-dir <staging>`.
3. Reads `.published-files` from the previous build.
4. Deletes only previously generated files that are absent from the new stage.
5. Copies staged files to matching paths under `docs/`.
6. Writes a sorted root `.published-files` manifest and `docs/.nojekyll`.
7. Refuses unsafe generated paths such as `.git`.

This design supports GitHub Pages `main`/`docs` hosting without destructive build behavior.

## Content Structure

```text
source/
  index.md
  start/
  foundations/
  workflow/
  llm-assisted/
  quality/
  methods/
  literature/
  reference/
  specs/
```

URLs use directory-style output (`use_directory_urls: true`) so each page emits
`<slug>/index.html` and remains stable if headings change.

## Link and Citation Design

- Editorial pages use relative Markdown links validated by MkDocs strict mode.
- Literature citations link to public literature-note pages.
- Literature notes link to repository source files and canonical external pages
  where available.
- Raw Obsidian-style links in `wiki/` are not part of the authored site and do
  not require a runtime conversion plugin.

## Styling

A small `source/stylesheets/extra.css` layer provides:

- restrained typography and maximum reading width;
- landing-page hero and card grid;
- visible provenance/status treatments;
- decision-table readability;
- print-friendly removal of navigation chrome.

No generated raster assets or third-party analytics are required.

## Validation

`scripts/validate-site.sh` performs:

1. `mkdocs build --strict` to a temporary directory.
2. Presence checks for required navigation pages and generated assets.
3. A Python scan for empty links, unresolved wiki links, missing literature-note
   references, duplicate H1 headings, and missing page titles.
4. A generated-site link crawl for local `href` targets.
5. A local HTTP request against the staged root and a representative nested URL.
6. A check that references and append-only provenance were not modified by build.

## Dependencies

Versions are pinned in `requirements-docs.txt`. The initial toolchain is
MkDocs, Material for MkDocs, and their transitive dependencies. The public build
does not require the `llm_wiki` Python package or an API key.

## Security and Privacy

- No secrets enter generated pages or JavaScript.
- External links are editorially reviewed; no arbitrary source HTML is embedded.
- Raw source files remain in the repository but are not copied into primary site
  navigation.
- Build scripts resolve explicit repository-relative paths and refuse protected
  path collisions.
- GitHub deployment uses static branch content; no workflow token is needed for
  the prepared root-site approach.

## Rollback

Use `.published-files` to remove only generated root artifacts, then remove
`mkdocs.yml`, documentation build requirements, and scripts. Editorial Markdown,
raw references, and provenance remain intact. GitHub Pages can be disabled or
repointed without changing source history.
