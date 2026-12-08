# Consolidated decision register (2026-12-08)

Status: **decisions requested; nothing here is approved.** Each row gives the exact proposed rule, the evidence source, dependencies and a recommendation. Tools named can be re-run to reproduce every figure. Already approved items (F20A reference parameters, F22C annual 10%, F22D scales, F22E bases) are not repeated.

| Id | Decision | Exact proposed rule | Source | Depends on | Recommendation |
|---|---|---|---|---|---|
| DR-01 | F20A conversions | A sale unit is not a complete ration; convert by kcal per unit divided by 2,000; 26 foods with no energy basis stay unconverted | F20A 5a, `agri_reconcile.py` | energy basis for 26 foods | **Author decision: approved 2026-12-08, Option B with safeguards.** Method approved. The 26 values are researched (F20A 5c, `DZ-FOOD-ENERGY-BASIS.proposed.json`) and stay Proposed pending the author's review; no price or BVU changed; RF-12 stays open. Open: dried meat reference, jam jar size, hard bread unit weight, in-shell shellfish |
| DR-02 | F20A shortage handling | unmet rations are shortages, never debt; F20 counters 4/7/21 and 0.25 recovery apply; no new hunger system | F20A 5b | none | approve |
| DR-03 | F20A livestock defaults | five animals with forage acres, care days, water units, mortality, births, seasons; below half fed means 40% output, no births, mortality doubled | F20A 6 | livestock date eligibility | approve with review of mortality and birth rates |
| DR-04 | F20A price disparity | catalogue prices potatoes about 4.3 BVU and eggs about 4.8 BVU per ration-equivalent against grain 1.33 | `agri_reconcile.py` | catalogue owner | review prices; no change proposed |
| DR-05 | F22C backlog | full: none; 50% to under 100%: carry the shortfall; under 50%: one step; backlog of one year's requirement forces a step; at most one step a year | F22C 3-4 | none | approve |
| DR-06 | F22D crew mix | 15% lead at required level, 35% skilled one level below, 50% labor at level 2 (family house 1,525 BVU against 3,000 all-specialist) | F22D 6.2 | playtest | approve as adjustable default |
| DR-07 | F22D era factors | hours multiplied by Core 0.41, Signal Lost 0.70, Dead Zone 1.00; site 0.90/1.00/1.25/1.50; curing 0/7/14/28 days | F22D 6.1, 6.3 | none | approve; Signal Lost 0.70 is an assumption |
| DR-08 | F22D infrastructure | eight items with hours per unit (well 10 h/ft, trench 0.6 h/ft, fence 0.3 h/ft, others) | F22D 6.4 | pipe and wire materials | approve rates as defaults |
| DR-09 | DESIGN-NOTES 7.4 size classes | generic classes (clinic 2,000 h) differ from the approved clinic mapping (4,500 h); pointer added, rows unchanged | DESIGN-NOTES 7.4 | none | confirm that F22D governs named facilities |
| DR-10 | F22F capacities | ten functions; operational = min(installed x condition x time, staffing, inputs); densities and staffing ratios | F22F | playtest | approve structure; adjust numbers after play |
| DR-11 | F22G rent reference | reference rent = min(cost rent, 25% of productive value); cost rent = (value x (1/life + 2%) + upkeep) x market state; lives 40/60/30/80 years | F22G 4 | Core prices, land procedure | approve procedure; hold numbers |
| DR-12 | F22G Core wage mapping | Core dollar wage = F18A income band / 21.7 days (level 1 bottom of Entry, 2 Entry midpoint, 3 Skilled, 4 Experienced, 5 Senior midpoint) | F22G 2-3 | author | approve or replace |
| DR-13 | Dead Zone land value | landlord share 25% of net yield gives 144 BVU per acre per year; the ration anchor makes land far more valuable than labor | F22G 5 | none | decide the share; consider whether wages or the anchor need review |
| DR-14 | F22H materials | 17 forms (MAT-086 to MAT-102), trade units by dimension and density, bulk and small packages, labor-content DZ BVU, six equipment records | F22H | Core prices | approve forms; hold prices |
| DR-15 | F22H wire valuation | catalogue values copper wire at 1 BVU per foot, so 1,500 ft of wiring is 1,500 BVU; a house takes off at 3,300 BVU (1,800 without wire) | F22H 6 | catalogue owner | review the wire valuation |
| DR-16 | Core dollar package prices | not set for the new forms | F22H 5 | author | decide whether to price the forms |
| DR-17 | O-080 archetype | EQ-146 Veterinary and animal-handling kit, 96 oz, C/C/Ra, 8.12 BVU; kit option A adds it (294 oz, 60.12 BVU) | O080 proposal | none | approve option A |
| DR-18 | F17C local candidates | seven factors, five states; activation creates no stock, price or date; GM decides silent factors within canon with recorded evidence | F17C | settlement resource data | approve in principle |
| DR-19 | Production start dates | 176 local items and 15 chains have no established date | F17B gaps | History owner | keep unresolved until canon supplies dates |
| DR-20 | F18C market procedure | five states 0.75/1/1.25/1.5/2 plus unavailable; crisis x3 and x10 exceptional; 75% buy; category limits | F18C | none | approve |
| DR-21 | Recipes | 50 Core recipes proposed; D8 approval pending | CRAFTING-RECIPES-CORE.json | crafting playtest | hold until a human crafting playtest |
| DR-22 | Catalogue merge | whether the F22H records merge into the approved materials file or stay separate | F22H 7 | DR-14 | keep separate until approved |
| DR-23 | Disclosure exceptions | EX-06 to EX-15 remain under review for disclosure reconciliation | disclosure tools | Global History handoff | decide in the Global History workstream |
| DR-24 | Playtest | C5b, C9a, S3c and P-01 to P-05 need human play | HUMAN-PLAYTEST-REGISTER | people | schedule sessions; do not mark done before |
| DR-25 | Second duplicate identifier: F17A | two documents use F17A: carry capacity and encumbrance (Mechanics/Equipment-and-Economy, approved 2026-12-01) and availability codes and era access (Rules/World-Systems, rule owner since 2026-12-06); proposal: renumber the availability document F17D and update about 40 references, or renumber carry capacity | housekeeping test | author choice of which to renumber | renumber the availability document, because carry capacity was approved first; not done without approval |
