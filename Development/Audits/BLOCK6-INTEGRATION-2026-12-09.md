# Block 6 integration, cross-era consistency and paper-play (2026-12-09)

Status: **noncanonical verification report.** It changes no rule, value, price, status or canonical text. Every scenario input that is not a printed rule is labelled ASSUMED. Reproduce with `python3 -I tools/integrity/block6_scenarios.py [--markdown]`. This report does not declare the rules system complete.

## 1. Cross-system consistency matrix
| Interaction | Canonical owner | GM procedure | Contradiction or missing step |
|---|---|---|---|
| Income, starting funds, lifestyle, housing | F18A section 0 (Core); F22G 9a wage reference; F22G 16 housing | Player picks an affordable lifestyle; discretionary income = income - lifestyle flat cost - scheduled debt, once | None found. Signal Lost and Dead Zone start funds follow F18 starting-assets text |
| Construction, property condition, utilities | F22D 7; F22C 6d; F22F 8-10 | Five-step construction with stage checks; annual maintenance; utilities Available, Limited (half), Unavailable | Stage-failure consequence needs a GM rework declared beforehand (F21); nonblocking |
| Crafting, repair, materials, inventory | F21 Block 4; F17 Block 4/5 | Routine work no roll; important work one D100; one record per item | None found |
| Buying, selling, barter, resupply | F18 Block 4; F18C | Core posted price; Signal Lost dollar prices with market state factor, payment in any accepted currency, goods or services; Dead Zone barter or labor, no dollar conversion | Signal Lost code R access step (one recorded contact) is a GM decision; nonblocking |
| Survival, deprivation, equipment, encumbrance | F20 Block 5; DESIGN-NOTES 7.3; F17A | Days of supply, one daily step, lookup only on shortage; load recomputed only when it could change band | F20 line 40 (half ration adds one tick and costs 3 stamina) contradicted DESIGN-NOTES 7.3 Standard lookup and F20A section 5b. **Corrected in this PR (RF-102, author-approved 2026-12-09):** F20, GM-09 and F28 now state the 7.3 lookup. Advanced load now counts carried food and water by existing catalogue masses; no ration-unit mass exists (RF-103, nonblocking) |
| Competencies, difficulty, D100, consequences | F21 roll-under workmanship thresholds; F22D 7 stage checks | Competency gates the attempt; level sets quality ceiling | None found |
| Era rules, complexity presets | F28 (not edited); F18 eras bullet | Core dollars; Signal Lost dollars plus any accepted payment; Dead Zone BVU/barter/labor | None found; the six presets and custom configuration are untouched |

## 2. Executable paper-play scenarios (seeded D100, software not required)
### Core scenario
| Step | Execution |
|---|---|
| Month 1 (F18A 0) | discretionary = 3800 - 2600 - 300 = 900; bank 2000 + 900 = 2900 |
| Buy a soldering iron (F18, code C in Core) | posted price $36.99, no roll; cash $500.00 -> $463.01; inventory +1 record (SKU-0155, 8 oz) |
| Routine repair (F21 Block 4) | qualified, has the iron and parts, no uncertainty: no roll, Standard quality, parts spent |
| Consequential repair of the patrol radio (F21 Block 4) | ASSUMED target 55, competency level 2; D100 = 37: success, Standard |
| Emergency: power outage, days 1-3 (F20 Block 5, F22F 9) | power state Unavailable by event; supply days now tracked: water 3 days, food 5 days; each day subtract 1 from each |
| Day 4 | water 0 left: demand 0 of 1 (below half), unmet day; water counter 1 (none); stamina -5; food days left 1 |
| Clinic that needs power (F22F 9, declared) | power Unavailable: operational capacity 0 (it is 4 with power) |
Final state: cash $463.01, bank $2900, water counter 1.

### Signal Lost scenario
| Step | Execution |
|---|---|
| Start (F18, D1) | $1,500 in the accepted currency, ASSUMED split cash $400, bank $1,100 |
| Restricted market (the availability rule code R, F18C) | ASSUMED one recorded seller contact satisfies code R; market state Limited x1.25; durable equipment limit = number the group can document using (1) |
| Buy 1 soldering iron (F18C 2) | 3699 cents x 1.25 = 4623.75, rounded once = 4624 cents ($46.24); cash $400.00 -> $353.76 |
| Barter (F18) | trade 2 spare batteries for 1 day of water from a neighbor, both legs agreed, no valuation; inventory -2 batteries, supply +1 water day |
| Utility outage (F22F 9, F22B 4) | recorded event: water Unavailable at the clinic; operational capacity 0 (4 when water is Available) |
| Scavenging (F18 Block 4) | uncertain, one PER check, ASSUMED target 45: D100 = 71: failure; the GM decided once the site holds 1 battery and 2 days of water |
| Repair the radio (F21 Block 4, important work) | ASSUMED target 50, level 2: D100 = 39: success, Standard |
| Shortages (F20 Block 5) | party of 3, food 2 days, water 4 days; day 3 food unmet for all: food counter 1, stamina -5 each (3 characters); water covered; nothing rolled |
Final state: cash $353.76, food counter 1.

### Dead Zone scenario
| Step | Execution |
|---|---|
| Expedition plan (F20 Block 5) | 4 characters, 6 days: food 24 rations, water 24 rations = 6 days each; the line to carry is days of supply |
| Carrying capacity (the encumbrance rule) | STR 30: C = 33.07 lb; Athletics 45 (+5%): C' = 34.72 lb; carried gear 20 oz (iron + radio pair) = 4% of C' = Unencumbered; ration and water mass is not defined by any rule |
| Scavenging (F18 Block 4) | uncertain: one check, ASSUMED target 45: D100 = 62: failure; the GM set the site's contents once (6 rations of food) |
| Supply shortage (F20 Block 5) | a water container is lost on day 3: water 8 rations for 4 characters covers 2 days; days 3 and 4 unmet |
| Deprivation lookup (DESIGN-NOTES 7.3 Standard) | two unmet water days: counter 2 (Deprived); stamina -5 per unmet day per character (-10 total each) |
| Repair equipment (F21 Block 4) | important work, ASSUMED target 50, level 2: D100 = 19: success, Superior |
| Staged construction (F22D 7): family house, Dead Zone | lookup: 2000 hours, scale 8, crew 8, 31.2 days at full crew; stages: site and foundation, structure, enclosure, services, finish; competency lead level V |
| Stage checks (ASSUMED target 55, level 5) | site and foundation D100 14 success, Exceptional; structure D100 38 success, Standard; enclosure D100 38 success, Standard; services D100 94 failure; finish D100 52 success, Basic |
Final state: water counter 2, house days 31.2.

## 3. Bookkeeping and complexity comparison
| Era | Rolls | Calculations | Lookups | Records updated | Discretionary GM decisions | Software required | Next step needs an invented rule |
|---|---:|---:|---:|---:|---:|---|---|
| Core | 1 | 10 | 5 | 6 | 3 | No | No |
| Signal Lost | 2 | 6 | 6 | 6 | 5 | No | No (the code R contact is a GM decision under F18C) |
| Dead Zone | 7 | 6 | 5 | 8 | 5 | No | No for the steps run; Advanced ration and water mass is a recorded gap (RF-103) |

## 4. Comparative assessment (no external research)
- **D&D:** abstract supply and days of rations, with rolls reserved for risk. Block 5 days-of-supply matches that economy of bookkeeping.
- **Call of Cthulhu:** D100 roll-under, rolling only when failure is interesting. Blocks 4 and 6 use the same trigger for routine against important work.
- **Cyberpunk RED:** useful only for tiered equipment, repair and scarcity. Its housing, rent and lifestyle systems were deliberately not imported.
- **Result:** the scenarios stay at one to seven rolls and at most eight record updates per scenario, which is lighter than a per-day ledger. Pacing is a human playtest question.

## 5. Corrections applied (author-approved 2026-12-09)
- **RF-102:** the Standard deprivation summary in F20 (section 4), GM-09 and F28 (two places) replaced by the approved DESIGN-NOTES 7.3 whole-day lookup; thresholds water 2/3/5 days and food 4/7/21 days (the same values as before, in days), half ration counts as supplied, flat 5 stamina per unmet category per day; Advanced/Simulation fractional procedures untouched. No value added.
- **Advanced load:** F17A section 7 item 3 requires carried food and water to count at the mass of the catalogue record holding them. No weight or table is invented; the missing ration-unit mass is RF-103.
- Tests: sprint test (cross-file consistency, DESIGN-NOTES match, Advanced load, register rows); mutations M584-M587.

## 6. Remaining findings
| Class | Finding | Smallest proposed correction |
|---|---|---|
| Closed | F20 Standard half-ration rule conflicted with DESIGN-NOTES 7.3 (RF-102) | Corrected in this PR |
| Nonblocking | No approved mass for one food or water ration unit; the emergency pack record has no ration count; Dead Zone catalogue has no masses (RF-103) | Author supplies approved ration-unit masses or states supplies carry no load |
| Nonblocking | Daily per-resource subtraction repeats | Allow one days-remaining line; no rule change needed |
| Nonblocking | Stage-failure consequence depends on a predeclared GM rework | Already F21 text; none |
| Nonblocking | Signal Lost code R access step is a GM decision | None; recorded as intended GM authority |
| Human playtest | Pacing and usability of days-of-supply; scenario targets (all assumed); Standard thresholds | Conduct playtest; none conducted |
| Closed | Blocks 1-5 findings RF-01 to RF-101 closed or classified in the register | None |
