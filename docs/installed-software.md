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

## PyMuPDF Recovery Tool

- Package: PyMuPDF 1.28.2 (MuPDF 1.28.2).
- Install command: `python3 -m venv .cache/pdf-recovery-venv && .cache/pdf-recovery-venv/bin/python -m pip install 'pymupdf==1.28.2'`.
- Reason: recover text page by page from the truncated Lenat–Guha PDF using
  MuPDF's tolerant cross-reference repair.
- Scope: research recovery only; it is not a site runtime or build dependency.
- Reproducibility: run `scripts/recover-pdf-text.py` with the recovery virtual
  environment. Keep recovered full text under ignored `.cache/`; publish only
  provenance, coverage measurements, and reviewed synthesis.
- Cleanup: delete `.cache/pdf-recovery-venv/` and other recovery outputs under
  `.cache/`.
