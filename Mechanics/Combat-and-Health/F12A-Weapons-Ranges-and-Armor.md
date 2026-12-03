# F12A — Weapons, Ranges and Armor (combat numbers pack)

Fictional tabletop reference. Companion to F12 (combat procedure and harm formula) and F17 (equipment records). **Status: Approved by Jason 2026-11-30 (all judgment calls, as drafted); numbers still need playtesting.** Every number here sits on the existing scales: D100 attack checks, the R03 modifier ladder (±10 steps), the D20 harm conversion with Low/Moderate/High/Extreme profiles (+0/+1/+2/+3), degree bonuses and armor 0–3 with the approved stacking cap of 3 (playtest required). Nothing here adds a die, a roll or a pool. Profiles and modifiers are game abstractions, not real-world weapon performance.

**Authority.** F12 owns the harm formula and range-band procedure. This file owns the *numbers* that equipment entries point to: harm profile per weapon class, the range-band modifier table, per-entry firearm statistics for FW-001 to FW-024, ammunition and reload costs, and armor ratings and coverage. `Mechanics/Combat-and-Health/FIREARM-COMBAT-STATS.json` is the machine-readable copy of the firearm table (checked against this file by `tests/f12a-weapons-reference.test.mjs`). The catalogue rows (EQ-xxx, FW-xxx) keep price, mass and availability and point here for combat numbers.

**Marking.** *Canon* means it restates an approved rule (DESIGN-NOTES 4.1, 4.2, 7.1 and the catalogue's generic EQ-098 to EQ-104 entries). *(P)* marks a judgment call that is not restated canon; Jason approved every (P) as drafted on 2026-11-30 (Section 9). The marker stays so playtests know which values were design choices.

## 1. Harm profile by weapon class

Canon sets the class defaults (DESIGN-NOTES 7.1): unarmed and improvised Low; light hand weapons Moderate; heavy hand weapons, bows and handguns High; long guns Extreme. This pack keeps those defaults and fills the classes canon does not name.

| Class | Profile | Basis |
|---|---|---|
| Unarmed (fists, kicks, grapple strikes) | Low | Canon |
| Improvised object | Low; Moderate if the object is solid, heavy and hard (pipe, hammer-sized tool) | Canon Low; the Moderate rider resolves the EQ-029/EQ-098 conflict (P) |
| Light hand weapon (knife, hatchet, baton, club, crowbar, utility tools with a striking or cutting head) | Moderate | Canon |
| Heavy hand weapon (felling axe, machete, brush blade, heavy hand weapon EQ-100) | High | Canon |
| Chainsaw used as a weapon | High, two-handed, −10 unwieldy; needs fuel and a start action | (P), resolves EQ-042 |
| Thrown light object or knife or hatchet | Low; Moderate for a knife or hatchet | (P) |
| Bow, crossbow | High | Canon |
| Handgun (FW-001 to FW-005) | High | Canon |
| SMG and PDW (FW-017 to FW-019) | High | (P), pistol-caliber class not named in canon |
| Light rifle (.22 rifles FW-011, FW-021) | High | (P), one step under the long-gun default |
| Rifles, heavy rifle, shotguns, muzzleloader, support weapons | Extreme | Canon (long guns) |

Specific entries override the class default only where Section 4 or Section 6 says so. Knife entries KN-001 to KN-016 stay Moderate except the approved heavy chopping and clearing blades (High), exactly as the equipment manual already states; no named model gets a damage edge.

## 2. Range-band modifiers

Range stays abstract (engaged, near, far, out of reach). The modifier applies to the attacker's D100 target as a distinct situational modifier. Out of reach is infeasible for every weapon. Do not add it on top of difficulty already chosen for the same circumstance (F12: no double counting).

| Weapon class | Engaged | Near | Far | Basis |
|---|---:|---:|---:|---|
| Unarmed and hand weapons | +0 | infeasible | infeasible | Canon (engaged only) |
| Thrown | infeasible | −10 | infeasible | (P) |
| Bow | −20 | +0 | −20 | Jason 2026-11-30: no penalty near, −20 far; engaged (P) |
| Crossbow | −10 | +0 | −20 | Same as bow per Jason's bow ruling (P for crossbow); engaged (P) |
| Handgun, SMG | +0 | +0 | −20 | Canon far −20; engaged and near +0 |
| PDW | +0 | +0 | −10 | (P) |
| Rifle, carbine (all except below) | −10 | +0 | +0 | Canon near and far; engaged −10 (P) |
| Light rifle, muzzleloader | −10 | +0 | −10 | (P) |
| Shotgun | +0 | +0 | −30 | (P) |
| Heavy rifle (FW-020) | −20 | +0 | +0 | (P) |
| Support weapon | −20 | +0 | +0 | (P) |

Cover (−10 partial, −20 substantial) and darkness (F12B) stack with these as distinct modifiers. The engaged penalty for long guns represents an unwieldy weapon at arm's length; it does not make the shot infeasible.

**Heavy.** Heavy weapons (FW-020, FW-023, FW-024) take an additional −10 (FW-020) or −20 (FW-023, FW-024) unless **braced**. Bracing costs the movement allowance to set up on a support, bipod or prone position, lasts until the user moves, and is not a bonus. It only removes the penalty.

## 3. Handling

- **One-handed or two-handed.** Handguns are one-handed. Everything else listed is two-handed. A two-handed weapon cannot be used with a hand occupied by a hold (F12 grappling).
- **No hit locations.** Armor and cover apply as F12 states. There is no aimed-shot table; the Advanced functional objective option (−20) remains the only targeting rule.
- **Suppress area.** A Suppress action from a support weapon (FW-023, FW-024) may cover up to the near band; everything else covers one engaged band or a described doorway, corridor or window (GM's call, F12 Suppress otherwise unchanged).

## 4. Firearm statistics, FW-001 to FW-024

Capacity, feed and mass come from the catalogue and are not changed. "Rapid fire" is the F12 tag: *Press* allows the +10 Press option; *Press + Suppress* allows both; a dash means neither is available. Profile cells marked (P) are exceptions to canon class defaults.

| ID | Model | Class | Profile | Engaged | Near | Far | Capacity (feed) | Reload (Advanced) | Rapid fire | Handling |
|---|---|---|---|---:|---:|---:|---|---|---|---|
| FW-001 | Alder V9 | Handgun | High | +0 | +0 | −20 | 17 (magazine) | Movement (ready magazine) / main action (loose) | Press | One-handed |
| FW-002 | Alder C9 | Handgun | High | +0 | +0 | −20 | 12 (magazine) | Movement (ready magazine) / main action (loose) | Press | One-handed |
| FW-003 | Hartwell M38 | Handgun | High | +0 | +0 | −20 | 6 (cylinder) | Main action (loose) / movement (speedloader AX-012 if it fits) | - | One-handed |
| FW-004 | Hartwell M357 | Handgun | High | +0 | +0 | −20 | 6 (cylinder) | Main action (loose) / movement (speedloader AX-012 if it fits) | - | One-handed |
| FW-005 | Vesper H45 | Handgun | High | +0 | +0 | −20 | 8 (magazine) | Movement (ready magazine) / main action (loose) | Press | One-handed |
| FW-006 | Rook AR-15 | Rifle | Extreme | −10 | +0 | +0 | 20 (magazine) | Movement (ready magazine) / main action (loose) | Press + Suppress | Two-handed |
| FW-007 | Rook Patrol | Rifle | Extreme | −10 | +0 | +0 | 30 (magazine) | Movement (ready magazine) / main action (loose) | Press + Suppress | Two-handed |
| FW-008 | Northfield P308 | Rifle | Extreme | −10 | +0 | +0 | 10 (magazine) | Movement (ready magazine) / main action (loose) | Press + Suppress | Two-handed |
| FW-009 | Northfield Trail | Rifle | Extreme | −10 | +0 | +0 | 5 (internal) | Main action | - | Two-handed |
| FW-010 | Hartwell Timber | Rifle | Extreme | −10 | +0 | +0 | 6 (tubular) | Main action | - | Two-handed |
| FW-011 | Alder Field .22 | Light rifle | High (P) | −10 | +0 | −10 | 10 (magazine) | Movement (ready magazine) / main action (loose) | - | Two-handed |
| FW-012 | Vesper DMR | Rifle | Extreme | −10 | +0 | +0 | 10 (magazine) | Movement (ready magazine) / main action (loose) | Press + Suppress | Two-handed |
| FW-013 | Marshland Twelve | Shotgun | Extreme | +0 | +0 | −30 | 5 (tubular) | Main action | - | Two-handed |
| FW-014 | Marshland Sixteen | Shotgun | Extreme | +0 | +0 | −30 | 2 (chambers) | Movement | - | Two-handed |
| FW-015 | Marshland Twenty | Shotgun | Extreme | +0 | +0 | −30 | 4 (tubular) | Main action | Press | Two-handed |
| FW-016 | Rook Breacher | Shotgun | Extreme | +0 | +0 | −30 | 6 (tubular) | Main action | - | Two-handed |
| FW-017 | Vesper K9 | SMG/PDW | High (P) | +0 | +0 | −20 | 20 (magazine) | Movement (ready magazine) / main action (loose) | Press + Suppress | Two-handed |
| FW-018 | Vesper S9 | SMG/PDW | High (P) | +0 | +0 | −20 | 30 (magazine) | Movement (ready magazine) / main action (loose) | Press + Suppress | Two-handed |
| FW-019 | Alder PDW | SMG/PDW | High (P) | +0 | +0 | −10 | 20 (magazine) | Movement (ready magazine) / main action (loose) | Press + Suppress | Two-handed |
| FW-020 | Northfield Summit | Heavy rifle | Extreme | −20 | +0 | +0 | 5 (magazine) | Movement (ready magazine) / main action (loose) | - | Two-handed; Heavy (-10 unless braced) |
| FW-021 | Hartwell Wayfarer | Light rifle | High (P) | −10 | +0 | −10 | 1 (single) | Movement | - | Two-handed |
| FW-022 | Hartwell Ember | Muzzleloader | Extreme | −10 | +0 | −10 | 1 (single charge) | Two main actions | - | Two-handed |
| FW-023 | Rook SAW | Support | Extreme | −20 | +0 | +0 | 100 (belt) | Main action (new belt box) | Press + Suppress | Two-handed; Heavy (-20 unless braced) |
| FW-024 | Rook GPMG | Support | Extreme | −20 | +0 | +0 | 100 (belt) | Main action (new belt box) | Press + Suppress | Two-handed; Heavy (-20 unless braced) |

**Reading the table.** A bolt, lever, pump, break-action or single-shot arm cannot Press or Suppress. Working the action is part of the attack and costs nothing extra. Bolt and lever rifles trade rate of fire for the same Extreme harm and a deeper "every shot counts" feel; precision and support rifles differ from carbines by capacity, handling and mass, not by a larger profile, because the profile scale already tops out at Extreme.

## 5. Ammunition and reload (Advanced and Simulation)

Standard mode is unchanged: one abstract ammunition use per firing encounter, no reload bookkeeping (F12, catalogue "Standard/Advanced boundary").

In Advanced and Simulation:

| Event | Loads spent | Notes |
|---|---:|---|
| Ordinary attack | 1 | Including bolt, lever, pump and break-action cycling. |
| Press | 3 | Only on weapons tagged Press. Attack spends the loads even on a miss. (P) |
| Suppress | 6 | Only on weapons tagged Press + Suppress. (P) |
| Bow or crossbow attack | 1 projectile | Recovery per the existing projectile rules. |

Reload cost is set by the feed type, which is printed per entry in Section 4:

| Feed | Cost to reload |
|---|---|
| Detachable magazine, ready magazine in hand reach | Movement allowance (canon proposal) |
| Detachable magazine, loading loose rounds | Main action |
| Revolver cylinder | Main action loose; movement allowance with a matching speedloader (AX-012 only where the cylinder profile matches) |
| Tubular or internal magazine | Main action, refills up to capacity |
| Break-action (two chambers) or single shot | Movement allowance |
| Belt box (100 loads, FW-023, FW-024) | Main action to swap a loaded box |
| Single-charge muzzleloader (FW-022) | Two main actions (P) |

A weapon that cannot spend the loads an action costs cannot take that action. A reload never exceeds capacity or the loads actually held in inventory. A relevant critical failure may jam or empty the weapon, costing a main action to clear (F12), and is not guaranteed breakage.

## 6. Hand weapons, bows and thrown weapons

| Weapon | Profile | Bands | Hands | Notes |
|---|---|---|---|---|
| Unarmed | Low | Engaged | Any | No tools. |
| Improvised object (EQ-098, EQ-029) | Low, or Moderate if solid and heavy | Engaged | 1 | Improvised use is already a −10 tool modifier where the object is a tool used wrongly; do not add a second −10 for the same object. |
| Baton or club (EQ-099) | Moderate | Engaged | 1 | |
| Knife, hatchet, hammer, crowbar, utility knife (EQ-029, 031, 034, 050, KN) | Moderate | Engaged | 1 | |
| Felling axe (EQ-032) | High | Engaged | 2 | |
| Machete, heavy hand weapon, brush blade (EQ-049, EQ-100, KN-016) | High | Engaged | 1 (EQ-100: 2) | |
| Chainsaw (EQ-042) | High | Engaged | 2 | −10 unwieldy; start action first; fuel use per F20. (P) |
| Bow (EQ-101) | High | See Section 2 | 2 | 1 projectile per attack; draw is part of the attack. |
| Crossbow (EQ-102) | High | See Section 2 | 2 | Reload is a main action (canon). |
| Thrown object, knife or hatchet | Low, or Moderate for knife and hatchet | Near only, −10 | 1 | One use; the item lands near the target. (P) |

Close Combat remains the skill for hand weapons, Archery for bows and crossbows, Firearms for guns, Athletics for throwing. Hand weapons grant no reach, parry, disarm or bonus rules; the defender's reaction is the existing Close Combat or DEX defense.

## 7. Armor

Armor rating A is 0–3, applies once per hit after harm is computed, and only to harm types the piece genuinely protects against. Worn pieces add together and the total is capped at **3** (approved 2026-11-30; playtest required; originally provisional in PR #18). Armor does not mitigate falls or collisions unless an entry says so (F13, F12B).

**Harm types for coverage:** Projectile, Cut and pierce, Impact, Fire and heat, Chemical and toxic, Electrical, Abrasion. A piece lists which it covers.

| Armor | Catalogue | A | Covers |
|---|---|---:|---|
| Heavy work clothing | EQ-090 | 1 | Abrasion, minor impact, cut and pierce from light blades only |
| Hard hat | EQ-092 | 1 | Impact (falling and thrown debris) |
| Protective vest | EQ-095 | 2 | Projectile, cut and pierce |
| Rigid helmet | EQ-096 | 1 | Impact, projectile (P: catalogue said 1–2) |
| Protective suit, chemical | EQ-097 | 1 | Chemical and toxic, fire only if the entry says so (P) |
| Respirator | EQ-094 | 0 | Airborne toxins only, as a separate protection rule (F13 exposure), no armor value |

Stacking examples. Work clothing (1) plus vest (2) plus helmet (1) is 4, capped at 3. Hard hat plus helmet on the same head is one head protection: count the higher piece only (P). A vest against fire adds nothing.

**Heavier armor.** Armor 3 comes only from stacking in the current catalogue. A dedicated armor 3 plate-class piece is **not** added here: it needs an approved catalogue entry, an availability tier and a mass decision first. No new armor item is invented by this pack.

## 8. Analytical balance (exact enumeration, not playtest)

Per-attack figures for attack target 50 against defense target 50 (hit chance 37.2%), defender HP 8, enumerated over all D100 pairs, 20 D20 faces and degree bonuses. Same method as `Development/Audits/D20-COMBAT-BALANCE-AND-DICE-MIGRATION-2026-11-26.md`.

| Profile | Armor | Hit % | Expected HP loss per attack | Chance of ≥8 loss in one hit |
|---|---:|---:|---:|---:|
| Low | 0 | 37.2 | 1.25 | 0% |
| Moderate | 0 | 37.2 | 1.63 | 0.2% |
| High | 0 | 37.2 | 2.00 | 2.6% |
| High | 2 | 37.2 | 1.25 | 0% |
| Extreme | 0 | 37.2 | 2.37 | 8.0% |
| Extreme | 2 | 37.2 | 1.63 | 0.2% |
| Extreme | 3 | 37.2 | 1.25 | 0% |

Range effect: a High handgun at far (−20) with attack target 50 hits a defender at target 50 only 20.8% of the time (expected loss 1.12), versus 37.2% (2.00) at near. A rifle at far has no penalty, so the far band separates handguns from rifles by hit chance, not by harm. These are mathematical conversions. They are **not** encounter pacing evidence; F36 playtests must still check low-HP vulnerability (at HP 3 a single standard Low hit incapacitates 50% of the time, conditional on the hit) and whether the −20 far penalty makes handguns feel useless.

## 9. Judgment-call register (all approved 2026-11-30, playtest required)

1. Light rifles (.22) High, one step under the Extreme long-gun default.
2. SMG and PDW High (pistol caliber), not Extreme.
3. Engaged-range penalties: rifles −10, heavy rifle and support weapons −20, bow −20, crossbow −10; handguns, SMG, PDW and shotguns +0.
4. Far-range penalties: shotgun −30, PDW −10, light rifle and muzzleloader −10.
5. Bow: no penalty near, −20 far (Jason, 2026-11-30). The crossbow takes the same near and far values for consistency (P); engaged −20 bow and −10 crossbow remain (P).
6. Press spends 3 loads, Suppress 6 (previously only validation scenarios).
7. Which weapons are tagged Press or Press + Suppress (semi-automatic and automatic arms only).
8. Heavy tag and bracing for FW-020, FW-023, FW-024.
9. Muzzleloader reload: two main actions.
10. Chainsaw High with −10; thrown weapons Low or Moderate near only −10; improvised Moderate rider.
11. Armor values: rigid helmet 1 (not 1–2), chemical suit 1, respirator 0; one-head-protection rule.
12. No armor 3 item added.

## 10. Dependencies and tests

Owner of the harm formula: F12. Injury classification: F13. Equipment records: F17 and `World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md`. Conditions, area effects and vehicles: F12B. `tests/f12a-weapons-reference.test.mjs` checks that all 24 firearms are present once, profiles and band modifiers are on the allowed scales, capacities match the catalogue, the markdown table matches the JSON copy, and the Section 8 figures reproduce by enumeration.
