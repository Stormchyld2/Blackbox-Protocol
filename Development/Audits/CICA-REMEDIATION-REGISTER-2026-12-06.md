# CICA remediation register

Baseline: `main` @ `6eb2030b` (2026-12-06). Source: independent canonical integrity and completeness audit (F-001 to F-021 and N-001 to N-010). This register records status only. It changes no rule. A finding closes only when the underlying problem is demonstrably corrected, not when a document is edited or CI is green.

Statuses: OPEN, IN PROGRESS, CORRECTED (with commit and evidence), REQUIRES CREATOR DECISION, BLOCKED, SUPERSEDED.

## Active branches and protected files (checked 2026-12-06)

Remediation work does not edit these files while the branches are active.

| Branch | Owner area | Files touched | Protected from remediation |
|---|---|---|---|
| `ge03-manuscript`, `ge04-manuscript`, `ge03-manuscript-development` | Global History | `History/Core/HW-07-*`, `History/Reference/09-HISTORY-INTEGRATION-REGISTER.md`, `History/Reference/GE03-CROSS-ERA-AUDIT.txt`, `History/Website/Core/GLOBAL-EVENTS.md`, `Publications/Players-Handbook/00-OUTLINE.md`, `Publications/Players-Handbook/Chapters/22-history-2001-2010.md` | All listed files |
| `qs01-publication-reconciliation` | F28 matrix and Quick Start | `Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md`, `Publications/Quick-Start-Rules/QUICK-START-RULES.md`, `Publications/F29-Publication-Structure.md` | All listed files |
| `chatgpt/r11-market-defaults` | Inventory engine | `World/Equipment-and-Commerce/MARKET-DEFAULTS-R11.json` | Not touched; F-010 stays with the owner |

No branch other than these changes the targets of Blocks 2 to 5 (`HANDOFF-PROMPT.md`, `STARTING-INVENTORIES.md`, `ZERO-DAY-BRIEF.md`, `PREGENERATED-CHARACTERS.md`, F20, F21, `CORE-WORLD-AND-CAMPAIGN-FOUNDATION.md`, HW-04, `02-NOTABLE-PEOPLE.md`).

## Original findings

| ID | Finding | Status at `6eb2030b` | Planned block | Authorization |
|---|---|---|---|---|
| F-001 | Classified 1962 and 1991 history in a public-facing section (`World/Setting/CORE-WORLD-AND-CAMPAIGN-FOUNDATION.md:14`) | CORRECTED for cited file (#53); further mentions under_review, not approved (D15) | 3 | Reword only to the established public-safe wording; else decision brief |
| F-002 | Public history states a classified 1991 arrangement (`History/Core/HW-04-CONTINUITY-ECONOMY-PUBLIC-HISTORY.md:6`) | CORRECTED for cited file (#53); see D15 | 3 | Same |
| F-003 | Register and gate omit lore files | CORRECTED (#53) | 3 | Authorized |
| F-004 | Looking Glass named in a player-safe candidate (`History/Shared/02-NOTABLE-PEOPLE.md:5`) | CORRECTED for cited file (#53); see D15 | 3 | Same as F-001 |
| F-005 | SL and DZ starting funds undefined | CORRECTED (D1, #68) | 6 | Decision brief |
| F-006 | Agriculture and livestock numbers undefined | OPEN: design approved in outline, numbers not yet authored | 6 | Decision brief |
| F-007 | CI passes after large content loss | CORRECTED (#54) | 4 | Authorized |
| F-008 | Kit availability check can never fail (`unavailableInEra` empty in all 352 kits) | CORRECTED (#54) | 4 | Authorized |
| F-009 | No full manuscript (corrected: starter adventures and 10 pregens exist; unplaytested) | OPEN (publication work) | 6 | Tracked, not remediable here |
| F-010 | 55% of Core products lack era availability and stock | PARTLY CORRECTED: 1,244 availability fills applied as Proposed (creator-approved categories, 2026-12-07); stock still unknown, blocked on an approved stock and replenishment procedure | n/a | Owner workstream |
| F-011 | DZ prices, stock, currencies unresolved | IN PROGRESS: scale, labor, salvage, capacity, kit valuation done (#69, #71-#73); catalogue ingest and D5 market procedure pending | 6 | Decision brief |
| F-012 | DZ data at 2051; era begins 2046 | OPEN: historical applicability of the 2051 catalogue is a creator decision | 6 | Decision brief |
| F-013 | Legacy catalogues unmarked; handoff cites them | CORRECTED (#52) | 2 | Authorized |
| F-014 | Crafting Core-only and proposed; 45 conversions | OPEN: competencies, occupations, crafting dependencies | 6 | Decision brief |
| F-015 | Kit file says funds come from history (A2) | CORRECTED (#52, #68) | 2 | Authorized (align to F07.1) |
| F-016 | Core resolution has no `Rules/` owner | CORRECTED (#55) | 5 | Authorized |
| F-017 | Duplicate `ZERO-DAY-BRIEF.md` | CORRECTED (#52) | 2 | Authorized |
| F-018 | Broken links; unlinked files | CORRECTED (#52, #54) | 2 and 4 | Authorized |
| F-019 | Preservation index thematic | OBSERVATION, no action | n/a | n/a |
| F-020 | GM-only history public on GitHub | OPEN: D15 disclosure reconciliation, then #50 ownership handoff | 6 | Decision brief |
| F-021 | No human playtest evidence | OPEN (needs people) | n/a | Not remediable here |

## Additional findings

| ID | Finding | Status | Block |
|---|---|---|---|
| N-001 | 59 of 87 reference tests read no repository file | CORRECTED (#54) | 4 |
| N-002 | Deleting rule files or sections is invisible to CI | CORRECTED (#54) | 4 |
| N-003 | Contradictory constants undetected across documents | CORRECTED (#54) | 4 |
| N-004 | Recipe tool and material IDs not validated | CORRECTED (#54) | 4 |
| N-005 | Relative-link breakage not gated | CORRECTED (#54) | 4 |
| N-006 | F22 capacity formula not tested against its document | CORRECTED (#54) | 4 |
| N-007 | Software hard-codes SL/DZ "no funds" (documented only) | RESOLVED in rule text by D1; software hard-coding is a software adaptation entry | 6 |
| N-008 | GM Command rules coverage pinned to a stale commit (documented only; software out of scope) | RECORDED | n/a |
| N-009 | Three Dice Tray copies, canonical unstated (documented only; software out of scope) | RECORDED | n/a |
| N-010 | F28 matrix has 6 rows, no manifests | CORRECTED: F28 matrix and manifest merged (#60); pins and stale text reconciled 2026-12-07 | n/a |
| N-011 | Condition Rating: no canonical source; D20 pressure die removed by R05; only a software mockup uses the term (see CONDITION-RATING-INVESTIGATION-2026-12-06.md) | CLOSED, Option B: Condition Rating retired, coverage matrix (#70) | n/a |
| N-012 | Resolve status: decision approved, numbers Proposed, Off in every preset, optional in Custom only | PARTLY CORRECTED 2026-12-07: dial reconciled, completion rules and reference model added; Resolve stays Proposed, off by default, numbers need playtest and creator approval | n/a |
| N-013 | Pregen and sheet conventions provisional (max-weight models, cash/bank split, income/lifestyle/debts, languages, specializations) | OPEN, scheduled after equipment, creation and economy reconciliation | n/a |

## Additional stale statements found

| Statement | Where | Correct state | Block |
|---|---|---|---|
| "none [pregens] are supplied or approved" | `Publications/Zero-Day/Manuscript/DEAD-AIR.md` | Ten approved 2026-12-01 (`World/Characters/PREGENERATED-CHARACTERS.md`) | 2 |
| "six" pregens | `PREGEN-APPROVAL-REVIEW.md`, outline row 3.13 and C | Ten approved | 2 (outline row is in a protected file; recorded only) |
| Carry weight in kg | `Publications/Players-Handbook/Chapters/12-creating-a-character.md`, pregen sheets | F17A uses pounds and ounces | Recorded for authors |
| Availability code legend defined only in a legacy file | `World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md` | Needs an authoritative home | 2 (pointer only) |

## Block log

| Block | Branch | Commit | Status |
|---|---|---|---|
| 1 | `claude/cica-b1-baseline` | this commit | Register recorded |


## Block 4 log (verification infrastructure)
- Added `tests/canonical-integrity-{manifest,links,constants,data}.test.mjs`, `tests/fixtures/{canonical-manifest,constants-register}.json`, `tools/integrity/{generate_manifest.py,mutation_harness.py,mutations.json}`.
- F-008: kit availability is now derived from catalogue codes per kit era (missing archetype, no code, or unavailable in era all fail); non-vacuity test proves the check can fail. The older `unavailableInEra`-only step in `automated-assurance.yml` is left in place (additive).
- Mutation results (disposable copy, tree reset to HEAD each time, change asserted): 12 of 12 real mutations caught; control (blank line) not caught; control with absent text reported NOT APPLIED.
- Limits: the gates detect deletion, truncation, heading loss, constant drift and broken references. They do not prove the rules are complete or balanced.

## Block 2, 3 and rulings log (2026-12-06)
- Block 2 (PR #52, merged): documentation and link corrections; catalogue authority index; creator ruling classifying `EQUIPMENT-CATALOGUE.md` as an authoritative supporting equipment reference, with the availability legend and per-era access procedure owned by `Rules/World-Systems/F17A-Availability-Codes-and-Era-Access.md`.
- Block 3 (PR #53): disclosure coverage, ratchet baseline and exception register. Creator ruling: Project Looking Glass and the Blackbox Architecture are not public knowledge in 2026; the 1991 Initiative's authorization, scope and operations stay classified. 05A, 03A and the Foundation mystery hook were reconciled; GM history unchanged. Files still carrying mentions are listed as `under_review` in `data/visibility/disclosure-exceptions.proposed.json` and are not approved.

## D4 log (Dead Zone BVU economy, 2026-12-06)

- **Status: IN PROGRESS (D13 supplement recorded 2026-12-06).** Creator approved the unit, market multipliers, 75% merchant buy-back, condition factors, rounding, and the D13 supplement (market states replace scarcity ranges, bundles rounded once, no minimum, dollar prices not the basis). R1 to R5 resolved; splitting and tiny-item round trips closed by arithmetic. Open: anchor table, methodology, salvage and merchant capacity defaults for single creator review; cross-market arbitrage bounded only once capacity defaults are approved.
- Record: `Development/Audits/D4-DEAD-ZONE-BVU-ECONOMY-2026-12-06.md`; arithmetic `tools/integrity/bvu.py`; test `tests/canonical-integrity-bvu.test.mjs`.
- Open: BVU reference prices not assigned (no method given); R1/R2 scarcity and settlement-factor overlap; condition mapping (Good/Fair split); three exploit observations (free tiny-item round trip, splitting, cross-market arbitrage). No number changed. Historical catalogue applicability remains a separate pending decision.

## Governing principle: GM Authority and Mechanical Consistency (creator, 2026-12-06 11:27)

Recorded as a standing audit criterion for Core, Signal Lost and Dead Zone: standardized defaults; GM discretion; exceptional overrides; consistency; player transparency; minimal administrative burden; software independence; **GM authority is never a substitute for incomplete mechanics, missing tables or undefined procedures.**

Effect on the audit: every BLOCKED scenario (S3b SL/DZ starting funds, S4 uncatalogued `CT-` tools, D4 reference prices) and every rule that leaves a value to "the GM" is now a defect to close, not an acceptable gap. A scan of rule files found 28 files with GM-discretion phrasing (5 hard "GM sets/decides" lines in Rules and Mechanics); a classification of each as legitimate override or missing default is pending. No canon changed.

## Block 5c: amendment-history survey (2026-12-06)
Scope: Rules/, Mechanics/, Resources/GM-Support/, Resources/Reference/ and the World setting, equipment and character documents. Method: headings naming supersession, history, audit, reconciliation, regression, verification, correction, closeout, decision, ruling, approval or amendment, then a read of each candidate. Rule per creator direction 2026-12-06: archive only genuinely superseded material, preserve provenance, and keep every amendment that is still mechanically applicable.
- **Archived verbatim (3 moves, each with a recorded hash and a preservation test):** F21 superseded roll-high calibration and reconciliation audit (MV-01); EQUIPMENT-CATALOGUE historical research ledger and historical verification note, both self-labelled superseded by the estimation policy (MV-02); MANUAL-CHARTS retired CCDD-19 global eligibility matrix, self-labelled historical and not applicable (MV-03).
- **Reviewed and left in place:** verification-status and reference-verification sections (F18, F25, F08 structural audit, F07.2 numerical fixtures, F21 regression notes) because they record checks and fixtures that tests still cite; reconciliation sections that state current rules (F07.2 controlling references, F18 unified financial procedure, OCCUPATION-PACKAGES prerequisite closure); the approved equipment decisions in EQUIPMENT-CATALOGUE (FW-020 chambering, ammunition and armor reconciliation, specification and compatibility closeout, release-scope decision), which are active approved rules even though they began as amendments.
- **Open question for the creator:** whether the equipment closeout sections of EQUIPMENT-CATALOGUE (about 240 lines) should later be consolidated into the rule documents that own them. Not done: it would be a restructure of approved content and is not routine.

## D14 log (fall boundaries, 2026-12-06)

- **Status: VERIFIED (mechanical), editorial convention reported.** Owner document: `Mechanics/Combat-and-Health/F13-Damage-Injuries-and-Recovery.md` (single source; the archived draft `CRJSWX-COMBAT-SUBSYSTEMS-DRAFT.md` has the same bands and no endpoint rule, so amendment history cannot settle exact 4, 8 and 12 m).
- Fix: F13 now has an exact band table. A band includes its lower distance and excludes its upper, except 12–20 m which includes 20 m. This follows the source wording ("under 2 m", "over 20 m"). No harm value, profile or progression changed. Feet are shown for reference; metres govern.
- Consequence to report: an exact boundary distance falls in the higher-harm band (for example exactly 4 m is High). The alternative (upper bound inclusive) would be gentler; it was not chosen because the source wording points the other way. Reverse by editing the table and test only if the creator prefers it.
- Verification: scenario C7b is now a PASS over every 0.1 m step from 0 to 30 m; mutations M30 and M31 (double-assigned and unassigned boundary) are caught; Players Handbook outline 14.4 updated (the over-20 m rule exists in F13).
- Measurement note: falls are the only metre-based rule in F13; inventory and the approved agriculture design use US customary units. Not changed; feet equivalents added as reference. Revisit during the agriculture and unit-consistency pass.

## D1 log (starting wealth, 2026-12-06)

- **Status: CORRECTED (rule text), one proposal open.** F18 now states $2,500 / $1,500 / 100 BVU, kits not deducted, no new allowance on era change. F07.1, F07.2 and PHB chapter 12 point to it; DESIGN-NOTES decision-log line marked superseded. Scenario S3b (Signal Lost) is PASS; the Dead Zone check is split out as S3c (BLOCKED on D13 anchor prices).
- Open for creator review: the unspent-BVU record (F18, marked proposed): one balance in quarter-BVU steps, no cash/bank split.
## D13 log (BVU anchors, 2026-12-06)

- **Status: REQUIRES CREATOR DECISION.** Proposal `D13-BVU-ANCHOR-PROPOSAL-2026-12-06.md`: 31 anchor items priced from the catalogue's own relative-value ladder with one scale constant K = 4, a salvage rule reusing existing values, merchant capacity defaults (40/80/120 BVU per week) and the resulting arbitrage bound (20.00 BVU per merchant per week). Generator `tools/integrity/bvu_anchors.py`; test `tests/canonical-integrity-bvu-anchors.test.mjs`.
- Findings: 57 of 121 Dead Zone kits contain items with no Dead Zone points (cannot be priced until catalogue reconciliation); services and labor have no points. Scenario S3c stays BLOCKED until K and the table are approved.

## D13 revision log, block 1 (creator direction 2026-12-06 13:15 ET; applied 13:5x)

- **Status: APPLIED (reference-scale and salvage/capacity rules); open items listed.** K = 4 recorded approved as the baseline reference scale; the long-gun statement corrected (affordable at Normal but consumes the entire 100 BVU allowance; unaffordable at Limited Supply or worse); 1 BVU recorded as the reference value of a standard adult daily food ration, with no nutritional bookkeeping and F20 daily demand unchanged; unspent Dead Zone BVU recorded as an accounting representation in F18.
- Salvage: the weight-based fallback is rejected; replaced by the component-based procedure (`tools/integrity/bvu_salvage.py`, `tests/canonical-integrity-bvu-salvage.test.mjs`, mutations M39-M41). The mapping of check degree to recovered grade uses only existing D4 grades and is marked proposed (P).
- Merchant capacity 40 / 80 / 120 approved as adjustable weekly purchasing expenditure capacity with one running total per proprietor, refusal, no subdivision and a seven-day refresh.
- D5 guard: BVU is Dead Zone only; Signal Lost starting funds stay dollar-based (tested by M41). Shared market procedures must remain currency-neutral.
- Open dependencies (not creator questions): labor-day model (next block), 57 unpriceable Dead Zone kits then S3c, BVU references for crafting material ids, per-item component records.

## D13 revision log, block 2: labor-day model (2026-12-06)

- **Status: APPLIED; rates unchanged.** Labor-only baselines 2 / 3 / 5 / 8 / 12 BVU per labor day recorded in `D13-LABOR-DAY-MODEL-2026-12-06.md` and F18 (Dead Zone only). Mapped to competency levels I–V (proposed (P) mapping); one labor day = eight labor hours (F21 labor-hour unit; not an entitlement under F11); hourly and fractional valuation; one engagement is one transaction (hourly sub-transactions inflate pay, tested); labor never added to finished-item prices; materials, consumables, equipment, facility and transport separate.
- Validated against subsistence, equipment affordability (days of labor) and merchant capacity. **Reported balance concerns (no change):** equipment cheap relative to labor (availability and capacity are the real limiters); one skilled worker's weekly wage nearly fills a 40 BVU merchant; starting funds may be generous against unskilled earning power. **Not yet validated:** agriculture, livestock, production costs (no Dead Zone yields or recipes in canon); Dead Zone monthly finances have no BVU form yet.
- Tests and mutations: `tests/canonical-integrity-bvu-labor.test.mjs`, M42–M43.

## D13 revision log, block 3: the 57 unpriceable Dead Zone kits (2026-12-06)

- **Status: RESOLVED PROVISIONALLY; one confirmation requested.** All 121 Dead Zone kits now have a reference valuation at K = 4 (min 32.00, median 53.00, max 90.50 BVU; none reaches the 100 BVU funds; kits remain free). 64 kits price entirely from the Dead Zone catalogue; 57 also use nine archetypes the Dead Zone product set omits (EQ-052, 064, 091, 130, 132, 133, 134, 135, 137), valued only through named functional equivalents in `D13-DZ-KIT-ARCHETYPE-RESOLUTION-2026-12-06.json` (proposed; no placeholder prices, no dollar basis, no silent substitution). Authority and era checks: no unknown items, no duplicates, no kit lists an unavailable item; EQ-052 is a genuine omission (Common in the Dead Zone).
- S3c re-run: BLOCKED to **FLAG** (provisional pass). Tests `canonical-integrity-dz-kits`, mutations M44-M45.
- **Reported, not changed:** 76 kits include items coded Rare and all 121 include items coded Restricted in the Dead Zone, so free kits grant goods an ordinary buyer could not purchase (27 include a laptop). Referred to the occupations block.
- **Creator confirmation (consolidated report):** the nine functional equivalents and ingesting the nine archetypes into the Dead Zone product set.

## R11 reconciliation (2026-12-07)

PR #42 compared with the definitive Core catalogue: see `R11-CATALOGUE-RECONCILIATION-2026-12-07.md`. Stock fills are not adopted (price-derived; blocked on D5); Dead Zone codes discarded; the 1,244 availability fills wait on creator approval of five category rules. #42 stays open and unmerged. Mutations M46-M47.

## D5 log: Signal Lost market procedure (2026-12-07)

New `Rules/World-Systems/F18C-Signal-Lost-Market-Procedure.md` (Proposed, dollars only): market state from route and local supply, price factors x1 / x3 / x10 inside the F18 ranges, per-cycle purchase limits, merchant buy at 75% by condition, one rounding, GM worksheet. F18 and F18A now point to it. Reference arithmetic `tools/integrity/sl_market.py`; mutations M48-M51 (M50 guards BVU out of Signal Lost). Carried-over proportions (75%, condition factors) and all numbers are proposed for creator review.

## R11 availability applied (2026-12-07)

Creator decision 2026-12-07 applied: category defaults written to the 1,244 EXP products as Proposed with category, rule and source (`tools/integrity/r11_classify.py`, catalogue `availability_rules`); Dead Zone codes discarded; stock untouched. Mutations M52-M53; M46 retargeted.

## D5 amendment (2026-12-07)

F18C amended under the creator decision: five approved market states (x0.75 / x1.00 / x1.25 / x1.50 / x2.00) plus Unavailable, 4x4 route and local-supply matrix, x3 and x10 kept as exceptional crisis options, category-specific limits replacing the universal 4 and 1, 75% merchant rate as adjustable baseline with demand, funds and anti-exploit bounds; F17, F17A, F18, F18A references reconciled. Mutations M48-M50 retargeted, M54-M55 added. Not touched: GM-10 and GM-12 handbook-support files still quote the older x2-5 and x5-20 ranges (handbook scope, frozen).

## D13 verification block (2026-12-07)

Creator decisions applied: nine kit mappings verified as reference-value anchors only (three re-anchored: EQ-064 to EQ-055, EQ-132 to EQ-038, EQ-133 to EQ-002; six confirmed; adding the archetypes to the Dead Zone catalogue deferred to the historical-catalogue block); kit statistics corrected (the catalogue-only range is now over the 64 fully catalogue-priced kits, 32.00-84.50; all kits min 32.00, median 55.00, max 101.00; two kits, Intelligence Gatherer and Technology Restoration Specialist, are valued at or above 100 BVU); this supersedes the figures in the D13 block 3 log (median 53.00, max 90.50). S3c re-run: still a FLAG (kits are free, a kit at the funds is a balance observation; only an unresolved item fails). 76 Rare, 121 Restricted and 27 laptop kits remain for the occupation reconciliation, not removed. Salvage framework amended (extraction, quantity and damage decided by the degree; undamaged components keep verified condition; cap is the item reference at New; one dismantling per item); labor mapping, eight-active-hour unit, fractional valuation and rounding recorded as approved; Dead Zone monthly finances and living expenses recorded as unresolved. Mutations M39 retargeted, M56-M60 added.

## Historical Dead Zone catalogue applicability (2026-12-07)

Creator decision applied: one authoritative Dead Zone catalogue filtered by campaign year (new F17B, Proposed; `tools/integrity/dz_history.py`). Only the 78 approved settlement founding years are used (21/18/12/9/7/4 founded 2046-2051, 7 before the era); exact boundaries and 2046-2051 representative years verified; branches need their settlement and their chain founding settlement. No date invented: 15 chain founding dates, 176 local-item production starts and 3 product-class transition dates registered in `DZ-CHRONOLOGY-GAPS-2026-12-07.md` for Global History. The nine omitted archetypes are not yet added to the catalogue: their products need eligibility metadata that canon does not establish (the pricing, commerce and listing records mirror source files), so that step stays open pending a creator decision on how to date them. Mutations M61-M62.

## F28 and Resolve reconciliation (2026-12-07)

N-010 post-merge reconciliation done: 15 manifest pins were stale (F07.1, F07.2-12, F13, F18, F18A, F21, F28, F28A, F28B and R01-R06); each owner change was checked against the options that cite it (D1 funds, D14 fall bands, F18B and D13 pricing, F21 history move) and the pins refreshed; R01-R06 re-pointed to their rule owner. Stale F28 text corrected (starting funds by era, Signal Lost scarcity now F18B). Manifest version stays 1.0.3 (a software contract); `tools/integrity/f28_manifest_refresh.py` and a currency test keep pins honest. N-012: F28B Forgiving dial no longer switches the proposed Resolve module on by itself; F28A section 5.6 closes scene, accepted-complication, timing, stacking, persistence and Team Resolve gaps (all Proposed, off in every preset); reference-model test `canonical-integrity-resolve`. Mutations M63-M65. Resolve itself still needs playtest and creator approval of its numbers.

## Nine omitted Dead Zone archetypes (2026-12-07)

Creator direction applied: the nine archetypes are in the definitive Dead Zone catalogue section `referenceArchetypes` with identity, reference valuation (anchor only), historical eligibility (pre-collapse existence established from the 2026 Core catalogue; Dead Zone acquisition and new manufacture unresolved, no date assigned), no stock, no supplier and no ordinary marketplace acquisition; ownership and scenario provenance preserved. They are not in `products` because the H05 audits require every product to be stocked by an inventory and assignment to suppliers is forbidden; promote once eligibility is resolved. Nine archetype dependencies added to `DZ-CHRONOLOGY-GAPS-2026-12-07.md` for Global History. Mutations M67-M69.

## Occupation kit holistic review (2026-12-07)

All 121 Dead Zone kits reviewed (`tools/integrity/dz_occupations.py`, report `DZ-OCCUPATION-KIT-REVIEW-2026-12-07.md`): 76 with Rare, 121 with Restricted, 27 with a laptop, 2 at or above 100 BVU (provisional). No item removed; kits stay free; S3c stays FLAG. Findings (proposed): 53 kits with a cross-skill item, 44 kits whose electric items depend on external power, three flexible occupations without a baseline competency. Dependencies handed to the crafting and power reconciliation. Tests 706, mutations M70 to M72 caught.

## S4 dependency analysis (2026-12-07)

S4 blockers identified exactly (`tools/integrity/crafting_s4.py`, `S4-DEPENDENCY-RESOLUTION-2026-12-07.md`): 12 specialist `CT-` tools block 26 recipes (all carry the placeholder availability "GM-established"; one has an adequate catalogued equivalent) and CR-BP-045 has no competency. Resolution proposed (add the tools as Proposed records with R11 category availability; remove or assign CR-BP-045). S4 stays BLOCKED pending creator approval of D10 and D11.

## D10 and D11 applied (2026-12-07)

Creator approvals applied (D10-D11-CRAFTING-RECONCILIATION-2026-12-07.md): 3 candidates consolidated to catalogued ids (CT-008 to EQ-128, CT-009 to EXP-1376, CT-013 to TL-0064 plus EXP-1430), 13 added as Proposed records in `specialistCraftingTools` with R11 category availability, candle making mapped to DZ-G-096 (no new competency). S4 structural check now PASS (50 of 50), explicitly not a completeness claim. The earlier S4 analysis record is superseded. Open: eligibility dates for the 13 tools (gap), materials and gameplay validation (next block).

## Cross-skill kit validation (2026-12-07)

All 53 cross-skill kits validated individually (`tools/integrity/dz_cross_skill.py`, `DZ-CROSS-SKILL-KIT-VALIDATION-2026-12-07.md`): 160 cross-skill items all justified, references canonical, no era or duplicate problems, no kit near funds. Six kits have an individual deficiency (O-080, O-222, O-225, O-247, O-335, O-342); corrections are proposed and await author approval because the kit file is author-approved and regenerated from the catalogue. One clarifying line added to STARTING-INVENTORIES.md: ownership confers no competency. Decision log: creator approved cross-skill kits in principle (2026-12-07).

## Crafting materials reconciliation (2026-12-07)

Block A (`tools/integrity/crafting_materials.py`, `CRAFTING-MATERIALS-RECONCILIATION-2026-12-07.md`): 85 materials, 85 packages and 50 recipes reconcile (units, cost arithmetic, outputs, labor, competencies, tools; no circular chains). 170 placeholder availabilities ("GM-established") replaced by R11 category availability (Proposed). Open: DZ BVU reference values and component records for materials, 38 unused materials, playtest of recipe numbers, historical eligibility. Not declared complete.

## Agriculture (2026-12-07)

Block B audit: no season calendar, yield, spoilage or ration conversion existed anywhere in the rules (F20 states only the accounting). Added **F20A Agricultural production procedure, Proposed** (D2 option a) with a reference model (`tools/integrity/agri_model.py`): a plot is 24 worker-days for 120 rations, one harvest per year, loss fractions by storage class, abstract livestock. Executable and internally consistent; balance finding: a two-worker household of four uses 364 of 365 available days. All numbers need creator approval; ration BVU anchor still undefined. Competencies and equipment verified to exist. Not declared complete.

## Creator acceptance and open items (2026-12-07, 04:31Z)

Accepted at current documented validation status: D10, D11 and the crafting materials reconciliation; the 47 clean cross-skill kits. Retained as **Proposed** (not promoted to the canonical product catalogue, wording corrected in the catalogue section): the 13 specialist crafting tools. Decision table for the six deficient kits: `DZ-KIT-CORRECTION-DECISIONS-2026-12-07.md`; no kit record modified pending approval.

**Explicitly open, not resolved by structural testing or arbitrary values:** (1) Dead Zone BVU reference values and component records for the 85 crafting materials; (2) gameplay validation of the 50 recipes (difficulty, labor, quality, coverage) by table playtest; (3) the ration unit's BVU anchor and the F20A agricultural numbers (agriculture block); (4) campaign-date eligibility of the 13 tools and the materials. Validation levels are kept distinct: structural (data resolves), mechanical consistency (arithmetic and rules agree), substantive gameplay completeness (needs playtesting and author judgement); only the first two have been exercised.

## Property (2026-12-07)

Block C audit: capacity, upkeep, decay, service rating, review interval and demand mechanics exist and reconcile (reference model `tools/integrity/property_model.py` reproduces them and checks their sources). Gaps found: F22A gives no acquisition procedure ("The GM approves any starting asset" is a GM-authority placeholder), no rent or price, and construction labor hours per facility type are undefined (D7). Added **F22B Property acquisition and operating costs, Proposed** (custody, lease, purchase at replacement cost, construction; dollars for Core and Signal Lost, BVU or labor for Dead Zone; no conversion). Open: all F22B parameters need approval; facility construction hours and service-unit conversions (D7); integration with crafting workshops and agricultural plots is stated, not playtested. Not declared complete.

## D15 disclosure (2026-12-07)

Block D (`tools/integrity/disclosure_surfaces.py`, `D15-DISCLOSURE-RECONCILIATION-2026-12-07.md`): the existing gate passes; a wider lexical audit (all extensions, PDF text, paths, variants, GM-link ratchet of 11 references in 5 files, all 21 GM-classified files gm_only) found no leak and no growth. EX-06 to EX-15 remain under_review: classification belongs to the creator and the Global History owner (recommendations recorded, nothing decided); PR #50 stays suspended. Not covered: semantic disclosure, built handbooks, website and software runtime output. Not declared complete.

## Proposed-document classification (2026-12-07)

Block E (`tools/integrity/proposed_classes.py`, `PROPOSED-DOCUMENT-CLASSIFICATION-2026-12-07.md`): 68 documents classified individually: 9 approved canonical (approval recorded in their own headers), 6 require reconciliation, 46 require author approval, 3 superseded (legacy catalogue files per the authority index), 0 rejected (no creator ruling), 4 reference-only. Nothing promoted. Findings: two documents are both named F18B; CRAFTING-RECIPES-CORE.json header is stale; the glossary must track new Proposed rules once approved. Unresolved author decisions remain in this register and the creator-decision briefs.

## Approved kit corrections applied (2026-12-07, 05:05Z decisions)

Applied as a separate PR (`tools/integrity/kit_corrections_apply.py`): O-225 Beekeeper EQ-125, O-222 Dairy Farmer EQ-124 and O-335 Teamster EQ-124 listed as shared access (not carried); O-247 Community Safety Inspector adds binoculars EQ-082 (Dead Zone Restricted, 70 to 82.5 BVU, totals regenerated: 234 oz, $253 to $780); O-342 General Laborer and O-080 Livestock Healthcare Practitioner unchanged. No specialist tool is in any kit. Verified against the decision table: all six approved options match Option A of the table; no discrepancy in the corrections. Note: the earlier chat summary grouped O-342 and O-080 as "no change", which read as five kits; the decision table has six. **The sixth kit, O-080, stays an open decision** (deficiency: no catalogued veterinary or animal-handling archetype; options: no change, or carry a feed bag EQ-124; recommended: no change until a canonical item exists). Format note: the kit record lists ordinary shared access as inline items in the markdown table (existing convention for EQ-118).

## F20A revision for approval (2026-12-07)
Creator rejected the 364-of-365-day model. Revision 2 separates worker-days from calendar days (266 usable, 160 productive per worker-year), models three staple crops, human/animal/machine labor, four conditions, and six scenarios. Report: Development/Audits/F20A-REVISION-FOR-APPROVAL-2026-12-07.md. Status: PROPOSED; parameters tagged ASSUMPTION await creator approval. Verification: 732 node tests pass, 101 mutations 0 unexpected. Still open: material BVU valuation, recipe gameplay validation, ration BVU anchor, specialist tool campaign-date eligibility, F20A approval, O-080 decision.

## Independent property audit (2026-12-07)
Report: Development/Audits/PROPERTY-AUDIT-2026-12-07.md; evidence tool tools/integrity/property_audit.py. 11 findings (P1 to P11); most consequential: upkeep of 10% of construction labor per month equals the build labor in 10 months (P3), construction ladder capped at 1,200 hours with no facility mapping (P2/D7), and zero building-material products in the market catalogues (P4). No rule text changed, no anchor introduced, no valuation resolved. All findings open.

## F20A assumption table and consecutive-year verification (2026-12-07)
Author accepted the worker-day method in principle; F20A stays Proposed. Added gross versus usable rations (loss split into processing and storage, totals unchanged), eight consecutive-year sequences with a non-negative store and 10% carry loss, and one-at-a-time sensitivity. Corrected the earlier recovery figures (1.4 years, -117) which used a debt model: shortfall is unmet need; one poor year leaves 409 of 1,460 rations unmet; two normal years rebuild a covering store. Most sensitive parameter: the unfavorable multiplier (0.60). Table: Development/Audits/F20A-ASSUMPTION-TABLE-2026-12-07.md. Final approval not requested yet; open: ration BVU anchor and hunger consequences.

## Property maintenance interval (2026-12-07)
Author decision: replace the monthly 10% with an annual 10%. Added Rules/World-Systems/F22C-Property-Maintenance-and-Deterioration.md (Proposed; DESIGN-NOTES 8.4 not edited), separating routine maintenance, consumables, deterioration, damage repair and major renovation; seasonal distribution sums to, and never multiplies, the annual requirement; deterioration assessed yearly. Economic model recalculated in property_model.py: a 400-hour facility needs 40 hours a year (was 40 a month, a factor of 12); illustrative monthly lease falls from 17.08 to 3.33 BVU. P3 stays open pending approval. F22B lease formula approval remains deferred until construction costs (D7), materials and valuation reconcile.

## D7 construction ladder extension and facility mapping (2026-12-07)
Author approved development only. Added Mechanics/Crafting-and-Construction/F22D (Proposed; DESIGN-NOTES 7.4 not edited): ladder scales 8 to 10 (3,000 / 8,000 / 20,000 hours), 14 existing facility types mapped by area x 2.0 hours per sq ft x complexity factor (BLS 1969 mechanized 0.82 cited for comparison), with existing competencies G-041..G-050, DZ-G-050/051, DZ-P-001, existing materials MAT-001/002/003/006/012/016/018/035/046/047/048/049/050/077 and existing tools. 11 of 14 facilities exceed the approved 1,200-hour ceiling. Gaps reported, not filled: roofing, insulation, glazing, pipe and wire, sanitary fittings, structural steel sections, cement or lime binder, ventilation; scaffolding, hoist, formwork, crowbar, mattock, trowel, plane; utilities have no mapping; service-unit capacity per facility conflicts with D7 option (a) and stays open. Consequence: a family house is up to 3,000 BVU labor-only at level V wage versus 100 BVU starting funds. All areas, factors and scales are ASSUMPTIONS awaiting approval. Evidence tool: tools/integrity/construction_ladder.py.

## Minimal ownership and claim procedure (2026-12-07)
Added Rules/World-Systems/F22E-Ownership-and-Claims.md (Proposed): basis of holding recorded as one line (title, lease, custody, possession, recognized claim); title, access and use kept separate; Core conventional title, Signal Lost title persists with access or use suspended by emergency restrictions, Dead Zone possession, recognized claims, negotiated transfer, abandonment after one maintenance year without maintenance or contact (F22C), and a three-step claim ladder (agreement, settlement ruling using existing attitudes, GM adjudication). No new dice, prices or numbers; no deed, tax or insurance mechanics. Closes audit finding P6 as a proposal only; approval pending.

## Construction materials reconciliation and O-080 requirement (2026-12-07)
Author opened a dedicated block. Audit only: Development/Audits/CONSTRUCTION-MATERIALS-RECONCILIATION-2026-12-07.md, tools/integrity/construction_materials.py. Of 14 needs, 7 are covered by existing records, 2 partial (binder, structural steel sections), 5 are gaps (roofing, insulation, glazing, pipe and wire, sanitary fittings and ventilation). Corrected F22D to include existing sand, gravel, paint, hinge and mild steel records found in this reconciliation. Duplicate and definition conflicts guarded (ceramic glaze is not glazing; detachable cable is not building wire; one binder and one steel family). Units: only oz, fl_oz and count exist; framing for one house is about 3,450 reference softwood packages (NAHB 15,000 board feet, assumed 2.3 lb per board foot), so reference packages are unsuitable for construction. No market product is a construction material. No records created, no prices derived, material BVU valuation still open. O-080 recorded as unchanged with the missing veterinary and animal-handling equipment archetype logged as an outstanding catalogue requirement; proposed equipment must be approved before any kit change.

## F22B lease validation (2026-12-07)
Author deferred approval of the lease formula until costs, upkeep, valuation and materials reconcile. Validated against four Dead Zone examples (family house, restaurant, barn, industrial hall) with Proposed F22D hours and F22C upkeep: Development/Audits/F22B-LEASE-VALIDATION-2026-12-07.md. The formula is a constant 20% of replacement cost a year, cannot distinguish uses, makes upkeep half the lease, and costs a level III worker 45% of usable days for a house; replacement cost is a labor-only lower bound; Core and Signal Lost cannot be computed (no wage, material or land anchor). F22B lease formula remains not approved; four options recorded, none chosen.

## Comprehensive audit (2026-12-07)
Development/Audits/COMPREHENSIVE-AUDIT-2026-12-07.md with evidence tool tools/integrity/comprehensive_audit.py. Verdict: not complete. 71 documents classified (9 approved canonical, 49 awaiting author approval); 19 paper scenarios 16 PASS, 3 FLAG (C5b, C9a, S3c); disclosure scan 440 files, no leaks, EX-06 to EX-15 under review; two GM-authority placeholders remain (F22A starting-asset wording; 173 Dead Zone local candidates), the second needs an author decision; no human playtest has been run. All findings stay open.

## Final mechanical reconciliation, step A1: F22C and F22E amendments (2026-12-07, author decisions)
F22C: annual 10% labor-only maintenance, seasonal distribution and annual assessment approved; deterioration thresholds amended (100% none; 50% to under 100% carried as backlog; under 50% one step) with a Proposed backlog and recovery procedure (hours credited once; backlog limit of one full requirement forces a step; one step a year; renovation, transfer and re-recording never clear backlog); small residences covered by the F20A household maintenance allowance. F22E: bases of holding and era procedures approved; abandonment is grounds for a claim after one full year without contact, occupation or maintenance, not automatic extinguishment; legitimate absence weighed; settlement authority recognition required where it has jurisdiction. F22B text now cites the annual interval. Approved source text in DESIGN-NOTES 8.4 is reconciled in the next verified step. Approval register not yet promoting F22C or F22E because their Proposed sub-procedures await approval. Mutations M108 and M112 updated; M122 to M125 added.

## Step A2: DESIGN-NOTES 8.4 reconciled (2026-12-07)
After F22C and F22E amendments were verified and merged (PR 103), DESIGN-NOTES 8.4 upkeep was amended to the annual, labor-only interval with the author's deterioration thresholds, keeping the original wording in the amendment note for traceability. GAP-REGISTER carries a superseded note; F22 carries a pointer to F22C. Audit finding P3 is resolved by author decision; the F22C backlog procedure still awaits approval.

## Block B — F20A conversions, livestock, shortage link (2026-12-07)
Approved reference parameters recorded (F20A header, assumption table). Proposed: production/ration/sale-unit conversion table from catalogue energy bases (26 food items without an energy basis left unconverted); shortage handling reusing F20 counters (poor year 409 of 1,460 rations unmet, an even spread reaches critical in 75 days, so no new hunger system and shortages are not debt); livestock defaults for five animals (feed, water, care, mortality, reproduction, seasons, underfeeding). Findings reported, not changed: catalogue prices potatoes (4.29 BVU per ration-equivalent) and eggs far above grain (1.33). Tool: tools/integrity/agri_reconcile.py; test: canonical-integrity-agri-reconcile; mutations M127-M132. Open: energy basis for unconverted foods, approval of 5a/5b/6.

## Block C — F22D crew valuation, era mechanization, infrastructure (2026-12-07)
Approved scales/mappings recorded. Proposed (F22D section 6): mixed-crew wage (15% lead, 35% skilled, 50% labor; family house 1,525 BVU against the 3,000 all-specialist bound), era factors Core 0.41 (BLS ratio) / Signal Lost 0.70 / Dead Zone 1.00, site factors and curing days, eight infrastructure labor rates. Finding: DESIGN-NOTES 7.4 generic size classes (clinic 2,000 h) differ from the approved clinic mapping (4,500 h); pointer added, approved rows unchanged. Tool construction_crew.py; test canonical-integrity-construction-crew; mutations M133-M139.

## Block D — function-specific facility capacities (2026-12-07)
Universal one-unit-per-facility rejected by the author. F22F (Proposed): ten functions with units (approved units kept: water/sanitation/food 10 people-days, patient, 5 students, worker-station; storage, power, livestock housing, residential, transport proposed), installed vs operational capacity, rule operational = min(installed x condition x operating time, staffing, inputs), 0 without needed utility, simple default plus optional detail, installed units for the 14 mapped facilities, F22A clinic example reproduced (10/6/4 -> 4). DESIGN-NOTES 8.4 not edited. Tool facility_capacity.py; test canonical-integrity-facility-capacity; mutations M140-M146. Open: densities, staffing ratios, storage and livestock conversions.

## Block E — F22B valuation and rental reference procedures (2026-12-07)
Universal lease formula rejected and withdrawn from F22B. F22G (Proposed): reference procedures from F22D hours (mixed crew, era), F22C upkeep, F22F capacity, F18B market states, F20A yield, approved DZ BVU wages and F18A income bands as Core/SL dollar wages (no conversion). Labor-only lower bounds until material unit values exist (sensitivity shown). Validated on residential, commercial, agricultural, industrial, workshop. Findings: Core labor-only rents are a floor, DZ land use value 144 BVU/acre/yr exposes the ration-versus-wage ratio, industrial hall rent exceeds one household. Tool property_valuation.py; test canonical-integrity-property-valuation; mutations M147-M154.

## Block F — construction materials, trade units, equipment, DZ BVU (2026-12-07)
Author-authorized families added as Proposed forms (17: MAT-086..102) in CONSTRUCTION-MATERIALS-FAMILIES.proposed.json (generated, test compares committed data to fresh output), documented in F22H. Reuse first: existing MAT records and DZ-LOCAL valuations (glass, wire, scrap steel, tarpaulin, pulley wheels), crowbar EQ-034. Trade units by dimension and density, net vs shipping mass, bulk vs small packages. DZ BVU from existing catalogue valuations or labor content at approved wages (calibrated to catalogue: plank 6.7 h). Six construction equipment records proposed. Finding: a 1,000 sq ft DZ house takes off at 3,300 BVU materials (1,800 without wiring) vs 1,525 labor, so F22G labor-only rents are a floor; wire valuation (1 BVU/ft) flagged. Open: Core dollar package prices, DZ date eligibility, merge into approved materials file. Tool construction_material_families.py; mutations M155-M162.

## Block G — O-080 veterinary archetype proposal (2026-12-07)
Proposed EQ-146 Veterinary and animal-handling kit (96 oz, animal-specific restraint/hoof/dosing/dressing items, C/C/Ra, DZ labor-content 8.12 BVU), reusing EQ-055/060/064/065/045 by staying in the kit, no medication, no feed bag. Kit option A (add, 294 oz, 60.12 BVU, recommended) or B (no change) submitted for approval; approved O-080 kit unchanged and catalogue untouched. Tool vet_archetype.py; test canonical-integrity-vet-archetype; mutations M163-M170.

## Block H — Dead Zone local candidates: assessment and activation (2026-12-07)
The 173 candidates stay a distinct class (no R11 defaults); classification (resource basis, capability, making, seasonality, channel; historical eligibility unresolved for all, F17B gap) is separate from availability (assessed per settlement and campaign year on seven factors; states active candidate/latent/not shown/unresolved/excluded; activation creates no stock, price or date). The unrestricted placeholder "production and actual availability remain GM-established" is replaced in the catalogue and commerce-channels.proposed.json (173 each) by a reference to F17C; GM authority kept within canon with recorded evidence. Reference run: 78 settlements x 173 items. Two items keep an unresolved basis (Repair materials, Wash basins). Tool dz_local_candidates.py; test canonical-integrity-dz-local-candidates; mutations M171-M177; comprehensive-audit placeholder check retargeted (M120). Open: seven factors, keyword rule, settlement resource data, production dates.

## Block I — housekeeping and consolidated registers (2026-12-08)
Duplicate F18B resolved: Signal Lost market procedure renumbered F18C (about 20 files updated; F18B stays financing). Stale CRAFTING-RECIPES-CORE header corrected (50 proposed; D8 pending). Rule index now carries a Proposed rule reference table and states that F22 applies in every era; the F22 family's two-folder storage is documented, files not moved. New finding: F17A is also a duplicate id (carry capacity vs availability codes), recorded as DR-25, not renumbered without approval. Individual review of all 57 documents awaiting author approval (approval_review.py). Human playtest register (nothing conducted). Consolidated decision register (25 rows). Classification now 77 documents: 9 approved canonical, 4 require reconciliation, 57 await author approval. Tests canonical-integrity-housekeeping-registers; mutations.

## Block J — paper-play verification, audit re-run, readiness (2026-12-08)
Ten paper-play scenarios across Core, Signal Lost and Dead Zone (agricultural year, construction, property acquisition, maintenance, local candidate availability, Signal Lost transaction, clinic capacity, materials): 8 PASS, 2 FLAG (Core labor-only rent is a floor; material take-off depends on open wire valuation and Core prices), 0 FAIL. Readiness assessment keeps six levels separate (canonical completeness not complete; consistency with open findings; structural passing; playtest readiness partial; playtest validation not started; publication not ready). Remaining findings register: 20 open items. Tool paper_play_eras.py; test canonical-integrity-readiness-2026-12-08; mutations.
