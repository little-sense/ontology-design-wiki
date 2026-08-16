---
title: Code Evidence and Agent Grounding
description: Extract source-code observations safely and assemble explicit contextual grounding bundles for coding agents.
tags: [tooling, code, grounding, agents]
---

# Code Evidence and Agent Grounding

Source code is indispensable evidence about a software domain, but observed
structure is not automatically design intent or policy. A call edge can show that
one function invokes another; it cannot by itself prove that the callee is the
approved security boundary.

## Start with deterministic observations

Support one language used by a pilot repository. Parse files with a language-aware
parser and emit stable code anchors containing repository, pinned revision, path,
symbol, language, source span, and a structural hash. Extract only facts the
parser can establish, such as symbols, imports, calls, routes, configuration
keys, and test relationships. Mark them `observed`.

Do not copy full private source bodies into a shared knowledge graph. Restrict
the extractor to configured roots, reject traversal, avoid symlink escape, and
exclude secret-like files. Deterministic ordering and hashes make a second run
comparable to the first. Renamed or deleted symbols should appear as stale or
removed anchors, not silently survive as current evidence.

## Select context before retrieving claims

Grounding begins by identifying relevant paths, symbols, task terms, and explicit
concept IDs. Resolve applicable microtheories from specific source roots and
scope rules, then include their broader inherited contexts in a declared order.
Do not infer that every context mentioning a common word applies.

A grounding bundle should make its selection auditable:

```json
{
  "task": "Change session expiration",
  "microtheories": ["MT-authentication", "MT-production"],
  "included": ["DEC-session-policy", "CODE-session-store"],
  "excluded": ["MT-billing"],
  "missing": [],
  "conflicts": ["CONFLICT-mobile-refresh"],
  "questions": ["QUESTION-service-session"],
  "evidence": ["TEST-session-expiration"],
  "revision": "8f21c9a"
}
```

Included and excluded context are equally important. Without exclusions, an
agent cannot distinguish deliberate scoping from retrieval failure. Without a
`missing` field, absence can be mistaken for a negative fact. Conflicts and open
questions should survive retrieval rather than being summarized away.

## Keep read operations pure

Commands such as `search`, `get`, `context-for`, `neighborhood`, `sources`,
`conflicts`, `questions`, and `ground` should be offline and non-mutating. Give
them versioned JSON output and a readable terminal form. Run the same query twice
and assert byte-stable structured results.

## Evaluate context selection directly

Create labeled path-and-task cases with expected and excluded microtheories.
Include ambiguous terms, unrelated paths, stale code, conflicts, and cases where
the correct behavior is abstention. Report precision, recall, irrelevant-context
rate, missing-critical-context rate, and denominators. Retrieval quality is a
product property; a large graph or an embedding index is not evidence of it.
