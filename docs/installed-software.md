---
title: Documentation Tooling
description: Reproducibility record for publication dependencies.
---

# Documentation Tooling

## MkDocs and Material

- Packages: MkDocs 1.6.1 and Material for MkDocs 9.7.7.
- Install command: `python3 -m pip install -r requirements-docs.txt`.
- Reason: build the editorial knowledge base and branch-root GitHub Pages site.
- Scope: documentation build, validation, preview, and publication.
- Reproducibility: versions are pinned in `requirements-docs.txt`; the generated
  static site has no Python runtime dependency.
- Cleanup: uninstall with
  `python3 -m pip uninstall mkdocs mkdocs-material`; transitive packages may be
  shared and are not removed automatically.

