# F17A: Carry capacity, weight classes and encumbrance

Fictional tabletop reference. Companion to F17 (load reference), F19B (approved foot-travel burden effects), F11 (movement allowance) and F12 (combat). **Status: Approved by Jason 2026-12-01 (bands, penalties, derived load class and the Athletics capacity bonus); numbers still need playtest.** Values marked (P) were proposed in the draft and are now approved as written. Nothing here changes an approved number: F17's capacity formula and the F19B travel factors are kept exactly as they are. This file adds the percentage bands and the combat and skill penalties that F17 and F19B left open, so the Equipment & Combat sheet has rules to print.

## 1. What already exists (kept)
- Carry capacity C = effective STR x 0.5 kg, recorded in pounds as **C = STR x 1.10231 lb** (F17, approved unit reconciliation). The sheet prints C to the ounce, rounded down. STR 30 gives 33 lb 1 oz, STR 50 gives 55 lb 1 oz, STR 80 gives 88 lb 2 oz (each rounded down, never up).
- Load L = mass carried, containers and contents counted once, remote stock not counted (F17). Ratio R = L / C′, where C′ is the Athletics-adjusted capacity defined in section 4 (equal to C when no bonus applies).
- F17 derived travel load classes (retained in the approved F17A rules): R <= 1 normal, > 1 burdened, > 1.5 heavily burdened. F19B (approved 2026-11-30) applies burdened x0.75 and heavily burdened x0.5 to foot-travel speed, once.
- Modes: Standard counts items, not pounds; Advanced and Simulation track mass. Encumbrance is an **Advanced and Simulation** rule. In Standard the GM calls a load heavy only when it is plainly beyond what the character could carry (F17). Optional item bulk (0 to 3) stays as written in F17 and is not added to mass here.

## 2. Encumbrance bands (P)
The mockup's four percentage bands are adopted as the sheet's bands. Its 100 percent line is F17's "burdened" line, so the mockup's Overloaded band is F17's burdened and heavily burdened bands together. No F19B number moves.

| Band | R (share of C) | Skill checks (D100) | Encounter movement | Foot travel (F19B, unchanged) |
|---|---|---|---|---|
| Unencumbered | up to 50% | none | normal | normal |
| Encumbered | 51% to 75% | Stealth -10 | normal | normal |
| Heavily Encumbered | 76% to 100% | Stealth and Athletics -10 | walk allowance -1 metre (minimum 1) | normal |
| Overloaded | over 100% | Stealth and Athletics -20, Close Combat and Firearms -10 | walk allowance halved (round down, minimum 1), no sprint or run | burdened x0.75 up to 150%; heavily burdened x0.5 over 150% |

Notes:
1. Penalties use the ordinary +-10 modifier ladder (R03). They do not stack with each other: apply the single listed number per skill. Armor and weapon handling rules (F12A) are separate and unchanged.
2. Over **200%** of C the character cannot move under their own power unaided. Between 150% and 200% they may take one movement per round and no main action that round besides dropping load.
3. Dropping or stowing load re-computes the band immediately. Reading R is a GM and player bookkeeping step, not a roll.
4. Weight does not change the armor value, harm or any F12 number.
5. A mounted rider's, vehicle's or pack animal's capacity follows F19A and F12B, not this table.

## 3. Weight class (P): replaced by a derived field
The mockup's absolute classes (Light up to 60 lb, Standard 61 to 100, Heavy 101 to 150, Overload over 150) conflict with a capacity that scales with STR: a STR 50 character's capacity is 55 lb, so a 60 lb "Light" load is already Overloaded. Jason's ruling: drop the absolute classes. The sheet's weight-class spot is filled by a **derived Load class**: current load as a percentage of total capacity, and the band that percentage falls in (section 2). It is computed, never chosen.

## 4. Training to carry more: Athletics capacity bonus (P)
Jason asked that capacity be tied to a skill so a character can train to carry more. Athletics (STR) already covers lifting and hauling (F09B), so no new skill is added.

**Total capacity C' = C x (1 + A)**, where A comes from the character's underlying Athletics rating (not the competency bonus, not temporary modifiers):

| Athletics rating | A |
|---|---|
| 0 to 39 | +0% |
| 40 to 54 | +5% |
| 55 to 69 | +10% |
| 70 to 84 | +15% |
| 85 and over | +20% (cap) |

Calculate C′ from the STR-based capacity and applicable Athletics multiplier; round the resulting capacity down to the ounce for the sheet. Use the same recorded total capacity for all load classifications. The bonus is a multiplier on STR-based capacity, so STR stays the base and the largest effect is +20% (STR 50: 55 lb 1 oz becomes at most 66 lb 1 oz).

Interaction:
- C' replaces C everywhere the ratio R = L / C' is used: the four bands in section 2, the F17 burdened (over 100%) and heavily burdened (over 150%) lines, the F19B travel factors (x0.75, x0.5) and the 200% no-movement line. The factors themselves do not change, only where the thresholds fall, so F19B stays untouched and the bonus is not a second burden modifier.
- Starting Athletics is floor(STR/2), so an untrained STR 50 character (25) gets +0%. Reaching +5% (40) means 15 points of occupational, personal or advancement gains. The creation cap of 85 and advancement cap of 99 (F09) apply, so +20% is the end of a long road, advanced by the normal F10 marks (40 relevant active hours or a meaningful scenario each).
- Competency levels do not add to capacity (they would stack with Athletics and break the cap). Attribute changes, injuries or conditions that change effective STR change C first, then A applies.
- Temporary loss of Athletics (a contextual penalty) does not lower C'.
- Does not apply to vehicles, mounts or shared stock (F19A, F12B, F17).

## 5. Worked example
A character with STR 50 and Athletics 25 (C' = 55 lb 1 oz). Protective vest 8 lb, rigid helmet 3 lb, work clothing 4 lb, Rook Patrol 7 lb 1 oz, backpack 3 lb and 15 lb of gear: L = 40 lb 1 oz, R = 72.8% (shown as 72%), Encumbered: Stealth -10. Adding 20 lb of water and supplies makes L = 60 lb 1 oz, R = 109%: Overloaded, Stealth and Athletics -20, Close Combat and Firearms -10, walk allowance halved, foot travel x0.75. After training Athletics to 70 (+15%), C' = 63 lb 5 oz and the same 60 lb 1 oz load is R = 94.9% (shown as 94%): Heavily Encumbered, with no travel penalty.

## 6. Sheet fields (all fill in)
| Field | Source |
|---|---|
| Base capacity | STR x 1.10231 lb, to the ounce |
| Athletics tier and bonus | Athletics rating, table in section 4 |
| Total capacity (lb, oz) | C' |
| Current load (lb, oz) | Sum of carried item masses, including containers and contents |
| Load class | Load as % of C' and the band name (replaces the weight-class row) |
| Band tick boxes | The four bands of section 2, ticked by the derived band |
| Penalties | Printed from the band: skill modifiers, walk allowance, foot-travel factor |

## 7. Rulings (2026-12-01)
1. Four percentage bands and penalties approved; Advanced and Simulation only; absolute weight-class row dropped in favour of the derived load class.
2. Athletics capacity bonus approved: +5/10/15/20% at Athletics 40/55/70/85, cap +20%.
3. **Carried food and water count toward Advanced and Simulation load (approved in principle 2026-12-09, PR 159).** Food and water a character carries contribute to carried load at the mass of the catalogue record that holds them (a pack, case, bottle or jug record with its listed mass), using only existing approved mass values. Standard is unchanged: it counts items, not pounds. **No food ration-unit mass is defined (water has its own simplified mass in (d)), and by author decision 2026-12-10 none will be (RF-103): food mass and food energy are separate.** A ration unit is 2,000 kcal of food energy, not a mass; different foods with the same energy weigh very different amounts, so no universal mass per ration unit exists and none is derived or assumed **Standard** keeps abstract ration accounting, days of supply and its existing inventory rules, and never needs mass. **Advanced** takes carried food mass from the inventory record of the food (the catalogue record, or the lot's recorded sale-unit mass) and takes ration quantities independently from the approved nutritional conversion (F20 item 8, F20A, the packaged-food and food-energy tables); neither is computed from the other. **Simulation** applies the same separation and keeps the storage, preservation, spoilage and consumption mechanics that apply to each lot. **Abstract or unidentified provisions** (food that enters inventory with no catalogue record) need an explicitly established physical mass wherever the complexity level counts mass, set through the existing GM-defined item and inventory procedures; where no record supplies a mass the GM does not invent one from rations. Consumption keeps the two synchronized lot by lot: eating removes rations from the lot, a loose lot's own units fall and its mass follows its own units, and a packaged lot keeps its gross catalogue mass until it is empty (rule (c)). The executable reference is `tools/integrity/food_inventory.py`. **Editorial rules (author direction 2026-12-09):** (a) a carried package counts **once at its existing gross catalogue mass** (container and contents together); a second container mass is never added. (b) Days of supply (F20) is **never used as a mass-conversion formula**: no mass per ration, per day or per person is derived from it. (c) A **partly consumed package keeps its catalogue mass for encumbrance until it is empty**, then leaves the load; this is the simplified accounting, and load is recomputed only when a meaningful change could shift the band, never meal by meal. (d) **Water mass (author-approved 2026-12-10).** Carried water counts in Advanced and Simulation load at **2.1 lb per US quart** (33.6 oz), a simplified gameplay mass, not a redefinition of the quart. One quart is one F20 water ration unit, so N carried water units are N quarts. A reusable container counts at its listed empty mass plus the quarts it actually holds times 2.1 lb, never more than its stated capacity; a five-gallon jug (20 quarts) holds at most 20. Count the water once: a record sold already filled counts at its gross catalogue mass under (a) and gets no water mass added, and water mass is never also derived from days of supply under (b). A container whose record states no capacity is not given an invented one. Recompute only when a meaningful change could shift the band, never per drink (c). Standard is unchanged (items, not pounds), and water consumption rates are unchanged. **Dead Zone water vessels (author-approved 2026-12-10).** Their reference capacities and empty masses are in `World/Equipment-and-Commerce/DZ-WATER-VESSELS.json`: water barrel 30 US gal (120 quarts), 78 lb empty; water container 1 US gal (4 quarts), 8 oz empty (a derived, creator-approved gameplay reference assumption, not an independently sourced physical specification); water storage vessel 5 US gal (20 quarts), 40 oz empty (full: 330 lb, 8.9 lb, 44.5 lb). A container is acquired empty unless its record or the declared fiction says otherwise; acquiring a container, acquiring water and holding a filled container are separate events; a transfer conserves quarts and cannot exceed the destination's free capacity; emptying a vessel removes the water mass and keeps the vessel's empty mass. (e) Food and water consumed by animals (F19A section 6) are supply costs, not load; water that is carried counts under (d) whoever will drink it. Standard play is unaffected.
