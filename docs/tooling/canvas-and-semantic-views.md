---
title: Canvas and Semantic Views
description: Design human inspection surfaces as versioned projections of canonical contextual knowledge.
tags: [tooling, visualization, review, canvas]
---

# Canvas and Semantic Views

A canvas helps reviewers understand neighborhoods that are tedious to reconstruct
from individual files. It should reveal context and consequences without becoming
a second source of truth.

## Project the canonical model

Generate a versioned view contract containing nodes, typed edges, lifecycle,
microtheories, evidence links, conflicts, freshness, ownership, and revision.
Saved view definitions may contain roots, filters, grouping, and node positions.
Layout fields never change ontology semantics.

At minimum, a reviewer should be able to:

- switch between microtheory and concept neighborhoods;
- filter observed, inferred, proposed, reviewed, and ratified units;
- trace a claim to source and code evidence;
- follow inheritance, default, and exception paths;
- expose unresolved conflicts and stale anchors;
- overlay a proposal on current canonical state;
- compare two revisions;
- identify owner and review status.

The canvas should also establish a sense of place for users who arrive through a
deep link: show the active microtheory, view scope, organizing principle, nearby
alternatives, and routes back to broader context. Offer audience-specific saved
views instead of forcing every role through one universal graph.

## Prefer read-first interaction

Begin with a generated static application or local server over a stable graph
projection. This proves the view contract before committing to a frontend or
layout framework. Selecting a node should show the underlying stable ID and
record—not a rewritten summary with lost provenance.

Controlled review actions may later create comments or decisions through the
same governance service used by the CLI. Direct graph editing is dangerous when
dragging an edge can bypass validation or when a node position is mistaken for a
taxonomic assertion.

## Test meaning, not screenshots alone

Snapshot tests can detect accidental rendering change, but acceptance should
assert projection correctness: expected nodes and relations, filter behavior,
proposal distinction, missing-record handling, revision metadata, and evidence
resolution. Add keyboard access, visible focus, semantic labels, responsive
layout, and sufficient contrast.

For a demo, use a saved view with one inheritance chain, one exception, one
conflict, one code anchor, and one proposal. The walkthrough should trace the
claim to its evidence and explain which information is canonical versus view
state.

## Scale only after measuring

Dense graphs become unreadable quickly. Prefer bounded neighborhoods, progressive
expansion, filters, and saved queries over rendering every node. Choose a graph
layout library only after representative view sizes and interactions are known.
A graph database is not required merely because the product draws a graph.
