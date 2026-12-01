# F17A: Carry capacity, weight classes and encumbrance

Fictional tabletop reference. Companion to F17 (load reference), F19B (approved foot-travel burden effects), F11 (movement allowance) and F12 (combat). **Status: Proposed for Jason's ruling.** Every value marked (P) is a proposal. Nothing here changes an approved number: F17's capacity formula and the F19B travel factors are kept exactly as they are. This file adds the percentage bands and the combat and skill penalties that F17 and F19B left open, so the Equipment & Combat sheet has rules to print.

## 1. What already exists (kept)
- Carry capacity C = effective STR x 0.5 kg, recorded in pounds as **C = STR x 1.10231 lb** (F17, approved unit reconciliation). The sheet prints C to the ounce, rounded down. STR 30 gives 33 lb, STR 50 gives 55 lb 1 oz, STR 80 gives 88 lb 3 oz.
- Load L = mass carried, containers and contents counted once, remote stock not counted (F17). Ratio R = L / C.
- F17 provisional bands: R <= 1 normal, > 1 burdened, > 1.5 heavily burdened. F19B (approved 2026-11-30) applies burdened x0.75 and heavily burdened x0.5 to foot-travel speed, once.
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

## 3. Weight class (P): conflict with the mockup
The mockup shows four absolute classes: Light (up to 60 lb), Standard (61 to 100), Heavy (101 to 150), Overload (over 150). They cannot sit beside a capacity that scales with STR: a STR 50 character's capacity is 55 lb, so a 60 lb "Light" load is already 109% and Overloaded. Reading the classes as capacity classes does not work either: Light would cover STR 54 and below (nearly every character), Heavy would need STR 91 or more, and Overload would be unreachable.

Recommendation: **drop the absolute weight class row** and print the four encumbrance bands plus capacity and current load, which carry the same information. If Jason wants a class row anyway, use the character's capacity: Light below 45 lb (STR 40 and below), Standard 45 to 66 lb (STR 41 to 60), Heavy 67 lb and over (STR 61 and over), with no Overload class (P). It would be for display only and carry no rule.

## 4. Worked example
A character with STR 50 (C = 55 lb 1 oz). Protective vest 8 lb, rigid helmet 3 lb, work clothing 4 lb, Rook Patrol 7 lb 1 oz, backpack 3 lb and 15 lb of gear: L = 40 lb 1 oz, R = 73%, Encumbered: Stealth -10. Adding 20 lb of water and supplies makes L = 60 lb 1 oz, R = 109%: Overloaded, Stealth and Athletics -20, Close Combat and Firearms -10, walk allowance halved, foot travel x0.75.

## 5. Sheet fields
Capacity (lb, oz), Current load (lb, oz), the computed ratio and band, and four tick boxes. Mark the bands as Proposed in the creator until ruled.

## 6. Decisions for Jason
1. Approve the four percentage bands (section 2) with the F17 and F19B lines kept? 
2. Approve the proposed penalties, or choose smaller ones? They are the only new numbers.
3. Drop the absolute weight class row (recommended), or print the capacity-class version?
4. Keep encumbrance Advanced and Simulation only (recommended)?
