---
title: Phase 006 Backlog — Source Knowledge Atlas
description: Testable delivery slices for per-reference knowledge and Pages repair.
---

# Phase 006 Backlog — Source Knowledge Atlas

| ID | Item | Implementation and tests | Demo relevance | Acceptance | Status |
|---|---|---|---|---|---|
| SKA-001 | Verify Pages contract | Confirm `source/` input, `docs/` output, manifest publication, and remote state. Run build and inspect required files. | Explains the live 404. | Local `docs/index.html` exists; remote gap is explicit. | Complete |
| SKA-002 | Define atlas contract | Add overview, four categories, stable source IDs, evidence links, locators, and caveats. Unit-test coverage and headings. | Establishes reader model. | Contract rejects missing or duplicate records. | Complete |
| SKA-003 | Analyze every reference | Add one record for each registry entry, using source-specific evidence boundaries. Run atlas validation. | Core walkthrough. | Registry coverage is 100%; no stub claims completion without evidence. | Complete |
| SKA-004 | Integrate navigation and synthesis | Add category indexes, nav, home links, and catalog entries. Run strict build/link checks. | Makes knowledge findable. | All atlas routes render and link correctly. | Complete |
| SKA-005 | Validate, rebuild, and record evidence | Run knowledge, retrieval, publication, unit, and HTTP checks; update demo/status. | Final proof. | Full suite passes and `docs/` is current. | Complete |
