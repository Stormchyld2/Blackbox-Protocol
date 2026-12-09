# Construction, upkeep and housing investigation (2026-12-09)

**Status: noncanonical investigation report. Nothing here is approved. No rule text, value, calculation, finding status or test expectation was changed.** Authority: the author's instruction of 2026-12-09 (investigation and decision proposals only). Baseline: main after PR #147 (f9dcabe), 13 blocking findings. Every number was read from a cited source, reproduced with an existing tool (`construction_ladder.py`, `construction_crew.py`, `property_valuation.py`, `facility_capacity.py`, `rent_reference_review.py`, `property_model.py`) or computed by the arithmetic shown. No price, labor multiplier or competency was invented. Wording marked **proposed** is not approved. RF-01, RF-08, RF-62 and RF-64 are not reopened.

## 1. Exact findings in scope (current register, all 13 blocking)
| Group | Findings | Where | Class |
|---|---|---|---|
| Construction competencies | RF-39, RF-40 | F22D 6.4a, DR-08 | Blocking (property chapters) |
| Construction size classes | RF-44, RF-45, RF-47 | F22D 6.5a, DR-09 | Blocking (property chapters) |
| Facility service capacity | RF-49, RF-50, RF-53, RF-54 | F22F 7, DR-10 | Blocking (property chapters) |
| Materials and upkeep in rent | RF-57, RF-58 | F22G 8, DR-11 | Blocking; block economic-system validation |
| Dead Zone housing affordability | RF-59, RF-60 | F22G 8, DR-11 | Blocking; block economic-system validation |
Separate dependency, **not counted among the 13**: **RF-95** (F22B permits financing a Core purchase; F18B has no real-property category). Related nonblocking findings that touch the scenarios: RF-07 (no Core dollar prices for the 17 F22H forms), RF-30 (restoration labor undefined), RF-31 (unusable property), RF-32 and RF-61 (wage inversion), RF-33 to RF-37 (era factors), RF-41 to RF-43, RF-51 and RF-52 (infrastructure and output defaults), RF-56 (productive cap never binds).

## 2. Canonical source authority
| Source | Class | Used for |
|---|---|---|
| DESIGN-NOTES 7.4 | **Approved 2026-11-25**, provisional calibration: ladder scales 1 to 7, generic size classes (Small 40 h crew 2, Medium 400 h crew 6, Large 2,000 h crew 12, Major 8,000+ h crew 30), stages, repairs (a quarter or half of making labor), "materials about half the item's reference price" (GM aid) | construction procedure |
| DESIGN-NOTES 8.4 | **Approved**: service units (one unit meets one day's need of 10 people for water, sanitation or food; one patient; 5 students; one worker-station), rating scale, labor capacity, upkeep (amended 2026-12-07) | capacity and upkeep |
| F22D sections 1, 2 | **Approved 2026-12-07**: scales 8 to 10, 2.0 h per sq ft, 14 facility mappings, factors | hours |
| F22D 6.3, 6.3a, 6.4a, 6.5a | Era factors, site factors and infrastructure rates **provisionally approved** (DR-07, DR-08, DR-09); section 6 otherwise Proposed | era hours, infrastructure |
| F22C | Annual 10% and thresholds approved; backlog approved (DR-05); household maintenance (section 5) Proposed; gaps RF-29 to RF-31 | upkeep |
| F22F | Framework approved (DR-10), values Proposed | capacity |
| F22G | Proposed; rent (DR-11) and wages (DR-12, RF-62 and RF-64 closed) provisionally approved; section 11 land quote approved decision | valuation and rent |
| F22H | **Proposed**, materials and equipment, Dead Zone BVU only, family-house take-off only | materials |
| F22B | Proposed; section 6 states real-property financing is not executable (RF-95) | acquisition |
| F18A | Approved 2026-11-30: one lifestyle covers "rent or mortgage, utilities", $1,400 to $15,000 | Core and Signal Lost housing cost |
Era applicability: construction hours apply to all eras with factors Core 0.41, Signal Lost 0.70, Dead Zone 1.00; rent and values are dollars in Core and Signal Lost and BVU in Dead Zone, never converted.

## 3. Reproduced calculations (family house, 1,000 sq ft, timber frame)
| Item | Core | Signal Lost | Dead Zone |
|---|---:|---:|---:|
| Construction hours (2,000 base x era factor) | 820 | 1,400 | 2,000 |
| Ladder scale read from era hours (F22D 6.3) | 7 (max crew 6) | 8 (max crew 8) | 8 (max crew 8) |
| Elapsed days at crew **8** (F22D 6.3a) | 12.8 | 21.9 | 31.2 |
| Elapsed days at the scale's own maximum crew, 820 / (6 x 8) | **17.1** | 21.9 | 31.2 |
| Labor-only replacement value (mixed crew) | $22,024 | $37,602 | 1,525 BVU |
| Annual upkeep F22C (10% of hours) | 82 h ($2,202) | 140 h | 200 h (152 BVU) |
| F22G cost rent per year (labor only) | $3,193 | not tabulated | 221 BVU |
| Cost rent with **no upkeep term** (value x 0.045 = 1/40 + 2%) | $991.08 | n/a | 68.63 BVU |
| Cost rent with materials equal to labor (value doubled) | $4,184.16 | n/a | 289.25 BVU |
| Cost rent with F22H materials 1,800 BVU (1.18x) | n/a | n/a | 301.6 BVU (F22G 8 says 302) |
Other reproductions: shelter hut Dead Zone 225 h, crew 4 (scale 6, level IV), 7.0 days; Core 92 h is scale 5 (max crew 3), 3.8 days at its own crew against 2.9 shown. Generic classes with the F22D factors (Small 40, Medium 400, Large 2,000, Major 8,000 h): Core 16, 164, 820, 3,280; Signal Lost 28, 280, 1,400, 5,600; Dead Zone unchanged. Warehouse storage: 38 units x 62.5 + 1,000 sq ft bay = 3,375 sq ft in 3,000 (112.5%); 32 units x 62.5 + 1,000 = 3,000 exactly.
Dead Zone housing (level 1, 2 BVU a day, at most 159.6 paid days = 319.2 BVU): rent 221 = 69.2% (as recorded, RF-59); rent with no upkeep term 68.63 = 21.5%; with materials equal to labor and no upkeep 137.25 = 43.0%; rent plus grain for one person 221.7% (RF-60). Like for like, rent of the five-person house plus five persons' grain is 831.6% of one level 1 wage. A farming household of four on 3.11 acres has surplus 1,752 − 1,460 = 292 rations (F20A 8): rent 221 is 75.7% of it, 68.63 is 23.5%; 224 spare level 1 days earn 448 BVU (F20B scenario 4), rent 221 is 49.3%, 68.63 is 15.3%.
Core ownership: labor-only floor $22,024 plus the land quote against $2,500 starting funds (8.8 times); at Skilled net $3,750 less Modest $2,600 the monthly remainder is $1,150, 19.2 months to save the floor alone; at Entry $2,200 less Poverty $1,400 it is $800, 27.5 months.

## 4. Construction findings (procedure walk, items 1 to 10 of the instruction)
| Step | Result |
|---|---|
| 1 Materials and quantities | Only the Dead Zone family house has a take-off (F22H: 1,800 BVU without wire, 3,300 with). Other facilities list material gaps only. Core and Signal Lost have **no dollar material prices** (RF-07), so no purchase cost can be computed beyond labor. |
| 2 Acquisition and pricing | Dead Zone BVU from catalogue or labor content (F22H, Proposed); Core and Signal Lost: nothing approved. |
| 3 Labor and wages | F22D 6.2 mixed crew (15% lead, 35% skilled, 50% general); Core and Signal Lost use the F22G 9a wage table (approved). RF-32 and RF-61 inversion stays nonblocking. |
| 4 Duration | hours / (crew x 8) plus curing (0, 7, 14, 28 days). **New inconsistency N-1:** F22D 6.3 reads the scale from era-adjusted hours, but the elapsed tables use the base scale's crew (Core house scale 7 allows 6 workers, tables use 8: 17.1 days against 12.8; hut scale 5 allows 3 workers). |
| 5 Tools and equipment | F22H lists equipment; scaffolding, hoist, formwork, mattock, trowel and plane are absent (F22D 3). No requirement rule ties tools to a project. |
| 6 Competency | Gate stated (one level short under supervision at -10). Infrastructure mappings incomplete (RF-39, RF-40). Skill is Construction (INT). |
| 7 Quality and completion | D100 per declared stage (stages mandatory from scale 8: site and foundation, structure, enclosure, services, finish), 7.4 outcomes and rework (a quarter of project labor). Executable. |
| 8 Eras | Factors exist; hours for **unmapped** structures undefined by era (RF-45); wall unmapped (RF-47). |
| 9 Consistency with valuations | Valuations are labor-only floors (RF-57); family-house value uses era hours and mixed crew. |
| 10 Executable at the table | Labor, time, competency and stages: yes. Materials cost: Dead Zone family house only; Core and Signal Lost need a recorded materials amount. |

## 5. Upkeep findings
- **Distinctions.** F22C separates routine maintenance, consumables, deterioration, event damage and major renovation (section 1); this is consistent and executable for facilities. Utilities have no cost rule (RF-53). Occupancy-related cost: none defined. Abandonment: F22E gives grounds for a claim after one maintenance year without maintenance; consequences of unusable property are undefined (RF-31).
- **N-2 (contradiction, bears on RF-58 and RF-59/60).** F22B 3, F22C 5 and DESIGN-NOTES 8.4 say a single-household residence up to the family house needs **no** F22C ledger and no separate upkeep charge (the household allowance of 60 worker-days a year, F20A, covers it). F22G section 4 nevertheless adds annual upkeep (152 BVU, 2,202 dollars) to the cost rent of the family house; upkeep is 69% of that rent. Which statement governs changes the Dead Zone house rent from 221 to 68.63 BVU.
- **N-3 (materials basis, bears on RF-57).** The approved 7.4 pricing aid says materials are about half the item's reference price. Read as materials equal to labor, it gives 289.25 BVU (Dead Zone house cost rent). F22G's 50%-of-labor sensitivity (255) is below both that and F22H (302 and 369).
- **RF-58 overlap.** F22C has five cost kinds including major renovation, which restores or replaces major parts and is not routine hours. F22G's straight-line depreciation (2.5% of value for a 40-year life) is the only term that can fund that renovation or replacement, and upkeep is routine maintenance, so the two can be distinct if the service life is stated to assume full routine maintenance. Nothing states it.
- **Double counting check.** F22C section 1 and 5 forbid counting an hour twice; the F22G rent counts upkeep once, and depreciation once. Event damage repair is declared as a share of construction hours "scaled by the damage" with no table (N-5, related to RF-30); 7.4 supplies a quarter or half rule for items only.
- **N-6 unoccupied building.** F22C 5 funds a small residence's upkeep from a household allowance; a vacant residence has no household, so no source funds R (82, 140 or 200 hours a year for the family house).

## 6. Housing findings
| Item | Finding |
|---|---|
| Acquisition | Land quote and starting-asset rules now exist (F22G 11, F07.1 7.1.13). Core owner purchase is cash-only because of RF-95; the F18A mortgage example has no origination rule. |
| Renting and occupancy | **N-4:** F18A lifestyle already includes "rent or mortgage, utilities"; no housing share is stated and no rule says when an F22G rent replaces the lifestyle housing component, so a Core leased dwelling cannot be charged without either double counting or an undefined split (F22A forbids charging twice). Core family house cost rent $266 a month against Modest $2,600 is 10.2%. |
| Affordability | Dead Zone RF-59 and RF-60 reproduced (section 3); household basis differs between rent (five persons) and grain (one). F20B and DR-26 (approved setting) say wage-only households are not assumed to support themselves and that production, trade and barter matter. |
| Utilities | Core: inside lifestyle. Signal Lost: utilities may fail by recorded event (F22B 4), with no capacity effect rule. Dead Zone: none. The zero-capacity rule needs a utility list (RF-53). |
| Capacity | residential unit = 200 sq ft per person; family house 5 persons; hut 150 sq ft counts as 1 unit (RF-50). No rule says what overcrowding does. |
| Condition and maintenance | F22C degraded half capacity; unusable consequences RF-31. |
| Signal Lost | Leases persist; F22E requisition moves access or use only. No housing availability procedure. |
| Dead Zone shelter | Custody, possession, claim ladder and leases exist (F22E, F22B); starting characters cannot buy (hut 125 BVU mixed crew against 100 BVU funds). |
| Starting assets and financing | Title-owned property excluded by default; real-property financing not executable (RF-95 dependency: owner-occupied purchase and F18A mortgages). |

## 7. Gameplay scenarios (E = executable, G = needs a documented GM decision, B = blocked by missing authority)
| Scenario | Result | Why |
|---|---|---|
| 1 Core residential construction (820 h) | **G** | Labor, stages and competency run; materials unpriced (RF-07); crew and days affected by N-1 (12.8 or 17.1 days). |
| 2 Signal Lost construction under shortages (1,400 h) | **G** | Same; material availability only by F22H codes and F18C market states; no dollar material prices. |
| 3 Dead Zone shelter hut (225 h, crew 4, level IV) | **E** | 7.0 days; labor 125 BVU mixed crew; materials partly catalogued. |
| 4 Routine maintenance, occupied residence | **E** | F22C 5 household allowance (60 worker-days); Core inside lifestyle. N-2 conflicts with F22G rent. |
| 5 Repairs after damage | **G** | Hours "scaled by the damage": no table for buildings (N-5). |
| 6 Household paying rent and utilities | Core **G** (N-4); Signal Lost **G**; Dead Zone **E** arithmetic, **B** for utilities (RF-53) | |
| 7 Owner-occupied residence | **E** after purchase for cash; **B** for financed purchase | RF-95 |
| 8 Unoccupied building needing upkeep | **B** | No funding rule for vacant residences (N-6); unusable consequences (RF-31). |
| 9 Dead Zone housing occupancy and payment | **E** for a lease and rent figure; **B** for affordability and occupancy limits | RF-59, RF-60, RF-54, RF-50. |

## 8. Cross-system contradictions
1. F22G rent includes residence upkeep that F22B, F22C 5 and DESIGN-NOTES 8.4 exempt (N-2).
2. F22G materials sensitivity (50% of labor) against the approved 7.4 aid (about equal to labor) and F22H (1.18x and 2.16x) (N-3).
3. F22D elapsed time at the base scale's crew against era-read scales (N-1).
4. F22B financing permission against F18B categories and the F18A mortgage example (RF-95).
5. F18A lifestyle housing component against F22G rent (N-4).
6. F22F minimum-one-unit rule against floor-area density (RF-50).
7. Generic 7.4 classes against F22D mappings and era factors (RF-44, RF-45).
8. Land quote (approved) and materials: land has a recorded quote, materials have no equivalent record, so a combined property price is quote + labor-only improvements.

## 9. Decision matrices
Each block lists the blocking condition, sources, nature, options, recommendation, numbers, eras, dependencies, gameplay impact and the exact decision.

### RF-39 and RF-40: infrastructure competency mappings
- **Condition and sources.** Electrical items map to G-043 Plumbing fundamentals; well, latrine and gravel track map partly. Registry (COMPETENCY-SUBSTANTIVE-REVIEW-REGISTER): G-071 Electrical fundamentals (REVIEW), G-073, G-074, DZ-G-047 Low-power electrical distribution, SL-G-011 Temporary power distribution (all PROVISIONAL), DZ-G-019 Manual well maintenance, DZ-G-053 Community road maintenance, DZ-G-021 and DZ-G-022 sanitation specialties (maintenance or management specialties, not construction).
- **Nature.** RF-39 is a mapping error (electrical competencies exist). RF-40 is partly a real gap: no excavation or grading competency exists, and the nearby ids are maintenance or management specialties.
- **Options.** A: remap the electrical items to existing ids (G-071 in Core and Signal Lost, SL-G-011 for temporary power in Signal Lost, DZ-G-047 in Dead Zone), and for RF-40 keep the structural lead competency and state that excavation, pit digging and grading are general labor under the lead (no competency). B: also name DZ-G-019, DZ-G-022 and DZ-G-053 as the maintenance competencies for the same items in Dead Zone. C: author creates an excavation competency (a new registry entry, not recommended now).
- **Recommended.** A, plus B as a maintenance note. No number changes.
- **Numbers.** None; mixed-crew values unchanged.
- **Eras.** G- ids Core, SL- ids Signal Lost, DZ- ids Dead Zone; the registry marks eras.
- **Dependencies.** Competency registry status REVIEW for G-071 (the author decides its status separately); RF-55.
- **Impact.** Power installation runs with a correct lead; digging has no competency gate.
- **Decision.** Approve the remapping and the "general labor under the lead" statement for excavation.

### RF-44, RF-45, RF-47: generic size classes
- **Condition and sources.** DESIGN-NOTES 7.4 generic hours (40, 400, 2,000, 8,000+) disagree with F22D (clinic 4,500; workshop 2,000; barn 3,000 crew 8; latrine 24) and state no era; the wall has no hours or crew within the ladder maximum 20.
- **Options.** A: declare the generic classes to be the Dead Zone (low-mechanization) base, apply the era factors (Core Large 820, Signal Lost 1,400), and cap Major crew at the ladder maximum 20 with hours declared once before work, at least 8,000. B: declare the classes era-neutral rough defaults (an unmapped Core workshop-size project costs 400 hours against 820 for the mapped workshop). C: retire the generic classes and price any structure by area x 2.0 x complexity (needs an area; the shed 100 sq ft x 0.75 = 150 h against 40).
- **Recommended.** A: one statement, reuses approved factors, no new number; the wall stays a declared-hours project and the crew maximum 20 reuses the ladder.
- **Numbers.** Section 3 conversions; Major crew 30 becomes 20.
- **Eras.** All, with factors.
- **Dependencies.** DR-07 (factors are provisional), RF-33 to RF-37.
- **Impact.** Unmapped structures become comparable across eras; the wall still needs a GM declaration, recorded once with a stage plan.
- **Decision.** Approve A (or choose B or C) and say whether a wall rate per foot should be authored later.

### RF-49, RF-53, RF-54: sanitation, utilities and demand
- **Condition and sources.** 8.4 approves sanitation as a service unit and defines demand only for water, sanitation and food (population / 10 a day); F22F has no sanitation function, no utility list and no demand for the rest; F20 treats sanitation as a declared condition.
- **Options (sanitation, RF-49).** A: sanitation is a rated service whose installed units the author sets per infrastructure item (needs new numbers: units per latrine and per septic). B: sanitation is a declared condition on the facility and settlement record (served or not), rated only where units are recorded.
- **Options (utilities, RF-53).** A: a closed list of the three utilities already in the F22 settlement record (water, sanitation, power), a per-function need table (proposed text, no numbers) and a rule that a utility is a continuing supply from infrastructure while a consumable is stock used up. B: leave per-facility declaration to the GM at construction.
- **Options (demand, RF-54).** A: demand exists only for the six services 8.4 rates (water, sanitation, food by population / 10; healthcare by patients recorded; education by students enrolled; workshops by stations in use), other functions are not rated and have capacity only. B: define per-capita demand for every function (invented numbers).
- **Recommended.** Sanitation B with A available later; utilities A; demand A. None adds a number.
- **Numbers.** Example: population 50 needs 5 water units, 5 sanitation units, 5 food units a day (approved definition).
- **Eras.** All; Signal Lost utilities fail by recorded event; Dead Zone utilities usually absent, so zero-capacity applies only to functions that declare a need.
- **Dependencies.** RF-31, RF-51, RF-52, RF-55.
- **Impact.** The zero-capacity rule and service ratings become executable.
- **Decision.** Choose the sanitation model, approve the utility list and need table, approve demand for the six rated services only.

### RF-50: floor-area over-allocation
- **Condition.** Warehouse 3,375 of 3,000 sq ft; hut 200 of 150.
- **Options.** A: state that the minimum-one-unit rule is an explicit exception (a built function has at least one unit even when its area is below the density), and set the warehouse split by area (storage 32 units plus 1 bay = 3,000 sq ft). B: change densities (alters Proposed values). C: permit shared use of floor area (new concept).
- **Recommended.** A.
- **Numbers.** Warehouse storage 38 to 32 (Proposed value corrected, not an approved value); hut stays 1 unit by exception.
- **Eras.** All. **Dependencies.** F22F tool and tests. **Impact.** Removes contradictory allocations.
- **Decision.** Approve the exception wording and the warehouse split.

### RF-57 and RF-58: materials and upkeep in rent
- **Condition.** Rents are floors; materials understated; upkeep and depreciation overlap not shown immaterial.
- **Materials options.** A: materials are a recorded term like the land quote (a recorded amount from F18 catalogue quotes in Core and Signal Lost, from F22H in Dead Zone), labor-only value is stated as a floor, and the 50%-of-labor sensitivity is replaced by the approved 7.4 aid (materials about equal to labor) as the default illustration only when no record exists. B: approve F22H for Dead Zone and ask the author for Core dollar prices (RF-07). C: keep 50% of labor.
- **Overlap options.** A: state that the service life assumes full routine maintenance, that depreciation funds major renovation or replacement (F22C kind 5) and upkeep funds routine maintenance (F22C kind 1), so both stay. B: drop the depreciation term (rent falls up to 17.3%). C: drop upkeep for residences (N-2).
- **Recommended.** Materials A; overlap A, plus the residence exemption decided in the RF-59 block below.
- **Numbers.** Dead Zone house cost rent 221 (labor only), 255 (50%), 289.25 (equal), 301.6 (F22H 1.18x), 369 (2.16x); Core 3,193 to 4,184.16 with materials equal to labor.
- **Eras.** Core, Signal Lost dollars; Dead Zone BVU; no conversion. **Dependencies.** RF-07, F22H approval, F22C. **Impact.** Rents stop being floors only where a materials record exists.
- **Decision.** Approve the materials basis and the depreciation-versus-upkeep statement.

### RF-59 and RF-60: Dead Zone housing affordability
- **Condition.** Rent 221 BVU is 69.2% of level 1 earnings; rent plus one person's grain 221.7%; bases differ.
- **Options.** A: record that Dead Zone rent is a reference for an exceptional lease, not a normal living cost (custody, possession and household construction are the usual routes); define the test on the household basis (household production plus wages, F20D) and resolve N-2 so a family-house lease excludes residence upkeep (68.63 BVU). B: add a rent ceiling relative to household production (a new number). C: pay rent in kind as a share of production like the 25% land share (new number). D: remove residential leases from Dead Zone (contradicts the approved "leases are allowed").
- **Recommended.** A: no new number; keeps the approved subsistence setting (DR-26).
- **Numbers.** Section 3: farming household surplus 292 against rent 221 (75.7%) or 68.63 (23.5%).
- **Eras.** Dead Zone only; Core and Signal Lost dollars untouched. **Dependencies.** RF-86 basis already corrected; F20D; N-2; RF-54 (occupancy). **Impact.** Housing becomes tested on the household, not one wage.
- **Decision.** Approve A and decide whether a family-house lease carries the upkeep term (N-2).

## 10. Proposed author decisions (consolidated, none approved)
1. RF-39 and RF-40: remap electrical items to G-071, SL-G-011 and DZ-G-047; excavation is general labor under the lead.
2. RF-44, RF-45, RF-47: generic classes are the Dead Zone base with era factors; Major crew capped at 20; wall hours declared once.
3. RF-49: sanitation as declared condition (or rated service with author-set units).
4. RF-53: utility list (water, sanitation, power) and need table.
5. RF-54: demand only for the six rated services.
6. RF-50: minimum-one-unit exception and warehouse storage 32 units.
7. RF-57: materials as a recorded term; basis per the 7.4 aid; RF-07 pricing handled separately.
8. RF-58: depreciation funds renovation, upkeep funds routine maintenance, service life assumes full maintenance.
9. N-2: whether a family-house lease carries the upkeep term, and who bears residence upkeep when leased.
10. RF-59 and RF-60: household-basis test; rent a reference for exceptional leases.
11. N-1: which crew maximum applies to era-read scales (recommend the scale's own maximum, which reuses the ladder).
12. N-4: how a Core leased dwelling's rent relates to the lifestyle housing component.
13. N-5 and N-6: damage repair share for buildings (reuse the 7.4 quarter or half) and who funds a vacant residence's upkeep.
New unregistered issues N-1 to N-6 are proposed for the author's classification; the register was not edited.

## 11. Remaining dependencies
RF-95 (author decision: real-property category in F18B or no financing). RF-07 (Core dollar material prices). Competency registry status of G-071 (REVIEW). F22H approval. Playtest items RF-29, RF-43. History, website, GM Command, Blackbox OS and Publisher were not accessed.

## 12. Validation and coverage (existing tests)
Inspected by file names, the mutation manifest and targeted searches; not every assertion was audited.
| Condition | Detected by current tests? |
|---|---|
| Missing construction inputs | Partly: `canonical-integrity-construction-ladder` and `construction-material-families` pin the recorded material gaps; nothing fails if a gap is silently filled |
| Double-counted labor | Yes for time budgets (`labor-budget`, `labor-ledger`, `partial-labor`); not for upkeep versus household allowance |
| Unsupported price calculations | Pinned outputs only (`property-valuation` asserts upkeep 152 and rent 221); a mutation of the tool is caught, a contradiction with F22B is not |
| Inconsistent upkeep charges | **No**: no test compares F22G's residence upkeep with F22B 3 and F22C 5 (N-2) |
| Housing affordability contradictions | Recorded and pinned (`rent-reference-review`, `wage-food-review`), not detected as inconsistencies |
| Incorrect era conversions | Factors and elapsed days pinned (`construction-crew`), but the base-crew versus era-scale mismatch (N-1) is pinned as written |
| Missing occupancy procedures | No test |
| Contradictory financing assumptions | Yes since #147 (`starting-assets`: F22B 6, F18B 5a, scenario 13) |
Mutation coverage by file: about 34 labor, 28 construction, 22 F22G, 18 property_valuation, 17 F22D, 10 facility_capacity, 10 household, 9 property_model, 6 F22F, 4 F22C, 3 each F22E, F22B, F22H and rent review, 1 F22A. No test expectation was changed.

## 13. Verification of this report
Report-only change; no rule, tool, test or register file was edited. The test suite, manifest, disclosure and integrity checks run in the pull request.
