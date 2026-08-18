---
title: Contributing and Review
description: A runnable contribution workflow that preserves human judgment and provenance.
---

# Contributing and Review

## Before Editing

Read `AGENTS.md`, identify the decision the change should support, and inspect the
catalog record and its registered sources. Add new source bytes only through an explicit
snapshot operation; do not alter existing files in `references/`.

## Propose a Change

1. Work in staged `wiki/` notes when extraction or synthesis is still exploratory.
2. Edit canonical `source/` only when the recommendation and evidence boundary are clear.
3. Give new canonical pages stable `KB-...` IDs in `data/catalog.json`.
4. Register new evidence with a stable `SRC-...` ID and SHA-256 digest.
5. Assign an owner, lifecycle state, taxonomy topics, and supporting source IDs.
6. Preserve deliberate human prose; generated text must be reviewed line by line.

## Review Questions

- What user decision becomes easier or safer?
- Which statements are observed, inferred, proposed, or normative?
- Are primary sources used where the risk warrants them?
- Do counterexamples, exceptions, and false positives appear where relevant?
- Does any newer evidence conflict with existing guidance?
- Can a maintainer reproduce the build without credentials?

## Required Checks

Run `scripts/validate-knowledge.py`, `scripts/evaluate-retrieval.py`,
`scripts/build-site.sh`, `scripts/build-site.sh --check`, and
`scripts/validate-site.sh`. From `/code`, also run `scripts/llm-wiki.sh lint`,
`scripts/validate.sh`, and `scripts/e2e.sh` when the end-to-end workflow is available.
