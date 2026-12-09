# Final comprehensive audit (2026-12-09)

Status: audit report, not canon. Authorized by the author on 2026-12-09 as the single final audit against the approved baseline. It **declares nothing complete**: 17 blocking findings remain, no human playtest has been run, and 62 documents await author approval. Scope: Core, Signal Lost and Dead Zone paper rules, mechanics, supporting systems and canonical data only; no handbook, sheet, publication or software work.

## 1. Completed and verified corrections (since the audit began)
Verified by tests that compare committed records with fresh tool output and by mutation tests.
- Register, R11 availability categories, D5/F18C market procedure, identifier and stale-header housekeeping (F18B/F18C), crafting tools and kits (D10, D11, 53 kits), property and agriculture models (F20A, F22B to F22H), the food-energy basis (26 foods), shortage modes, livestock rules, wage and land reviews (DR-01 to DR-13), the subsistence design intent and the household production cycle (DR-26, DR-26B, DR-26C).
- This block: RF-93 (40% household work per worker, applied once), RF-87 (labor-supported-area rule, no second yield penalty) and RF-90 (competencies only in GM-adjudicated agricultural tasks), the verified shared labor budget (F20D 11) and the RF-70 equal-day reassessment (F20D 12).

## 2. Provisional procedures (approved provisionally or in principle, values unchanged)
F20A parameters, F22C annual maintenance, F22D scales and crew defaults, F22F capacities, F22G valuation and rental references, F22E claims, F20B intent, F20D household cycle, F22H forms, units and packages (prices held), F17C local candidates (approved in principle, no promotion), F18C (approved states and 75% rate; limits and thresholds provisional), DR-15, 16, 19, 21 to 24 (confirmed provisional).

## 3. Remaining publication blockers (12 blocking findings in the current register; 13 when this audit was written)
RF-01 (F22A placeholder "The GM approves any starting asset"), RF-08 (no Core or Signal Lost land valuation), RF-39, RF-40 (F22D competency mappings), RF-44, RF-45, RF-47 (F22D 6.5a size-class conflicts), RF-49, RF-50, RF-53, RF-54 (F22F sanitation function, capacity inconsistencies, undefined utility and demand), RF-57, RF-58 (F22G materials and upkeep overlap), RF-59, RF-60 (Dead Zone rent affordability), RF-62, RF-64 (wage conversion authority and Signal Lost wages), **RF-70** (agricultural return against wage: equal-day net return 24.2 to 24.9 times the level 1 wage, tenant 18.7 times; since accepted as a design decision, see the addendum) and **RF-86** (shared labor model: the procedure runs and tests pass, but the affordability analyses still assume 266 paid days and have not been recomputed on it). RF-70 was blocking when this report was written and was closed on 2026-12-09 as an accepted economic design decision (Option A). RF-86 was blocking when this report was written and was closed on 2026-12-09 after the labor correction (F20D 14); the counts in this report follow the register.

## 4. Unresolved numerical decisions
Wage scale against food prices and rents (RF-58 to RF-64, RF-70, RF-86); catalogue wire valuation at 1 BVU a foot (45% of a house takeoff) and all material prices (DR-14 held); Core and Signal Lost land value; 1,244 R11 availability values are Proposed; F20A biological and food-energy figures are Proposed; construction labor rates are adjustable defaults; the O-080 kit value (DR-17: the approved 60.12 BVU cannot be reproduced without duplicating EQ-057, EQ-058 and EQ-045; variants A1 57.00 and A2 57.62 BVU are submitted).

## 5. Contradictions and missing procedures
- Duplicate identifier F17A: 141 references reconciled individually (70 carry, 47 availability, 19 historical or register, 5 unresolved), so the F17D rename is not applied. Unresolved: GLOSSARY-AND-RULES-INDEX 178, F28-Complexity 466, 511 and 841, CORE-RULEBOOK 44.
- RF-94: quarter timing of completed field labor is not tracked.
- RF-88 indivisible units and rounding, RF-89 settlement food stock record, RF-91 only the annual cycle, RF-92 plot priority: nonblocking, deferred.
- F22A GM-authority wording (RF-01); F22G upkeep versus F22C deterioration overlap (RF-58); F22D generic size classes against named facilities (RF-44).
- 10 disclosure exceptions EX-06 to EX-15 remain with the Global History owner; no classified-history leak was found (454 files scanned, 0 path leaks, GM references match the pinned list).

## 6. Machine verification (re-run on main plus this block)
- Document classes: 84 Proposed or audit-owned documents, 10 approved canonical, 4 require reconciliation, 62 await author approval, 3 superseded, 5 reference-only, 0 unclassified.
- Paper scenarios: 16 PASS, 3 FLAG, 0 BLOCKED, 0 FAIL (the flags are C5b, C9a and S3c, human playtest findings). Era paper play E1 to E10: unchanged from the 2026-12-08 readiness assessment (8 PASS, 2 FLAG).
- Regression: full node suite passes; the mutation harness holds 591 real mutations with no unexpected result in the slices run for each block (equivalent mutations were retargeted).
- Findings register: 103 rows; 0 blocking, 52 nonblocking deferred, 12 dependent on human playtest, 39 closed by decision.

## 7. Authority, era applicability and executability
No wage, yield, food price, land value or construction cost was changed in this block. Signal Lost stays dollars only; Dead Zone BVU is never derived from dollars; classified history stays out of player-facing text. The household cycle, the shared labor budget and the labor-supported-area rule are executable end to end (tool, tests, mutations), which demonstrates structure, not that the household economy is balanced.

## 8. Readiness levels
Canonical foundation: partial. Consistency: consistent with open findings. Structural and regression: passing. Playtest readiness: not ready (blocking findings). Playtest validation: not started and not requested. Publication readiness: not ready.

Pull requests and commits for this block are listed in the thread report.

## Addendum, after the author's DR-25 decision (2026-12-09)
The five unresolved F17A references were read in context and assigned (four to carry capacity, one reworded), and the availability document was renamed F17D; the carry document keeps F17A. RF-02 is closed. Section 5 above records the state before that decision, in which the F17D rename is not applied. DR-17 (O-080 kit) is still pending a discrepancy report: no existing equipment records exist for the halter and lead, hoof pick and nippers or dosing syringe.


## Addendum, after the DR-17 implementation (2026-12-09)
DR-17 variant A2 was implemented as one bundled catalogue record, EQ-146 Veterinary field kit (60 oz and 9 h provisional assumptions, dollar price unset, C/C/C), added once to the O-080 kit at 57.62 BVU. The statement above that the approved figure cannot be reproduced without duplicating existing records describes the state before that decision. No other finding changed; RF-70 and RF-86 stay blocking.

## Addendum, after the RF-86 and RF-94 phase (2026-12-09)
All affordability tables that assumed 266 paid days were recomputed on the 159.6-day paid ceiling (F20D 14), eight household scenarios and a quarterly labor ledger were added (F20D 15, `labor_ledger.py`), RF-86 is closed, and RF-94 is retained with decisions D-94A to D-94C proposed. RF-70 stays blocking and separate. The Dead Zone household examples earlier in this report that use 266 paid days (for example 1.88 acres) are superseded by section 14 of the household document.

## Addendum 2026-12-09 (RF-70 Option A, RF-94 clarifications)
RF-70 is closed as an accepted economic design decision: values and mechanics are preserved and the 24.9 and 18.7 times ratios are a production comparison, not income (F20A 9a, F20B 1). Earlier statements in this report that RF-70 stays blocking describe the state before that decision. Blocking findings: 17. RF-94 stays open and nonblocking with seven dependencies (S1 to S7); the equal tending split and the 39.9-day quarter were not approved.

Addendum 2026-12-09 (RF-62 and RF-64): both are closed by the author's Option B decisions (F22G 9a). Blocking findings: 15.

Addendum 2026-12-09 (RF-01 and RF-08): both are closed by the author's Option A decisions (F22G 11, F07.1 7.1.13, F18B 5a, F22B 6). RF-01 and RF-08 were blocking when this report was written. The separate gap in real-property financing is recorded as RF-95, nonblocking and deferred, pending an author decision. Blocking findings: 13.

Addendum 2026-12-09 (N-1 to N-6): six findings were registered as RF-96 to RF-101. RF-96 (N-1 era-read crew) and RF-97 (N-2 residence upkeep against F22B 3 and F22C 5) are closed because their contradictions are eliminated (F22D 6.3b, F22G 12). RF-98 (N-3 materials basis) is linked to RF-57 and counted once. RF-99 (N-4 lifestyle housing double counting) and RF-100 (N-5 building damage repair) are blocking; RF-101 (N-6 vacant residence upkeep) is nonblocking pending impact verification. Blocking findings: 15.

Addendum 2026-12-09 (property economics, #151): RF-57 (with RF-98, counted once), RF-99 (Option B) and RF-101 are closed by the author's decisions (F22G 13 and 14, F22C 5, F18A). RF-100 stays blocking: the repair procedure is implemented (F22C 6a) but no rule says how a damage event reaches the condition it states. Blocking findings: 13.

Addendum 2026-12-09 (RF-100, #152): closed. Damage events resolve into a recorded condition by objective layer criteria (F22C 6b), with no event table, no automatic salvage, repair and reconstruction executing and the path tested. RF-101 pro rata accounting is confirmed. Blocking findings: 12.

Addendum 2026-12-09 (Block 2 simplification): RF-59 and RF-60 are closed because the standardized Dead Zone residential rent and affordability requirement was removed (F22G 16). 10 blocking findings remain. Earlier statements that they were blocking describe the state before that decision.
Addendum 2026-12-09 (rules completion sprint): RF-39, RF-40 (D1), RF-44, RF-45 (D2), RF-49, RF-53, RF-54 (D3) and RF-58 (D5) are closed by the author's decisions (F22D 6.4b and 6.5b, F22F 8, F22C 6c, F22G 15). 2 blocking findings remain after Block 2: RF-47 (reported crew and ladder conflicts) and RF-50 (warehouse storage figure awaiting numerical approval). Earlier statements in this report that these eight were blocking describe the state before those decisions.

Addendum 2026-12-09 (RF-47 and RF-50): both are closed by the author's decisions (F22D 6.5c: the ladder governs crews and projects above scale 10 are divided into subprojects; F22F 10: warehouse storage 32 units by the unchanged floor-area method). 0 blocking findings remain in the register. Earlier statements that they were blocking describe the state before those decisions.
