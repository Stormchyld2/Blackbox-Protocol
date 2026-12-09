# RF-57/98, RF-99, RF-100 and RF-101 reconciliation (2026-12-09)

Status: **noncanonical report and proposals only.** No canonical rule, economic value, test expectation or finding status was changed. Every recommendation below is a proposal for the author; nothing here is approved canon. Baseline: main after PR #149 (`b5574d78`), 15 blocking findings. Reproduce every figure with `python3 -I tools/integrity/rf57_99_100_101_scenarios.py`. RF-96 and RF-97 stay closed; RF-59 and RF-60 are reproduced only to show consequences and are not modified. RF-07 (missing Core dollar material prices) is kept separate.

## 1. Sources inspected
Register rows RF-07, RF-30, RF-31, RF-57 to RF-60, RF-95 to RF-101; the PR #148 investigation (sections 5, 6, 8) and the PR #149 changes (F22G section 12, F22C 5, F22B 3, F22D 6.3b); DESIGN-NOTES 7.4 (approved 2026-11-25, provisional calibration); F18A sections 1, 3 and 4; F18 monthly resolution; F22A (double-charge sentence); F22B 3 and 4; F22C 1 to 6; F22D 7.4 reconciliation (6.5); F22E (abandonment, no insurance mechanics); F22G 2, 4, 8, 11, 12; F22H 1 to 8 (DR-14); F18B (insurance named, no property mechanics). No History, website, GM Command, Blackbox OS or Publisher material was read.

## 2. RF-57 / RF-98: materials basis (counted once)
**What each source is.**

| Source | Status | Scope | What it says |
|---|---|---|---|
| DESIGN-NOTES 7.4 pricing aid | Approved 2026-11-25, provisional calibration | crafted items, "GM pricing aid only" | materials are worth *about half the item's reference price* |
| F22G 2 and 8 sensitivity | Proposed, "illustration only" | rent examples | materials = 50% of labor |
| F22H takeoff | Proposed; forms approved, **valuations held** (DR-14) | one Dead Zone 1,000 sq ft house, BVU | 1800 BVU of materials without building wire, 3300 with it |
| F22G labor value | Proposed procedure, wages approved | buildings | labor only, a **floor** |

**Classification.** These are not three contradictory approved formulas. Only the 7.4 aid is approved, and its scope is an *item that has a reference price*; a building has no reference price in any catalogue, so the aid cannot be applied to it without first creating that price. F22G's 50% is a Proposed illustration. F22H is a Proposed takeoff with held valuations. The contradiction is real but narrower: **F22G's 50%-of-labor sensitivity cannot be derived from the 7.4 aid under any reading** (the aid read against a replacement value V gives M = V/2, so M = L, a ratio of 1.0, not 0.5), and it sits below both the aid and F22H.

**Reproduction, Dead Zone family house** (labor 1525 BVU, residence rent has no upkeep term after N-2, life 40, return 2%):

| Reading | Materials | Per labor | Replacement value | Cost rent a year | Change |
|---|---:|---:|---:|---:|---:|
| Labor only (floor) | 0 | 0.00 | 1525 | 68.63 | 0% |
| F22G sensitivity | 762.5 | 0.50 | 2287.5 | 102.94 | +50.0% |
| 7.4 aid applied to the building (M = L) | 1525 | 1.00 | 3050 | 137.25 | +100.0% |
| F22H without wire | 1800 | 1.18 | 3325 | 149.63 | +118.0% |
| F22H with wire | 3300 | 2.16 | 4825 | 217.13 | +216.4% |

Core: the same algebra gives a dollar value of 44,048 and a rent of 1,982.16 a year, shown only as a reading; Core has no dollar material prices (RF-07), so it cannot be a valuation.

**Recommendation (proposal).** Keep one governing procedure with two clearly scoped parts:
1. **Items and repairs:** DESIGN-NOTES 7.4 stays the approved GM pricing aid, used only where an item has a reference price. It is not applied to buildings.
2. **Buildings and facilities:** replacement value = construction labor value + **materials from a recorded list × unit value** (already F22G 2: "quantity times unit value, from F18 quotes or the approved Dead Zone framework"). The F22H takeoff is the Dead Zone list once its valuations are approved. Where no list or unit values exist (all Core and Signal Lost buildings, every Dead Zone facility except the house), the value stays a **labor-only floor** and says so; no default ratio is substituted.
3. F22G's 50% sensitivity is relabelled illustration and never used as a default. RF-98 is merged into RF-57 and closes with it.

**What would change if adopted.** Nothing in the approved ladder, hours, wages or approved prices. Dead Zone family house replacement value 1525 becomes 3325 or 4825 BVU and its cost rent 69 becomes 150 or 217 BVU (only after the held F22H valuations, especially wire at 1 BVU a foot, are approved). Core and Signal Lost figures are unchanged (floors). The F22G section 4 and 8 sensitivity column (103) would be relabelled, not recalculated.
**Not decided here:** Core dollar prices (RF-07); the wire valuation; whether the F22H house is representative.
**Closure criteria.** The author names the governing procedure; the 7.4 scope sentence and the F22G wording are aligned in one commit; the sensitivity is labelled; tests pin the three readings and the scope; RF-57 and RF-98 close together.

## 3. RF-99: Core housing and lifestyle accounting
**Authority.** F18A section 1: one lifestyle covers "rent or mortgage, utilities, phone, ordinary food, local transport, routine clothing and small purchases". F22A: ordinary household purchases covered by lifestyle must not be charged twice; exceptional obligations are recorded separately "only when not included". F18A section 4: **Signal Lost and Dead Zone have no fixed lifestyle cost.**

**Findings to the seven questions.**
1. F18A defines **no housing allocation**. Its descriptors only say Poverty is shared or substandard housing, Modest an own small rental, Comfortable decent housing, Affluent good housing.
2. It **cannot be derived** from approved values. The only housing-related approved numbers are F22G rents, which are labor-only floors (Core family house $991 a year, $82.58 a month, 3.2% of Modest), so they cannot be inverted into a share.
3. Actual rent replaces the housing component only if a share H per lifestyle step is stated; that share is the one missing number.
4. Utilities are in the same F18A clause as rent, so a share that replaces rent also has to say whether it includes utilities. F22B 4 assumes Core utilities. No utility cost rule exists (RF-53).
5. Owner-occupied: the lifestyle covers shelter; maintenance is the household allowance (F22C 5); nothing is added. Leased: rent is the actual obligation; owner and tenant differ only in who the obligation is paid to. A mortgage is a financing question (F18B has no real-property category, RF-95).
6. Signal Lost has no lifestyle to overlap, so the double count is **Core-only**; a Signal Lost lease is charged its actual rent in dollars, with F22G as the reference.
7. An exceptional lease needs separate accounting only if its rent exceeds what lifestyle already provides; that depends on the same missing number.
**Existing precedent:** F18A's own surgeon example adds a "$1,200 mortgage extra" to Affluent, i.e. housing cost above what lifestyle includes is recorded as a separate scheduled payment. That is the "excess over included" pattern.

**Alternatives** (the shares are **not** in canon and are shown only to size the choice; patrol officer: income $3,800, Modest $2,600, car loan $300, baseline remainder +$900):

| Option | Rule | Number needed | Rent $82.58 (below) | Rent $1,200 (above) |
|---|---|---|---:|---:|
| A (recommended direction) | actual rent replaces the housing component H of the step | one share | share 25%: remainder 1,467.42; 33%: 1,675.42; 40%: 1,857.42 | 25%: 350.00; 33%: 558.00; 40%: 740.00 |
| B | ordinary housing and rent stay inside lifestyle; a Core residence lease is a record, not a charge; F22G residential rent is information only | none | 900.00 | 900.00 |
| C | rent above what the step already includes is a scheduled payment like the surgeon's mortgage extra | a threshold per step | depends | depends |
| Prohibited | rent added on top of the whole lifestyle | n/a | n/a | 3,800 outgoings against 3,800 income, remainder −300.00 |

Housing component per step under the three shares (Poverty / Modest / Comfortable / Affluent / Top): 25% = 350 / 650 / 1,050 / 1,875 / 3,750; 33% = 462 / 858 / 1,386 / 2,475 / 4,950; 40% = 560 / 1,040 / 1,680 / 3,000 / 6,000.

**Recommendation.** Option A as directed, with a single decision: the housing share of each F18A step (one percentage applied to all steps, or a stated row). It must say whether it includes utilities (recommended: yes, utilities stay inside the share and in the lease by default, consistent with F22B 4). If the author does not want to fix a number now, Option B is the zero-number interim: no double counting, no new value, F22G residential rent unchanged as a Dead Zone and Signal Lost reference. Option A raises the remainder for tenants below the component and lowers it above, so it changes playtest-visible numbers only for characters who lease.
**Era applicability.** Core only; Signal Lost and Dead Zone unaffected.
**Closure criteria.** Share (or Option B) approved; F18A, F22A and F22B wording aligned; the rent replacement worked example added; tests assert replacement never adds to the full step, owner-occupied adds nothing, Signal Lost has no lifestyle step; the register row closes only after those pass.

## 4. RF-100: building damage repair
**Authority.** F22C 6: event damage repair labor "is declared as a fraction of the facility's construction hours scaled by the damage" (no scale given). 7.4 *Repairs* (approved, items): degraded to usable = a quarter of the making labor (minimum 1 hour) and one repair-supply use; unusable to usable = half the making labor plus the needed parts. F22C and 7.4 already share the condition steps usable, degraded (half capacity) and unusable. F22C 1: major renovation hours are at most those of an equivalent new facility. F22E: no insurance mechanics. F18B names insurance but has no property mechanics.

**Can 7.4 extend from items to buildings?** Textually the form matches (a fraction of making or construction hours, tied to condition steps) and F22C 6 explicitly calls for such a fraction, but 7.4's scope sentence names items. It is a **legitimate extension that needs the author's approval**, not an existing rule.

**Proposed framework, no new damage-point system.** Damage is a **condition step loss recorded by the event** (the steps are existing canon):

| Level | Objective test | Labor (share of the facility's construction hours) | Materials |
|---|---|---|---|
| Minor | condition fell to degraded (half capacity); structure sound | 25% (7.4 quarter) | needed parts; Jason's draft proposes 25% of applicable materials (7.4 gives "one repair-supply use", so this quantity is an author choice) |
| Major | condition fell to unusable | 50% (7.4 half) | needed parts; draft proposes 50% |
| Destroyed | event record states the structure is lost (or repair would need more than the major cap) | reconstruction at the full F22D construction hours | rebuild materials; salvage not defined |

**Reproduction, family house:**

| Era | Construction hours (scale) | Minor hours, crew, days | Major hours, crew, days | Rebuild days (crew of scale) |
|---|---|---|---|---:|
| Core | 820 (7) | 205 h, scale 6, crew 4, 6.4 days | 410 h, scale 7, crew 6, 8.5 days | 17.1 |
| Signal Lost | 1,400 (8) | 350 h, scale 6, crew 4, 10.9 days | 700 h, scale 7, crew 6, 14.6 days | 21.9 |
| Dead Zone | 2,000 (8) | 500 h, scale 7, crew 6, 10.4 days | 1,000 h, scale 7, crew 6, 20.8 days | 31.2 |

Labor value at the blended level V wage: Core minor $5,506, major $11,012; Signal Lost $9,401 and $18,801; Dead Zone 381 and 762.5 BVU (with the draft material shares and the F22H takeoff: 450 and 900 BVU without wire, 825 and 1,650 with it). Crew and scale follow F22D 6.3 (the scale is read from the project's own hours).

**Interactions.** Structural condition and occupancy: the condition step already sets capacity (degraded half, unusable zero); occupancy of an unusable building is RF-31 (open). Competencies: the competency gate follows the ladder level of the repair's scale (IV at scale 6, V at 7); whether to require the facility's own level instead is an author choice. Materials availability: 7.4 substitute rule (workable substitute, −10 situational) and F21 blocking apply; no timing rule for shortages exists. Worker-days and crew: ladder scale of the repair hours. Damage events: the event must declare steps lost; **no event table exists**. Routine versus major renovation: events never count toward R and never reduce backlog (F22C 6), and a major renovation restarts the year but does not clear backlog (F22C 4), so repairs cannot be used to erase deterioration. Insurance and financing: **not applicable** under existing canon.
**Author decisions required.** (a) Approve extending the 7.4 quarter and half rule to buildings by condition step; (b) whether materials follow 7.4 ("one repair-supply use" or "needed parts") or a 25% and 50% share of the recorded takeoff; (c) how an event states steps lost and what makes a structure destroyed (alternatives: any event that would need more than the half cap; or a recorded event outcome); (d) the competency level for repairs; (e) salvage on destruction (none, or left undefined).
**Closure criteria.** Decisions (a) to (d) approved and written into F22C 6 only; the repair worked examples added; tests assert the shares, that repair hours never count toward R and never cut backlog, and that no damage-point system appears.

## 5. RF-101: vacant-residence upkeep
**Authority.** F22C 5 exempts an ordinary *single-household* residence from a separate ledger because the household allowance covers it, "counted once"; multi-unit and shared residences use sections 2 to 4. F22C 2 to 4 give the owner-fundable procedure: R = 10% of construction hours a year, credited once, backlog and one step a year. F22E: one full maintenance year without contact, occupation or maintenance gives grounds for an abandonment claim, defeated by a legitimate absence; title does not end automatically.

**Findings.**
1. Without an occupying household no source funds routine maintenance: the exemption presupposes the household.
2. **Existing F22C labor procedures already support owner-funded maintenance**: a vacant residence is simply not a "residence of a single household", so sections 2 to 4 apply to it. The gap is only that this is implied, not stated.
3. Labor is recorded as F21 maintenance hours from the F11 ledger of whoever does the work (the owner, a hired crew, or the controlling organization); hired labor costs hours at the era wage; nothing is charged to an absent household.
4. Deferred maintenance follows section 3 and 4 exactly: under 50% completed gives a condition step, 50% to 100% carries backlog; one step a year. No new schedule is needed.
5. Abandonment is covered by F22E (grounds for a claim after a full year). The consequence of the unusable state is RF-31 (open).
6. A vacant building stays usable only if the owner or controller does R hours a year; there is no fictional household allowance.
7. **Eras.** R for the family house: Core 82 hours (10.3 days, $2,202 at the blended wage), Signal Lost 140 hours (17.5 days, $3,760), Dead Zone 200 hours (25 days, 153 BVU). Smaller residences: Core hut 9 hours and small dwelling 33; Signal Lost 16 and 56; Dead Zone 22 and 80. These are far below the 60 worker-day household allowance (480 hours), so the owner's burden for a vacant house is a small fraction of what a household already commits.

**Severity.** RF-101 does **not** prevent a required gameplay procedure, because F22C 2 to 4 already run it once the owner or controller is named. It can remain **Nonblocking, deferred**, with one confirmation requested. The confirmation closes it.
**Author decision required.** Confirm that the F22C 5 exemption applies only while a single household occupies the residence, and that otherwise the owner or controlling organization funds R under sections 2 to 4 (recommended). Alternatives for the boundary, none adopted: the exemption lapses for a maintenance year in which no household occupied it at all; or in which it was occupied less than a stated part of the year (a number the author would have to supply).
**Closure criteria.** The sentence is added to F22C 5; tests assert an unoccupied residence uses sections 2 to 4, the owner is the funder, no household allowance is charged to an absent household, and no new deterioration schedule exists.

## 6. Cross-system validation
| System | Result |
|---|---|
| Starting funds and assets | Core $2,500 is one Modest month; building repairs and leases are labor or recorded rent, not starting cash. RF-57 would raise Dead Zone house purchase or asset value from 1525 to 3325 or 4825 BVU (F22B 3 purchase = replacement cost); the recorded land quote (F22G 11) is unaffected. |
| Property valuation and rent | Residence upkeep stays zero (N-2). RF-57 adoption would move the family house rent to 150 or 217 BVU; other facilities have no takeoff and stay floors. |
| Construction duration | Repair days use the era-read scale crew (N-1). A destroyed structure rebuilds at 17.1, 21.9 and 31.2 days. |
| Household allowances | F20A 60 worker-days covers an occupied residence; a vacant one needs owner hours of 9 to 200 a year. |
| Rent and affordability (reproduced, not modified) | Dead Zone level 1 (319.2 BVU a year): rent 69 is 21.6%; at 150 it would be 47.0%; at 217, 68.0%. With one person's grain (486.67) the combined burden is 174.1% now, 199.5% at 150 and 220.5% at 217. RF-59 and RF-60 are unchanged. |
| Damage and renovation | Repairs and renovations stay outside R and cannot erase backlog. |
| Dead Zone economy | DR-26: wage-only households are not assumed to support themselves; rent is an exceptional lease, so higher material-based rents affect leases only. |
| Signal Lost | Dollars only; no fixed lifestyle, so no RF-99 double count; utilities disruption has no abatement rule (RF-53). |
| Currencies | Nothing converts between dollars and BVU. |
| Financing | F22B and F18B: Core purchase is cash only (RF-95); insurance has no property mechanics. |

**Contradictions found.** (1) F22G's 50% material sensitivity is derivable from no source and is below both the 7.4 aid and F22H. (2) The 7.4 aid refers to an item's reference price; a building has none. (3) F18A says lifestyle covers "rent or mortgage" yet its example adds a "mortgage extra" on top of Affluent. (4) F22C 6 calls for a damage scale and 7.4 gives one only for items. (5) F22C 5 presumes a household. (6) The register class of RF-99 reads "Core and Signal Lost property chapters" but the double count is Core-only; the label describes the affected chapters, not the mechanism, and is left unchanged.

## 7. Gameplay scenarios
| # | Scenario | Authority | Inputs | Reproduced result | Missing decision | Executable |
|---|---|---|---|---|---|---|
| 1 | Core tenant, rent below the housing component | F18A 1 and 3, F22A, F22G 4 | lifestyle step, rent, share H | patrol officer, rent $82.58: remainder 1,675.42 at 33% (900 baseline) | housing share (RF-99) | No until share chosen; Option B: remainder 900 |
| 2 | Core tenant, rent above the component | same | quoted rent $1,200 | 558.00 at 33%; adding rent to full lifestyle gives −300.00 (prohibited) | housing share | No until share chosen |
| 3 | Owner-occupied Core residence | F18A 1, F22C 5, F22B 3 | none | lifestyle unchanged; 60 worker-day allowance; cash purchase only (RF-95) | none for maintenance | Yes |
| 4 | Signal Lost lease, utilities disrupted | F22B 4, F22G 4 and 8 | house rent, event record | reference rent $1,692 a year ($141 a month); no lifestyle; no abatement or utility cost rule | utility list and consequence (RF-53) | Rent yes; disruption effect no |
| 5 | Minor damage, family house | F22C 6, 7.4 repairs (if extended) | steps lost, hours | Core 205 h, crew 4, 6.4 days; Dead Zone 500 h, crew 6, 10.4 days | RF-100 (a) to (d) | No until extension approved |
| 6 | Major damage, family house | same | same | Core 410 h, 8.5 days; Dead Zone 1,000 h, 20.8 days | same | Same |
| 7 | Destroyed residential structure | F22C 1, F22D | event record | rebuild 17.1, 21.9 or 31.2 days; no salvage rule | destroyed test, salvage | Reconstruction yes, trigger no |
| 8 | Vacant house, funded maintenance | F22C 2 to 4 | owner hours | R 82, 140 or 200 hours; condition holds | confirmation of the exemption boundary | Yes after the confirmation |
| 9 | Vacant house, unfunded | F22C 3 and 4, F22E | none | under 50%: one step a year (usable, degraded, unusable); grounds for an abandonment claim after a full year without maintenance, defeated by legitimate absence | same | Yes after the confirmation |
| 10 | Dead Zone family house materials and value | F22G 2, F22H | takeoff | value 1525 (floor), 2287.5, 3050, 3325 or 4825 by reading; rent 68.63 to 217.13 | held F22H valuations | Floor yes; valued house after approval |
| 11 | Core construction, material prices unavailable | F22G 2, RF-07 | recorded materials amount | labor value and time execute (820 h, 17.1 days, $22,024 labor); materials need a recorded amount | Core prices (RF-07) | Time and labor yes; cost no |
| 12 | Building repair with material shortages | 7.4 materials, F21, R11 availability | substitute, availability code | workable substitute −10 situational; otherwise blocked; time unchanged | shortage timing | Substitute rule yes; timing no |

## 8. Decision matrices
| | RF-57 / RF-98 | RF-99 | RF-100 | RF-101 |
|---|---|---|---|---|
| Existing authority | 7.4 aid (approved, items); F22G 2 (P); F22H (P, valuations held) | F18A 1 (approved); F22A | F22C 6; 7.4 repairs (items) | F22C 2 to 5; F22E |
| Exact defect | building materials basis undefined; F22G 50% unsupported | lifestyle includes rent but no share exists | event damage scale undefined for buildings | exemption presumes a household |
| Options | A: 7.4 governs items only, lists × unit values for buildings (recommended); B: apply 7.4 algebra to buildings (M = L); C: adopt F22H ratios as default | A: replace by share (recommended); B: keep inside lifestyle; C: excess as payment | A: 7.4 quarter/half by condition step (recommended); B: new table | A: owner funds under F22C 2 to 4 (recommended); B: lapse by occupancy threshold |
| Numbers | rent 69 now; 103, 137, 150, 217 by reading | share 25/33/40%: remainder 1,467 / 1,675 / 1,857 (rent below) | 25% and 50% of hours; 6.4 to 20.8 days | R 82, 140, 200 hours (family house) |
| Eras | Core and Signal Lost floors; Dead Zone house takeoff | Core only | all three | all three |
| Dependencies | RF-07, RF-58 to RF-60, DR-14 valuations | RF-53, RF-95, F18A | RF-30, RF-31 | RF-31, RF-54 |
| Decision | choose the governing procedure | choose the share or Option B | approve extension and (a) to (e) | confirm the exemption boundary |
| Proposed wording | "DESIGN-NOTES 7.4 prices crafted items that have a reference price. A building's replacement value is its construction labor value plus recorded materials × unit value; where none exist the value is a labor-only floor." | "A leased Core dwelling's actual rent replaces the housing share H of the F18A lifestyle step and is never added to it." | "Event damage to a building is repaired with a quarter (degraded) or half (unusable) of the construction hours; a destroyed structure is rebuilt." | "A residence needs no separate ledger only while a single household occupies it; otherwise its owner or controller funds R under F22C 2 to 4." |
| Closure | wording aligned, tests, RF-57 and RF-98 close together | share approved, examples, tests | decisions approved, F22C 6 text, tests | sentence added, tests |

Proposed wordings are not approved canon.

## 9. Outstanding author decisions
1. RF-57: the governing procedure (recommended: 7.4 for items only; recorded lists × unit values for buildings; no default ratio).
2. RF-57: F22H wire valuation and takeoff valuation (held under DR-14), needed before any valued house.
3. RF-99: the housing share of each F18A step and whether it includes utilities, or Option B.
4. RF-100: extend 7.4 quarter and half to buildings; materials rule; how events state steps lost and when a structure is destroyed; repair competency level; salvage.
5. RF-101: confirm the exemption boundary and, if a threshold is wanted, supply it.
RF-07, RF-58, RF-59 and RF-60 are not decided here.

## 10. Test and mutation coverage required for an eventual implementation
**Tests.** Pin the three materials readings and the 7.4 scope sentence; a building value never uses the 50% sensitivity as a default; Core and Signal Lost buildings without material lists report a floor and never a default ratio; rent replaces the housing component and is never added to the full lifestyle step (Core only; Signal Lost has no lifestyle); owner-occupied adds no rent; repair hours equal the quarter or half of construction hours and never count toward R or cut backlog; repair elapsed days use the scale crew; a destroyed structure rebuilds at the F22D hours; an unoccupied residence uses F22C 2 to 4 and charges no absent household; RF-98 stays linked to RF-57 and is counted once; RF-96 and RF-97 stay closed; RF-59 and RF-60 are unchanged unless separately decided.
**Mutations that must fail.** Change the materials ratio default; apply 7.4 to a building without a list; add rent on top of the full lifestyle; change the housing share in one place only; remove the Signal Lost exemption; change the quarter or half share; let repair hours count toward R; reuse the base-scale crew for repairs; charge a household for a vacant residence; add a deterioration schedule; mark RF-98 closed alone or count it twice; close RF-100 or RF-101 without a decision.

## 11. Verification of this report
`tests/canonical-integrity-rf57-99-100-101-report.test.mjs` pins the reproduced figures and the register rows (unchanged statuses, 15 blocking). Only that test file was added to the harness test list; no existing mutation or test expectation changed and the full mutation harness was **not** run (only the node suite and the targeted new tests).
