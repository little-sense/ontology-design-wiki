---
title: Proposals, Review, and Agent Interfaces
description: Build proposal-first mutation, semantic diffs, review records, promotion controls, and capability-limited agent adapters.
tags: [tooling, governance, agents, mcp]
---

# Proposals, Review, and Agent Interfaces

An agent interface is safe only when its domain operations enforce the knowledge
lifecycle. Telling a model “do not edit canonical files” is helpful instruction,
not a security or governance boundary.

## Proposal-first mutation

Every candidate change should identify its author or agent, base revision,
applicable microtheory, evidence, expected impact, operations, and creation time.
Operations can add, replace, correct, relate, supersede, or raise a conflict, but
they should not mutate canonical knowledge when the proposal is created.

Reject a proposal against an unknown context or stale base revision. Preserve
the complete payload so another tool can reproduce the semantic diff without the
original model conversation.

## Semantic rather than textual diff

A useful diff reports the target stable IDs, operation types, before and after
records, evidence changes, affected microtheories, conflicts, and downstream
bundles or views. A line diff remains valuable for Git review, but it cannot by
itself explain that a default gained an exception or a claim changed authority.

## Separate feedback from authority

Reviews should be append-only records with reviewer identity, proposal ID,
decision, comment, and time. Useful decisions include comment, request revision,
approve, reject, correct, and supersede. Updating a proposal's current state is
acceptable when the individual review events remain immutable.

Promotion is a separate operation. It should require an approved, non-stale
proposal and a reviewer capability distinct from proposal authorship. Deny
self-approval by default. Record promoted IDs, actor, time, base revision, and
rollback or supersession instructions.

## Stabilize the CLI before the agent protocol

Implement and test a local domain API and CLI before mapping operations into an
agent protocol such as MCP. The adapter should be thin: tool names, arguments,
results, error codes, and revision metadata must match the local semantics.

Default agent capabilities should be read plus proposal. Review and promotion
need explicit enablement and are usually inappropriate for unattended coding
agents. The adapter must not bypass workspace roots, lifecycle checks, payload
limits, redaction, or reviewer policy.

## Failure cases to make executable

- premature promotion;
- author self-approval;
- duplicate proposal ID;
- malformed or oversized request;
- stale base revision;
- invalid review transition;
- approval after rejection;
- promotion by a different, unauthorized identity;
- proposal evidence that resolves outside allowed roots;
- adapter request for a capability it was not granted.

The end-to-end test should traverse proposal, requested revision, revised or
approved state, promotion, and rollback or supersession. This is stronger
evidence than testing each command in isolation.
