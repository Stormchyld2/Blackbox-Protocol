# DR-14 to DR-25 consolidated decision matrix (2026-12-09)

Status: audit finding document, not canon. Each row was checked against its canonical source on 2026-12-09 (main after PR 132). The author's message of 2026-12-09 is **not** a blanket approval of DR-14 to DR-25. "Provisional" means the recommendation only preserves an established procedure and records unresolved findings. "Explicit" means it changes a value, creates a mechanic, changes canonical authority or changes publication structure and needs the author's own approval. No wage, yield, food price, land value or construction cost is changed by any row.

| DR | Audit title and source | Recommendation | Approval class | Gameplay change | New authorization to implement |
|---|---|---|---|---|---|
| 14 | F22H construction materials: 17 forms MAT-086 to MAT-102, trade units, packages, labor-content DZ BVU, six equipment records (`Mechanics/Crafting-and-Construction/F22H-...md`, Proposed) | Approve the 17 forms, units and packages as records; hold all prices | **Explicit** (promotes new catalogue records and a valuation method) | Yes: new buyable and craftable materials | Yes |
| 15 | F22H 6: catalogue value of 1 BVU per foot of wire makes 1,500 ft of building wire 1,500 BVU; a 1,000 sq ft house is 3,300 BVU of materials (1,800 without wire) | Preserve the catalogue value; record as a finding; no change | Provisional | No | No (a value change would need approval) |
| 16 | F22H 5: Core dollar package prices not set for the new forms | Leave unset; Core prices depend on DR-14 | Provisional | No | No |
| 17 | O-080 veterinary archetype EQ-146 (96 oz, C/C/Ra, 8.12 BVU; kit option A: 294 oz, 60.12 BVU) (`O080-VETERINARY-ARCHETYPE-PROPOSAL-2026-12-07.md`) | Approve option A, or leave O-080 unchanged and keep the archetype recorded | **Explicit** (changes an author-approved kit and adds an archetype) | Yes: kit contents | Yes |
| 18 | F17C local candidates: seven factors, five states; activation creates no stock, price or date (`F17C-...md`, Proposed) | Approve in principle as a procedure | **Explicit** (new activation mechanic, GM decides silent factors within canon) | Yes | Yes |
| 19 | F17B production start dates: 176 local items and 15 chains have no established date | Keep unresolved until canon supplies dates; no invented dates | Provisional | No | No |
| 20 | F18C Signal Lost market procedure: states x0.75/1/1.25/1.5/2 and unavailable, crisis x3/x10, 75% buy, category limits (Proposed; states approved 2026-12-07) | Provisional approval of the approved states and 75% rate; limits and thresholds stay proposed defaults | Provisional for approved parts; **Explicit** for proposed limits | Limits only | Yes, for the limits |
| 21 | Recipes: 50 Core recipes proposed; D8 pending | Keep Proposed; no playtest scheduling requested | Provisional | No | No |
| 22 | F22H catalogue merge into approved materials file | Keep separate until DR-14 is decided | Provisional | No | No |
| 23 | Disclosure exceptions EX-06 to EX-15 (Global History owner) | Defer to the Global History workstream; keep open | Provisional | No | No |
| 24 | Human playtest register: C5b, C9a, S3c, P-01 to P-05 | Keep the register; do not schedule or report playtests; author asked not to raise playtesting now | Provisional | No | No |
| 25 | Duplicate identifier F17A (see inventory below) | Verified inventory only; no rename until approved | **Explicit** (identifier and publication structure) | No | Yes |

## Detail per row
For every row: the **existing approved procedure** is stated first, then values affected, dependencies, findings and publication blockers.

- **DR-14.** Approved: the author's 2026-12-07 authorization to add the material families, trade units by dimension and density, and construction equipment; DZ material BVU only from the approved framework. Values affected: none existing; 17 new material records and six equipment records would gain canonical status. Dependencies: DR-22, DR-15, DR-16, F22D and F22H 6 house takeoff. Findings: five gaps and two partial coverages recorded (construction materials reconciliation); glass and wire sizes drive about 80% of the house takeoff (F22H 6). Blockers: property chapters until the materials valuation is accepted.
- **DR-15.** Approved: the existing catalogue valuation. Values affected: none. A foot of 12 AWG cable at 1 BVU is half a level 1 wage day, which is a possible catalogue defect, not changed here. Dependencies: DR-14, RF-70 and the construction-cost findings. Blocker: yes for property chapters if wire stays at 1 BVU. Candidate finding for registration: "catalogue wire valuation drives 45% of a house takeoff".
- **DR-16.** Approved: none. Values: none. Dependency: DR-14, F18 dollar conventions (Signal Lost and Core stay dollars). Blocker: Core price list incomplete for the new forms only if DR-14 is approved.
- **DR-17.** Approved: O-080 kit unchanged (2026-12-08). The proposal adds EQ-146 as a recorded archetype and shows option A. Values affected if approved: kit mass 198 to 294 oz and value to 60.12 BVU (equipment kit file, author-approved). Dependencies: OCCUPATION-INDEX, kit file, catalogue count (145 archetypes plus EQ-146). Blocker: no.
- **DR-18.** Approved: the 173 candidates stay a distinct class; no R11 defaults; GM keeps campaign authority within canon. Values: none. Dependencies: F17B, DZ catalogue, settlement resource data, F18. Findings: activation needs settlement resource data that does not exist. Blocker: no for rules; yes for settlement content.
- **DR-19.** Approved: F17B campaign-date filtering 2046 to 2051; no invented dates. Values: none. Dependencies: History owner, F17C. Findings: 15 chain dates, 176 item dates and 3 class dates unregistered. Blocker: yes for 2046 to 2050 campaigns using undated items.
- **DR-20.** Approved: the five states, the 75% buy rate, rejection of universal weekly limits (creator decisions 2026-12-07). Values: category limits and crisis x3/x10 thresholds remain proposed. Dependencies: F18, F17A availability, R11 defaults, Signal Lost dollars only. Blocker: no for approved parts.
- **DR-21.** Approved: none (50 recipes Proposed). Dependencies: crafting tools, DR-14 materials. Findings: recipe gameplay validation open. Blocker: yes for a crafting chapter.
- **DR-22.** Approved: none. Dependencies: DR-14, materials file. Blocker: no.
- **DR-23.** Approved: disclosure rule (classified history never player-facing). Findings: EX-06 to EX-15 remain. Dependencies: Global History. Blocker: yes for History-derived chapters only.
- **DR-24.** Approved: the human-playtest register records items; none is marked done. Playtest remains required for publication but not for manuscript drafting.
- **DR-25.** Approved: the housekeeping test permits only the open F17A duplicate. Values: none.

## DR-25 verified reference inventory (no rename applied)
Produced by `tools/integrity/f17a_inventory.py`; data in `F17A-REFERENCE-INVENTORY-2026-12-09.json` (every reference with file, line and basis).
- **Document 1, carry capacity and encumbrance:** `Mechanics/Equipment-and-Economy/F17A-Carry-Capacity-and-Encumbrance.md`, approved by the author 2026-12-01 (load bands, Athletics +5/10/15/20%, F19B travel loads). It is the F28 manifest `ruleId` "F17A", is cited by character sheets, GM-05, GM-09, the Players Handbook outline and several handbook and manifest tests.
- **Document 2, availability codes and era access:** `Rules/World-Systems/F17A-Availability-Codes-and-Era-Access.md` (owner of the C/R/Ra/U legend since 2026-12-06; the catalogue authority index points to it).
- **Identifier F17D:** unassigned. It appears once, in the decision register row DR-25. F17B and F17C exist and are Dead Zone documents.
- **Count:** 141 references in tracked files: 61 carry, 37 availability, 43 ambiguous (mixed or bare "F17/F17A" or manifest lines that need reading); about 20 files hold availability references. The decision register's estimate of about 40 holds for the availability document alone.
- **Recommendation if the author approves:** the carry document keeps F17A (earlier approval, manifest rule id, handbook and sheet dependencies). The availability document becomes F17D, changing its own title and the references classified availability, after each of the 43 ambiguous references is read. Historical records (CICA register, creator briefs, readiness baseline) keep their original wording and receive only a dated note, so no historical meaning changes. The manifest, `tests/fixtures/canonical-manifest.json`, the F28 tests, `tests/canonical-integrity-availability.test.mjs` and the housekeeping duplicate test change in the same pull request; nothing else.
- **Not combined with** any content change.

## Remaining choices for the author
See the approval table in the thread: one line per row marked Explicit.

## Status after the author's decisions of 2026-12-09
DR-14 forms, units and packages approved, prices held. DR-15, 16, 19, 21, 22, 23, 24 confirmed provisional. DR-17 Option A approved subject to verification; verification found overlaps with EQ-057, EQ-058 and EQ-045, so it was pending (O080-KIT-VERIFICATION-2026-12-09.md); variant A2 (57.62 BVU) was later approved and implemented as the bundled EQ-146 on 2026-12-09. DR-18 approved in principle. DR-20 approved states and 75% rate only. DR-25 approved conditionally: every one of the 141 references was reconciled individually (70 carry, 47 availability, 19 historical records or the duplicate test itself, **5 unresolved**), so the rename is **not applied** and DR-25 stays pending. Unresolved: GLOSSARY-AND-RULES-INDEX line 178; F28-Complexity-and-Optional-Rules lines 466, 511 and 841; CORE-RULEBOOK line 44. F17D is unused. The author or rule owner must say which document each of those five means.

## Final decision on DR-25 (2026-12-09, later the same day)
The five unresolved references were read in context and assigned (F28-Complexity lines 466, 511 and 841 and CORE-RULEBOOK line 44 to carry capacity; GLOSSARY line 178 reworded to name both documents). The availability document is now F17D and the carry document keeps F17A. DR-17: no existing equipment records exist for the halter and lead, hoof pick and nippers or dosing syringe, so the kit was not applied and the discrepancy was reported.
