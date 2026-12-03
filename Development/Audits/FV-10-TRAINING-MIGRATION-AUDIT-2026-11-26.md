# FV-10 — Training-rule migration audit (targeted source review)
**Date:** 2026-11-26  
**Status:** PARTIAL / open pending complete active-file scan and current catalogue/occupation JSON verification. No rule changes authorized.

## Current authority
- `Mechanics/Characters/F09-Skills-and-Specializations.md` final approved CDR addendum: **no global cumulative CDR minimum for individual competency training**; retain CDR awards and extra concurrent learning slots.
- `Rules/Characters/F10-Advancement-and-Career-Evolution.md` final approved addendum: same; scoped prerequisite equivalency does not award missing competency levels, CDR or training hours.
- `Mechanics/Characters/TRAINING-PROGRESSION-REVISION-2026-11-26.md` and `Mechanics/Characters/OPEN-LEARNING-TRAINING-RULES-2026-11-26.md`: training measured in effective hours; mode credit 1.00×–2.00× with eligibility conditions; assessments, actual mandatory supervised hours and professional authorization remain.
- `Development/Playtesting/F36-TRAINING-VERIFICATION-EXECUTION-MATRIX-2026-11-26.md`: complexity 6 I–V 50/100/200/400/1600 (total 2350), complexity 7 I–V 90/180/360/720/2880 (total 4230).

## Examined files and classification
| Source | Finding | Classification / action |
|---|---|---|
| `Mechanics/Characters/F09-Skills-and-Specializations.md` | Current approved no-global-CDR rule; older catalogue snapshot clearly marked historical | Current, consistent |
| `Rules/Characters/F10-Advancement-and-Career-Evolution.md` | Final addendum approves CDR removal; preceding equivalency section still says independent simplified-CDR proposal not approved | Historical sentence superseded **within same active reference**; editorial ambiguity to clarify, not rule change |
| `Development/Audits/Rules/F09-Training-Mechanical-Audit.md` | Historical 4960/9920-hour totals, complexity-7 10000 prior CDR, and prerequisite-surplus discount | Explicitly marked historical at beginning and end; **not current**; do not use in play |
| `Resources/Reference/MANUAL-CHARTS.md` | Current 2350/4230 values; source table 9 retains 60,000+ retired global gate values | Clearly titled **RETIRED** and labeled historical; ensure not typeset as active table |
| `Development/Playtesting/TRAINING-TIME-BALANCE-REVIEW-2026-11-26.md` | Current summary correct; old section below 'Historical pre-revision analysis' still headed 'Current time economy', quotes 4960/9920 and old efficiency figures | Archival numbers, but **misleading inner heading**; explicitly rename to historical to prevent extraction error |
| `Development/Playtesting/PLAYTEST-SIMPLIFIED-LEARNING-FULL-REGRESSION-2026-11-26.md` | 60,000 gate and 9920 total describe earlier candidate | Historical scenario; not current rule |
| `Mechanics/Characters/OPEN-LEARNING-TRAINING-RULES-2026-11-26.md` | No contradictory CDR gate or obsolete totals in reviewed text | Current, consistent |
| `Mechanics/Characters/TRAINING-PROGRESSION-REVISION-2026-11-26.md` | No contradictory CDR gate or obsolete totals in reviewed text | Current, consistent |
| `Rules/GLOSSARY-AND-RULES-INDEX.md` | Explicitly retires global gate | Current, consistent |
| `Mechanics/Characters/F08-Occupational-Framework.md`, `Development/Audits/Rules/F08-Allocation-Career-Balance-Audit.md`, `Development/Audits/Rules/F08-Prerequisite-Closure-Audit.md` | No exact obsolete figures/gate wording in reviewed text | No targeted-string conflict observed |
| `Mechanics/Characters/F07.2-F07.12-Character-Creation-Requirements.md`, `Publications/Players-Handbook/Chapters/02-resolution.md`, `Publications/Players-Handbook/CORE-RULEBOOK.md`, `Publications/Quick-Start-Rules/QUICK-START-RULES.md` | No targeted-string conflict observed | Not a full semantic/manual audit |
| `World/Equipment-and-Commerce/STARTING-INVENTORIES.md`, `Mechanics/Characters/OCCUPATION-PACKAGES.md` | No targeted-string conflict observed | Not a full occupational baseline audit |

## Remaining FV-10 acceptance
1. Programmatically scan **every** active Markdown manuscript, publication, chart and rules reference for retired gate language, old c6/c7 hours and obsolete discount instructions, with archival section classification.
2. Parse the actual `Mechanics/Characters/SKILL-NOTES.md` (550 records / 2750 rows) and `Mechanics/Characters/OCCUPATION-INDEX.json` (352 profiles) against approved training hours, absence of retired gate columns, current prerequisites, and active occupational grants. The large files were **not parsed** in this targeted review.
3. Search `dice-tray/src` and any other production code for old training constants; dice tray is not an authoritative training engine, so absence there does not establish future software parity.
4. Record exact file/line, source revision, classification, fix commit and independent retest. Keep PT-009 and FR-006 open until all steps complete.

## Rules integrity
No training durations, CDR rewards, learning slot thresholds, prerequisite levels, qualification requirements or approved mechanics changed in this audit. Historical figures are retained for provenance; no human playtest or software acceptance is claimed.

## Editorial corrections applied
- `Development/Playtesting/TRAINING-TIME-BALANCE-REVIEW-2026-11-26.md`: renamed the obsolete subsection to **Historical time economy (superseded; do not use for current training)**, commit `9010d387`.
- `Rules/Characters/F10-Advancement-and-Career-Evolution.md`: clarified that the old 'not approved' sentence predates the later approved CDR revision, commit `9505fafc`.
These are provenance/clarity edits only; the complete FV-10 scan and PT-009 acceptance remain open.

## Repository-wide scan automation prepared (2026-11-26)

Added `scripts/fv10-training-migration-scan.mjs` (commit `97328a9f`) and `.github/workflows/fv10-training-migration-scan.yml` (commit `1940a89b`). On checkout, the Node 22 scanner traverses `docs/`, `notes/`, `manuals/` and `dice-tray/src/`, flags retired CDR gates/obsolete hours/discount references with file/line and heuristic archival classification, parses `OCCUPATION-INDEX.json`, and reads the full `SKILL-NOTES.md` for distinct competency ID coverage. The workflow uploads `audit-output/fv10-machine-scan.json` even on failure. **This is a pattern and presence audit, not the full 550×5 level-row arithmetic or occupation-grant/prerequisite validation.** It has not yet produced a verified successful Actions run in this audit. All findings require classification and manual review; PT-009/FR-006 remain open.

## Observed GitHub Actions evidence — 2026-11-26

The workflow ran twice on `main` and failed **because its own scanner flagged review findings**, not because checkout or Node setup failed. Run [45921932599](https://github.com/Stormchyld2/Blackbox-Protocol/actions/runs/45921932599) reported **153 files scanned, 550 distinct competency IDs, 48 matching references, 3 unclassified review findings and zero scanner errors**. The workflow uploaded `fv10-machine-scan.json` artifact ID `15165335178`. These counts establish source-file scanning and ID presence only, **not** 550×5 parsed numeric integrity or 352-profile occupational concordance. Review lines were not in the first run's console summary; commit `0c0010e0` modifies the script to print those exact findings on the next execution. **Do not suppress the failure or mark PT-009 resolved until the three findings are inspected and classified.**

The separate foundation reference workflow [45921547221](https://github.com/Stormchyld2/Blackbox-Protocol/actions/runs/45921547221) concluded success on Node 22. This closes the earlier uncertainty about whether reference CI can run; it does not establish integration or playtest acceptance.

## Adjudication of three CI review matches

Observed run [45922079944](https://github.com/Stormchyld2/Blackbox-Protocol/actions/runs/45922079944) exposed exact matches:
1. `Mechanics/Characters/F09-Skills-and-Specializations.md:28` — supporting prerequisite ID/target-specific equivalency documentation; the match was the word **prerequisite**, not an obsolete surplus discount. **False positive; active rule consistent.**
2. `Development/Playtesting/TRAINING-ACCELERATION-BALANCE-TEST-2026-11-26.md:21` — 5120/9920 old figures in an explicitly superseded analytical snapshot. **Historical, not active.** This historical passage also discusses intermediate candidate totals; use only the approved 2350/4230 summary at the top.
3. `Mechanics/Characters/TRAINING-PROGRESSION-REVISION-2026-11-26.md:15` — correctly says **removal of global CDR eligibility gates** and describes current assessment prerequisites. **False positive; active rule consistent.**

Scanner classification refined in commit `ff1fb84e` to recognize these known contexts. **Pending a fresh successful run**, this clears the three review classifications but does not complete full catalogue row/occupation grant verification or close FV-10/PT-009.
