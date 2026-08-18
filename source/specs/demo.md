---
title: Demo Evidence
description: Reproducible browser, build, and publication evidence for the initial release.
status: complete
---

# Demo Evidence

## Setup

```bash
python3 -m pip install -r requirements-docs.txt
```

## Build and validate

```bash
scripts/validate-site.sh
scripts/build-site.sh
scripts/build-site.sh
```

## Observed behavior

- MkDocs strict build completes without configuration or content warnings.
- Editorial Markdown and generated local-link checks pass.
- Local HTTP requests return `200` for the home page and controlled-architecture page.
- The `/docs` publication writes manifest-controlled static files.
- Two consecutive builds produce an identical `.published-files` manifest.
- Hashes for every source file under `references/`, `.llm_wiki/`, `wiki/`, and `source/`
  remain unchanged across both publication builds.
- Browser requests at `/ontology-design-wiki/` load HTML, CSS, JavaScript,
  search index, sitemap, favicon, and nested pages successfully.

## Visual evidence

The repository includes a 12-second 1440×1000 walkthrough covering the landing
page, controlled LLM architecture, and ontology quality model:

[`demos/ontology-design-wiki-walkthrough.mp4`](https://github.com/little-sense/ontology-design-wiki/blob/main/demos/ontology-design-wiki-walkthrough.mp4)

## Expected public URL

`https://little-sense.github.io/ontology-design-wiki/`

The build is ready for GitHub Pages configured as **Deploy from a branch →
main → /docs**.

## Known limitations

- One legacy PDF is only partially extracted and is not used for detailed claims.
- EPUB and the large third-party repository corpus remain excluded.
- External canonical links are editorially selected but are not treated as
  immutable dependencies of the build.
