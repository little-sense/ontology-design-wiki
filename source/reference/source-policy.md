---
title: Source and Access Policy
description: Evidence, licensing, provenance, and corpus handling rules.
tags: [reference, provenance, governance]
---

# Source and Access Policy

## Immutable inputs

Files under `references/` are preserved source snapshots. Editorial work does
not modify them. Hashes and selection provenance are recorded in the source
inventory; normalized extraction is stored separately.

## Evidence hierarchy

Prefer canonical public standards and author/institution-hosted papers. Use
publisher landing pages for discovery when full text is controlled. Do not
bypass authentication, paywalls, CAPTCHAs, robots controls, purchase flows, or
license restrictions.

## AI-use boundaries

Technical retrievability does not imply permission for automated ingestion.
Commercial books and controlled standards remain human/reference materials
unless an applicable license explicitly permits the intended use. The curated
access inventory treats ISO content conservatively because current ISO terms
restrict most AI/ML use outside designated Open Data.

## Editorial citation

Research-derived statements link to literature notes and, where possible,
canonical external sources. Local source links support auditability; they do not
change copyright or license status. The site summarizes rather than reproduces
substantial source text.

## Partial and duplicate sources

Partial extraction is visibly disclosed and does not support detailed claims.
HTML and Markdown duplicates remain in the manifest for provenance but count as
one editorial resource. New versions require a new hash, ingest review, and
assessment of whether existing claims change.

## Generated versus editorial content

`wiki/` contains ingestion-oriented generated pages. `docs/` contains reviewed
editorial publication source. Automated ingestion may propose editorial changes
but must not overwrite `docs/` without a reviewed diff.

