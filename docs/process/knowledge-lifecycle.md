---
title: Knowledge Lifecycle
description: How evidence becomes reviewed canonical guidance without confusing extraction with approval.
---

# Knowledge Lifecycle

This repository treats knowledge as a governed product. A source file, an extracted
passage, a proposed synthesis, and reviewed guidance have different authority even
when they contain similar words.

## Artifact Boundaries

| Layer | Location | Meaning | May be published as guidance? |
| --- | --- | --- | --- |
| Raw evidence | `references/` | Immutable source bytes | No |
| Normalized evidence | `.llm_wiki/extracted/` | Reproducible extraction | No |
| Staged knowledge | `wiki/` | Source-linked working notes and synthesis | No |
| Canonical knowledge | `docs/` | Human-reviewed editorial guidance | Yes |
| Generated publication | repository root | Deterministic rendering of `docs/` | Yes, but never hand-edited |

## State Model

Knowledge moves through `extracted → proposed → reviewed → promoted`. Review may
instead produce `rejected`; later evidence may move a promoted item to `superseded`.
The catalog status describes the canonical page, not the authority of every cited
source. Promotion requires an identifiable owner, valid source IDs where claims depend
on evidence, resolved conflicts, and passing validation.

Model-generated material begins as a proposal. A successful parse, build, or reasoner
run is evidence about form or logic; it is not evidence that domain meaning is correct.

## Promotion Gate

A reviewer confirms that the page answers the intended decision, distinguishes fact
from recommendation, describes important exceptions and uncertainty, cites the source
registry, uses valid taxonomy topics, and does not silently override existing human
edits. The validator then checks structural contracts. Both review and automation are
required; neither substitutes for the other.

## Corrections

Correct canonical Markdown first, record the reason in the change history, rebuild the
root publication, and run drift checks. Never patch generated HTML directly because the
next deterministic build will replace it.
