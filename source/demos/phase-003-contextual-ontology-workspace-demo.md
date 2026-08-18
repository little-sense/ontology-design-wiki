---
title: Phase 003 Contextual Ontology Workspace Demo Plan
description: Planned command and visual evidence for the microtheory-based agent and human knowledge workspace.
---

# Phase 003 Contextual Ontology Workspace Demo Plan

## Purpose

This was the acceptance-demo specification for the product track. The plan was
implemented in `repos/ontology-tools`; its phase demo and validation scripts now
provide the observed evidence for this walkthrough.

## Setup

Use an offline fixture repository with deterministic source code, three pilot
microtheories, labeled grounding tasks, one conflict, one stale claim, one
proposed code-linked update, and two Git revisions. No credentials or live model
calls are required for the baseline demo.

## CLI Walkthrough

The demonstration must show:

```bash
knowledge validate
knowledge context-for path/to/code.py
knowledge ground --task-file evaluations/tasks/change-session-policy.json
knowledge get CLAIM-session-expiration
knowledge conflicts --microtheory MT-authentication
knowledge propose-claim --file demos/proposed-claim.json
knowledge diff PROPOSAL-001
knowledge review PROPOSAL-001 --decision request-revision
knowledge promote PROPOSAL-001
```

Expected behavior includes stable JSON, explicit evidence and authority, no
mutation from read commands, proposal-only agent writes, a blocked premature
promotion, and a reproducible semantic diff after approval.

## Agent Walkthrough

An MCP-connected agent receives a code task, retrieves the correct context,
states its assumptions, performs a fixture change, and proposes knowledge
updates. The agent lacks promotion capability. Evidence must show that an
unrelated microtheory was excluded and that an unresolved question remained
visible.

## Canvas Walkthrough

The recorded visual demo must:

1. Open a saved microtheory view.
2. Expand a concept neighborhood.
3. Trace a claim through a code symbol and test to its source revision.
4. Filter observed, inferred, proposed, and ratified records.
5. Show a context exception and unresolved conflict.
6. Overlay a proposal on current canonical state.
7. Compare two Git revisions.
8. Add a review comment and verify it persists as a review record.

## Expected Evidence

- Validation and evaluation transcripts with denominators.
- Grounding bundles and semantic-diff JSON.
- Git commits showing proposal, review, and promotion.
- Screenshots of evidence, context, conflict, and overlay views.
- A walkthrough video under `demos/` for the canvas phase.
- A publication manifest proving deterministic generated output.

## Requirement Mapping

| Evidence | Requirements |
| --- | --- |
| Contract validation | COW-001–COW-003 |
| Context and grounding CLI | COW-004, COW-007 |
| Proposal and semantic diff | COW-005 |
| Review and promotion | COW-006 |
| Canvas walkthrough | COW-008 |
| Comparative report and full flow | COW-009, COW-012, COW-013 |

## Known Planned Gaps

The first implementation will not demonstrate arbitrary-language code parsing,
hosted collaboration, semantic theorem proving, automatic policy ratification,
or a production-scale graph store. Those capabilities require evidence from the
pilot and are not presumed necessary.

## Observed Implementation Evidence

The local pilot validates 18 records, passes six of six labeled context cases at
precision and recall 1.0, passes 17 automated tests, and completes the isolated
proposal-to-canvas e2e flow. Visual evidence is stored in the implementation
repository under `demos/canvas-overview.png` and `demos/canvas-walkthrough.mp4`.
