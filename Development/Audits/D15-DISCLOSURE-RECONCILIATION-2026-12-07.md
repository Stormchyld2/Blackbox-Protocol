---
name: D15 disclosure reconciliation
description: Disclosure surface audit, handoff for the Global History owner
---
# D15 disclosure reconciliation, block D (2026-12-07)

Status: **Audit and handoff.** Generated checks: `tools/integrity/disclosure_surfaces.py` with `tests/canonical-integrity-disclosure-surfaces.test.mjs` and mutations M91 to M94. The classification of the ten `under_review` exceptions belongs to the creator and the Global History owner; **nothing below decides them**, and PR #50 stays suspended until they do. Recommendations are marked as such.

## What was verified (lexical level)
- The existing gate (`scripts/test_disclosure_coverage.py`, 15 tests) passes. It scans only .md, .json, .html, .txt and .yml with a spaced-word pattern.
- The new audit scans every tracked file of any extension outside the GM and development areas (21 extensions, including software sources, styles, scripts and the text of all 9 PDFs), path and file names, and separator and camel-case variants (blackbox_initiative, LookingGlass, continuity-zero). Result: no file exceeds its reviewed baseline, no path names a restricted term, no PDF, image-adjacent or software file carries one, and all 21 History/GM-Classified files are classified gm_only in the source register.
- References from player-reachable files to GM-classified files are pinned: 11 references in 5 files (the Master Historical Timeline 7, and one each in the regional overview, the README, the world foundation and the corporate guide). A new reference now fails.
- The register still lists 10 `under_review` exceptions (EX-06 to EX-15) at their baselined counts; none was added, grown or approved.

## Not verified
This is lexical. It cannot judge whether a mention implies a classified programme, whether a GM-only paragraph is exported by a handbook build, or what the software and website projections emit at run time (the existing projection tests cover the field-level contract with synthetic records, not a build of the published artifacts). Images are not inspected. Handbooks are frozen and were not edited.

## Handoff to the Global History owner (decisions needed; recommendations are the auditor's)
| ID | File | Issue | Recommendation |
|---|---|---|---|
| EX-06 | History/Core/05E-OTHER-CORPORATE-POWERS-AND-RETAILER-BIOS.md | Negation naming classified programmes, audience undeclared | Declare audience; if player-facing, reword without naming |
| EX-07 | History/Core/HW-02-HALDEN-INSTITUTE-PUBLIC-HISTORY.md | Player-facing text carries a meta-note naming two programmes | Remove the names from the public text; move the note to the GM companion |
| EX-08 | History/Core/HW-03-INTERNATIONAL-PREPAREDNESS-PUBLIC-HISTORY.md | Same, one name | Same |
| EX-09, EX-10 | Regional public histories (Caribbean, Mexico) | "not a Blackbox initiative" implies one exists | Reword to a denial that names no programme |
| EX-11 | History/Shared/00-MASTER-HISTORICAL-TIMELINE.md | 25 mentions, audience undeclared, 7 links to GM-classified files | Classify GM-only and publish a separate player timeline (the creator's earlier direction) |
| EX-12, EX-13, EX-14 | Heritage Ranch history, Limited Interventions, Corporate and Retail Guide | Audience undeclared | Declare GM reference, or sanitise |
| EX-15 | Publications/Players-Handbook/00-OUTLINE.md | Classified-date wording in an outline owned by an active workstream | Workstream owner to correct; not edited here |

## Open
Classification decisions above; the GM-only master timeline, the player timeline and the handoff report are the Global History owner's deliverables. Runtime and build-artifact disclosure testing (handbooks, website exports, inventory exports, software) needs the publication and software workstreams and is not covered by a lexical gate.
