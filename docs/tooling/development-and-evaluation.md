---
title: Build and Evaluate the Toolchain
description: Deliver ontology tooling incrementally with contract tests, security boundaries, end-to-end evidence, and comparative agent evaluation.
tags: [tooling, testing, evaluation, delivery]
---

# Build and Evaluate the Toolchain

Ontology tooling should be delivered in slices whose behavior can be demonstrated
offline. A broad interface over an untested knowledge model compounds uncertainty.

## Recommended slices

1. **Contracts:** schemas, valid fixtures, negative fixtures, cross-reference and
   inheritance validation.
2. **Contexts:** several real microtheories and labeled selection cases.
3. **Code evidence:** one deterministic parser, pinned revisions, stale detection,
   secret and path controls.
4. **Read surface:** query and grounding commands with stable JSON.
5. **Governance:** proposal isolation, semantic diff, append-only review, and
   controlled promotion.
6. **Agent adapter:** capability-limited mapping over the proven domain API.
7. **Canvas:** generated view contract, bounded inspection, proposal overlay.
8. **Evaluation:** comparative tasks, adversarial cases, latency, and review cost.

Each slice needs unit tests, an end-to-end consequence, demo relevance, and an
acceptance criterion. If implementation facts invalidate the plan, amend the
requirements and record migration impact rather than quietly changing semantics.

## Test pyramid for knowledge tools

Contract tests should mutate one invariant at a time and expect a stable failure
code. Domain tests should cover deterministic search, context precedence,
grounding composition, semantic diffs, and lifecycle transitions. Security tests
should attempt traversal, symlink escape, secret-like inputs, malformed adapter
requests, capability escalation, and self-approval.

The full workflow test should use an isolated workspace:

```text
validate → select context → ground task → inspect evidence
→ propose change → reject premature promotion → review
→ promote → regenerate canvas → validate again
```

Do not run generated or referenced source code merely to validate an anchor.

## Compare agent outcomes

Evaluate the same bounded tasks with and without grounding. Measure task
correctness, correct-context recall, irrelevant context, evidence preservation,
policy-versus-observation classification, conflict detection, abstention,
proposal acceptance or revision, human review time, latency, and failure severity.
Publish denominators and all abstentions.

Grounding is valuable only if it improves decisions without flooding the model
or creating false authority. A retrieval hit is not sufficient; the agent should
state the assumptions and evidence it used and surface missing or conflicting
knowledge.

## Implementation case and limits

The `repos/ontology-tools` pilot demonstrates this sequence with standard-library
Python, filesystem JSON, a CLI, a capability-limited stdio adapter, and a static
canvas. Its small fixture results show that the architecture is executable, not
that it is production-scaled or generally superior. Real adoption should repeat
the evaluation on consumer repositories and use observed failures to justify
embeddings, databases, new parsers, or richer UI frameworks.
