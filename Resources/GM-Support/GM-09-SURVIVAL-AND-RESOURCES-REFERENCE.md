# GM-09 — Survival and Resource Reference
**Sources:** `Development/DESIGN-NOTES.md` F17, F19–F20, §7.3; §§4.3–4.4. **Status:** Deprivation correction and Standard lookup approved 2026-11-30 (Block 2 decision sheet); human playtest required.

## Daily baseline (approved)
| Resource | Default demand |
|---|---|
| Food | **1 ration unit per character per day** |
| Water | **1 ration unit per character per day** |

GM declares altered demand before the interval when fictional conditions justify it (e.g. heat/exertion or cold/inadequate shelter). A unit is an **abstract game ration**, not a physical medical standard. Do not infer that a retail package equals one ration unit. **Water unit:** one US quart is one water ration unit (planning convention; F20 Block 5 item 7); in Advanced and Simulation load carried water counts 2.1 lb per quart plus the container's empty mass, once (the carry-capacity document section 7 item 3). **Animals:** the F19A section 6 units are subtracted from the same stock, never a second ledger. **Load (Advanced/Simulation):** a package counts once at its catalogue mass; no mass is derived from rations or days of supply (the carry-capacity document section 7 item 3).

## Daily GM resource ledger
| Day | People | Food demand / supplied | Water demand / supplied | Shelter/exposure | Resource change / note |
|---|---:|---|---|---|---|
| ____ | ____ | ____ / ____ | ____ / ____ | ____ | ____ |
| ____ | ____ | ____ / ____ | ____ / ____ | ____ | ____ |
| ____ | ____ | ____ / ____ | ____ / ____ | ____ | ____ |

Count inventory **once**: ownership in F17, consumption in F20, production/repair in F21–F22. Identify finite, renewable, recoverable, manufacturable and environmental sources. No automatic replenishment.

## Deprivation quick reference — approved, playtest required
Use the following thresholds in all modes; Standard uses the whole-day lookup (a category's counted days; half a ration or more counts as supplied; DESIGN-NOTES 7.3); Advanced/Simulation use fractional counters.

| Condition | Water shortage counter | Food shortage counter | Effect |
|---|---:|---:|---|
| Deprived | 2+ | 4+ | −10 to physical tasks; no HP recovery |
| Severely deprived | 3+ | 7+ | −20 physical/sustained concentration; no HP recovery or sleep-based stamina recovery; sleep does not qualify for stress recovery |
| Critical deprivation | 5+ | 21+ | −30 or infeasible; life-threatening condition only when GM establishes and records reason |

**Advanced/Simulation counter method:** Daily add missing fraction of declared demand; fully met day subtracts 0.25 from that category, minimum zero. A fully unmet category costs 5 stamina; partial shortage costs ceil(5 × missing fraction). Shortage stamina remains unrecovered until both counters clear; no double charge for the same day. This is an approved fictional mechanic, not a physiology model. Deprivation penalties use the highest applicable injury-type penalty once; stress remains separate. The first severe deprivation event in an episode is a moderate pressure event under §4.4 (10 stress).

**Other supply use (approved §7.3):** Standard ammunition uses per encounter when fired; medical use per stabilization/daily care; repair use per project.

**Standard shortage lookup:** Standard uses the approved whole-day lookup in DESIGN-NOTES 7.3 (and 4.2C): count whole days a category went unsupplied (half a ration or more counts as supplied); every four consecutive fully supplied days remove one counted day; thresholds water 2/3/5 days and food 4/7/21 days; flat 5 stamina per unmet category per day. Keep food and water separate; apply the table above and existing shortage recovery limits. Once both counters clear, ordinary recovery can restore protected shortage stamina loss; it is not automatically refunded. Record each review once.

Character ____ | Date ____ | Food shortage ____ | Water shortage ____ | Fully supplied streaks ____ | Unrecovered shortage stamina ____ | Condition ____ | Next review ____.

**GM boundary:** Use existing injury, stress and environmental harm rules where applicable. No independent dehydration death clock or real-world treatment claims.

## Environmental hazard quick reference (F19C — source status: proposed, playtest required)
Declare the warning, threatened character, feasible avoidance, applicable harm profile and next consequential exposure interval. Routine avoidance needs no roll. Use a relevant D100 check for uncertain avoidance, or F13 resistance for ongoing internal exposure rather than both for the same event. F12B governs area effects and ongoing Burning. Apply D20 environmental harm without degree bonuses, subtract genuinely applicable protection once, then apply F13 injury severity. Stop the exposure when clear and record the next review on the campaign clock. Weather alone does not cause HP loss; F19B owns exertion and F20 owns ration demand. Use F14 only for a distinct pressure event.

Hazard ID/profile ____ | Warning/avoidance ____ | Exposure interval ____ | Protection ____ | Harm/condition ____ | Next review ____.

## Equipment and load desk reference (F17)
Use the existing character inventory or shared stores record; track one authoritative item or lot, owner/custodian, location, access, quantity, condition and relevant mass. Reserved stock reduces availability, not physical quantity; consumption or transfer changes stock once. Condition is usable, degraded or unusable; wear is recorded when established, not automatically each day. Use F21 for repair, GM-02/F12A for combat statistics and GM-08/F19B for travel effects.

| Travel load class (F17/F17A approved, playtest required) | Carried mass / carrying reference |
|---|---|
| Normal | Up to 1 |
| Burdened | Above 1 through 1.5 |
| Heavily burdened | Above 1.5 |

Carrying reference uses F17A effective capacity C′, including its Athletics adjustment and ounce rounding. Base capacity is effective STR × 1.10231 lb. Example STR 50 without Athletics adjustment gives 55 lb 1 oz; 60 lb carried is burdened. F17A also owns the four sheet encumbrance bands and movement restrictions. Include carried containers and contents once; exclude remote stock. Reference is not a hard maximum; adjudicate feasibility and zero reference separately. Apply load consequences once, not as a second travel modifier.
