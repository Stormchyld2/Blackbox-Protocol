# Advisory design assessment: comparative TTRPG review (2026-12-09)

Status: **advisory design assessment, noncanonical.** Proposals 2 and 4 to 7 are **approval pending (Jason)** and not implemented; proposals 1 and 3 were approved on 2026-12-09 and are recorded where marked. No rule, value or canon is changed. It does not repeat the scenario results in BLOCK6-INTEGRATION-2026-12-09.md. Comparisons come from general knowledge of the published systems, not from fresh research. Cyberpunk RED is used only for equipment, repair and scarcity; its housing, rent and lifestyle economics are deliberately not considered.

## 1. How the three games handle each area

| Area | D&D (5e family) | Call of Cthulhu (7e) | Cyberpunk RED (selective) |
|---|---|---|---|
| Survival and resources | Abstract: a day of rations and water, a Constitution save only when a character goes without. Most tables ignore it unless the fiction makes it matter. | Almost none. Time, sanity and money are the pressures; hunger appears only when the scenario makes it. | Light. Wounds, stabilization and scarcity of medical care matter more than food. |
| Crafting and repair | Downtime activity: a flat gold-per-day rate and a tool proficiency; no roll for ordinary work. | Skill roll (Mechanical Repair, Electrical Repair) only when failure is interesting; Hard or Extreme difficulty for hard jobs. | Skill plus Stat roll against a DV; quality and parts matter; fixers supply what a character cannot make. |
| Equipment and encumbrance | Weight is optional; the common default is carrying capacity or slot-style counting. Gear is tracked mostly when it is consumed (ammunition, rations, torches). | No encumbrance rules in practice; the Keeper decides what is plausible to carry. | Gear lists are tiered by quality and cost; weight is rarely tracked. |
| Economy and acquisition | Price lists in gold, with wealth as a loose background. Shops are always open. | Credit Rating skill replaces bookkeeping: one roll decides whether a purchase is within means. | Eurobuck price lists with tiers, plus fixers and street prices. |

Common pattern: **bookkeeping is reserved for scarce, decision-driving items; everything routine is one decision or one roll.** The games that keep depth do it through consequences and choices, not accounting.

## 2. Where Blackbox Protocol already matches that pattern

- Routine work needs no roll and important work needs one D100 (like Call of Cthulhu).
- Survival uses days of supply with a lookup only on shortage (like D&D).
- Per-character income and lifestyle is one monthly figure, calculated once.
- Three eras keep currency distinct without a universal exchange rate.
- Cost to a GM per scenario in the Block 6 runs: 1 to 7 rolls, 6 to 10 calculations, no software.

## 3. Proposals, most important first (all approval pending; none implemented in this PR)

1. [approved 2026-12-09, implemented in this PR as RF-102] **Resolve the F20 deprivation contradiction** (blocking, PR #159). F20 line 40 and DESIGN-NOTES 7.3 give different Standard results. A GM following F20 gets a different stamina cost than one following the lookup. Smallest fix: conform F20 line 40 to the 7.3 Standard lookup.
2. [pending] **Give the GM one fast purchase check for Dead Zone and restricted Signal Lost markets.** Core has posted prices and Signal Lost has a state factor, but Dead Zone barter is a pure GM judgment. Call of Cthulhu's single Credit Rating roll is the model: propose a per-competency "can I get this?" check for categories already in the availability codes, with no new values. Needs approval because it adds a procedure.
3. [approved in principle 2026-12-09, implemented as an F17A rule; ration mass gap RF-103] **Decide Advanced encumbrance for rations and water.** Standard counts items only; Advanced has no mass for supplies, so a four-person expedition carrying 24 rations cannot be loaded by rule. Options: leave Standard-only, or approve one fixed mass per ration (a value, so it needs your decision).
4. [pending] **Make "days remaining" the only supply record.** The per-resource daily subtraction is the most repetitive step. Propose stating in F20 that one note per resource (days left) is sufficient; no rule change, only permission.
5. [pending] **State the failure consequence of staged construction and important repair in one place.** F21 requires a predeclared GM rework but does not give a default. A single default (the stage takes its time again, materials spent) would remove a GM decision without adding bookkeeping.
6. [pending] **Mark the Signal Lost restricted-market access step as an intended GM decision** (code R contact). It is the right amount of authority, but the text should say so to avoid reading it as a gap.
7. [pending] **Consolidate the equipment-tracking list into the character sheet fields.** F17 lists what stays tracked (ammunition, weapon and armor condition, specialized tools, medical supplies, fuel, power, valuable materials). Propose a note that the sheet needs only these fields, so the sheet design follows the rule rather than the reverse. No new statistic.
8. [human playtest, not a proposal] **Playtest the days-of-supply pace and the Standard thresholds** before publication; no rules are proposed here, because none of the comparisons can substitute for play.

## 3a. Proposal 1 verified against DESIGN-NOTES 7.3
- **Canonical text (DESIGN-NOTES 7.3, "Standard lookup, approved 2026-11-30"):** count whole days a category went unsupplied; half a ration or more counts as supplied; every 4 consecutive fully supplied days remove 1 counted day; thresholds water 2/3/5 days, food 4/7/21; flat 5 stamina per unmet category per day.
- **Conflicting text (F20-Survival-and-Resources.md line 40):** "Standard uses integer shortage ticks (two per shortage day): full demand adds zero; half to less than full adds one and costs 3 stamina; below half adds two and costs 5. Four consecutive full days remove two ticks. Water thresholds 4/6/10 and food 8/14/42." The thresholds are the same values doubled, but a half ration adds a tick and costs 3 stamina, where the approved lookup counts it as supplied with no loss. The 3-stamina half-ration cost belongs to the Advanced/Simulation fractional model (5 x missing fraction, rounded up), not to Standard.
- **Smallest correction (applied after approval, 2026-12-09):** replace the Standard sentences of line 40 with a pointer to the approved lookup in DESIGN-NOTES 7.3 (same thresholds, half ration counts as supplied, flat 5 stamina per unmet day) and keep Advanced/Simulation fractional accounting as stated. No deprivation value is introduced or changed.
- **Does PR #159 address it?** Yes, after approval: F20, GM-09 and F28 carried the same summary and all three now state the 7.3 lookup.

## 4. What not to change

- Do not add D&D-style encumbrance weights for every item, Cyberpunk RED lifestyle tiers or housing rent, or a Credit Rating style abstract wealth statistic: each would add bookkeeping or duplicate the existing lifestyle figure.
- Do not add a universal currency exchange across eras.

## 5. Approvals requested

Items 2 and 4 to 7 still need Jason's approval before any rule text changes. Item 8 is a human-playtest requirement, not a proposal.
