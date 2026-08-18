---
title: Local Context Rendering
description: How to adapt general ontology guidance to a project without inventing local policy.
---

# Local Context Rendering

General guidance becomes actionable only after it is reconciled with local constraints.
The example in `profiles/example-project.json` demonstrates the context contract; it is
not a policy for this or any other project.

## Evidence States

| State | Meaning | Safe use |
| --- | --- | --- |
| `observed` | Directly present in code, configuration, or records | Describe as current practice |
| `inferred` | Supported by indirect evidence | Present with the inference and evidence |
| `ratified` | Explicitly approved by an accountable owner | State as local policy |
| `unknown` | No adequate evidence found | Ask or leave unresolved |

## Adaptation Sequence

Inventory local tooling, representations, naming, release, validation, and governance.
Record each fact with evidence and one of the four states. Retrieve relevant canonical
guidance by topic. Then compare general recommendations with ratified local decisions.
Local policy takes precedence within its scope; canonical guidance should expose risks
or tradeoffs rather than silently overwrite it.

## Publication Rule

A renderer may assemble a local guide from catalog pages and a validated context
profile, but it must preserve the status label of every local fact and cite the
canonical knowledge IDs used. Unknowns remain visible. Inferred facts cannot become
policy through generation, and tooling detected in a repository cannot be treated as a
mandate without ratification.
