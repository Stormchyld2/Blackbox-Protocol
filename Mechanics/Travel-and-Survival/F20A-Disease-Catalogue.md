# F20A — Disease Catalogue

Fictional game mechanics, not clinical descriptions and not medical advice. Companion to F13 (poison, toxins and illness), F20 (survival and resources), F25 and `World/Setting/HAZARDS-AND-ANIMALS.md` (H-07, H-20, H-21, AN-11). **Status: retention of the twelve fictional disease profiles owner-approved (Block 4, decision 13); granular unreviewed parameters remain proposed, playtest required. Normal F14 stress recovery whenever rest qualifies is separately approved.** Hazard H-21 says disease exposure is a condition per scenario, not a die. This file supplies the scenarios: twelve generic fictional illnesses written as game classes with a route, a potency, an incubation, a length and a treatment. Names are generic descriptions, not real diseases, and no entry implies real-world prevalence, symptoms, treatment or prevention.

It uses only the F13 exposure and resistance procedure (one D100 CON check per interval, D20 environmental harm with no degree bonus), the F13 injury-penalty sizes and the F20 supply lots. It adds no die, track or pool.

**Marking.** *(P)* marks a new number or judgment call; section 7 lists them.

## 1. How an illness works

An illness entry gives these fields:

| Field | Meaning |
|---|---|
| **Potency** | The D20 harm profile: Low, Moderate, High or Extreme (F12, F13). Illness harm never has a degree bonus. |
| **Route** | How exposure happens (water, food, air, wound, bite, contact). The GM decides whether an exposure occurred; no per-day roll. |
| **Contagion** | The CON check difficulty to avoid infection after exposure (R03). Routine means no check. |
| **Incubation** | Time between infection and the first interval. |
| **Interval and count** | How often a resistance check is made and how many intervals the illness runs. |
| **Effect** | Harm, stamina loss or a functional penalty (see 2). |
| **Treatment** | A Medicine check with supplies that reduces or stops the illness. |
| **Prevention** | What avoids exposure or infection. |

**Procedure.**
1. **Exposure.** The scenario establishes that exposure happened. The GM tells the player there was a chance of exposure only when the character could perceive one.
2. **Infection check.** One D100 CON check at the contagion difficulty. Success avoids infection. Failure infects.
3. **Incubation.** The character is infected but unaffected. The GM may give hints during incubation.
4. **Intervals.** At each interval, one D100 **CON resistance check** (F13): strong or better, no harm and **1 recovery progress**; standard success, half the D20 harm rounded down and 1 recovery progress; failure, full harm; critical failure, full harm and a declared complication (never an extra interval). Recovery progress ends the illness early when it equals **half the interval count rounded up** *(P)*.
5. **End.** After the last interval the illness ends, unless the entry says otherwise.

**Interruptions and rest.** Rest, fluids and shelter matter: the character gets **+10** on resistance checks if they have eligible rest and adequate supplies (F13, F20), and **−10** if they are exerting themselves, exposed or without water *(P)*.

## 2. Effects *(P)*

| Effect type | What it does | Size |
|---|---|---|
| **Harm** | One D20 environmental harm roll per interval at the entry's profile, no degree bonus; armor only if it genuinely protects (it usually does not) | F13 |
| **Unwell** | −10 on physical and concentration tasks the illness plausibly affects | Moderate injury penalty size |
| **Ill** | −20 on those tasks; the character cannot do strenuous activity | Severe injury penalty size |
| **Weakened** | Stamina recovery per hour is reduced by 1 (minimum 1) | |
| **Sleepless** | Illness may prevent adequate rest; determine eligibility under the existing recovery rules. Eight-hour stamina recovery is halved when otherwise eligible (existing proposed physical effect). Whenever rest qualifies, stress recovery follows F14 normally: 20 for adequate eight-hour sleep, 5 per eligible quiet hour or 5 for qualifying support under existing limits. No illness-specific stress recovery rate. Psychological ruling approved by Jason. | F13/F14 |

An illness penalty counts as the character's **one** injury penalty for those tasks (F13: apply the highest once, no stacking with injuries).

## 3. The catalogue

| ID | Illness | Potency | Route | Contagion | Incubation | Interval × count | Effect | Treatment | Prevention |
|---|---|---|---|---|---|---|---|---|---|
| D-01 | **Gut illness** | Low | Contaminated food or water (H-07, H-20) | Challenging (−10) | 6 to 48 hours | 1 day × 3 | Harm; Unwell | Fluids (2 water rations a day) and rest; Medicine standard shortens by 1 interval | Treat and filter water, preserve food |
| D-02 | **Common respiratory infection** | Low | Air; close contact | Standard (0) | 1 to 3 days | 1 day × 4 | Unwell; Weakened | Rest and fluids; Medicine standard | Distance, ventilation, masks |
| D-03 | **Severe respiratory illness** | High | Air; close contact; crowded quarters | Challenging (−10) | 2 to 5 days | 1 day × 8 | Harm; Ill | Medicine difficult (−20) with supplies and rest; success halves harm for the remaining intervals | Isolation, ventilation, masks, hygiene |
| D-04 | **Wound infection** | Moderate | An untreated or dirty wound | Standard (0) if untreated for a day; routine if cleaned within hours | 1 to 3 days | 1 day until treated, then 2 more | Harm; Unwell | Medicine standard with supplies: stops further intervals | First aid within hours; clean dressings |
| D-05 | **Wound-borne spasm illness** | Extreme | A deep wound with soil or rust | Difficult (−20) if not vaccinated; routine if vaccinated | 3 days to 3 weeks | 1 day × 6 | Harm; Ill | Medicine difficult (−20) with specialist supplies; unstable at zero HP is possible | Vaccination (F18 prices), wound care |
| D-06 | **Vector-borne fever** | Moderate | Biting insects or ticks | Standard (0) in infested areas | 3 to 10 days | 2 days × 4 | Harm (half); Unwell; Weakened | Medicine standard with supplies | Repellent, covering, nets, avoiding standing water |
| D-07 | **Waterborne parasite** | Low | Untreated water | Challenging (−10) | 3 to 14 days | 3 days × 5 | Weakened; Unwell | Medicine standard with supplies | Filter and treat water (H-07) |
| D-08 | **Skin infestation** | none | Shared bedding or close contact | Routine in crowded quarters | 2 to 7 days | 1 day × 7 | Sleepless; −5 to PRE tasks where appearance matters | Medicine routine with hygiene supplies; or clean bedding and a wash | Hygiene, clean bedding |
| D-09 | **Bite-borne neural illness** | Extreme | A bite or scratch from an infected animal | Difficult (−20) if untreated | 1 to 8 weeks | 1 day × 5 | Harm; Ill | Medicine standard with specialist supplies **within 3 days of exposure**; after onset, Medicine difficult | Vaccination, avoiding wild animals, care for bites; use sparingly and by table agreement |
| D-10 | **Foodborne toxin illness** | Moderate | Spoiled or mishandled food (H-20) | Challenging (−10) | 1 to 6 hours | 6 hours × 3 | Harm; Ill briefly | Fluids and rest; Medicine standard shortens by 1 interval | Preserve and inspect food |
| D-11 | **Pest-borne illness** | Moderate | Pest-contaminated food, water or surfaces (AN-11) | Standard (0) | 2 to 6 days | 1 day × 4 | Harm; Unwell | Medicine standard with supplies | Pest control, clean storage |
| D-12 | **Epidemic illness** (settlement scale) | Moderate to High | Any community route; spreads person to person | See 4 | per case | per case | Per case (any of the above) | See 4 | See 4 |

## 4. Epidemic clock (settlement scale) *(P)*

For Signal Lost and Dead Zone (and Core in a local emergency), an outbreak in a community is tracked with F23 clocks, not case by case:

- **Outbreak clock** (6 segments): advances by 1 for each **week** the outbreak runs unchecked. At 6 the settlement has a crisis: a large share of members are sick and services fail (F22, F24).
- **Containment clock** (6 segments): advances by 1 for each week of meaningful effort: **isolation**, **sanitation** (F22), **supplies** (F20) and **care** (Medicine checks by providers). When it fills first, the outbreak ends.
- **Cases.** Characters directly exposed use the case procedure in section 1 with the entry that matches the outbreak.
- **Standing.** How the community treats the characters during the outbreak is F16 and F23 standing; leaders who isolate the sick may be resented or thanked.

## 5. Treatment details

- **Medicine check.** One check per interval of care (F13), standard difficulty unless the entry says otherwise. A critical failure is a declared setback, not a new illness.
- **Supplies.** Treatment needs the supplies the setting provides (F17, F20). Without supplies, the difficulty rises by one step (R03) and rest is the only help.
- **Prevention.** Vaccination, repellents, filters and hygiene are equipment and routine tasks (F17, F20, F22). The GM treats them as reductions of contagion difficulty by one or two steps, or as making exposure not happen.
- **Recovery after.** Once an illness ends the character recovers per F13 (rest and care) and F14 (stress). A severe illness can leave a lingering effect (F13A) if the table uses that file.

## 6. Table safety

Illness, contagion and death are sensitive subjects. Session Zero (CANON-AND-SESSION-ZERO) sets the table's boundaries. Any entry can be omitted or abstracted. D-05 and D-09 are the most serious and are included only for tables that want them. No scene needs to describe suffering, and no illness is imposed on a player character without a warning that exposure could occur.

## 7. Judgment-call register

1. All twelve entries: potency, route, contagion, incubation, intervals and counts.
2. Recovery progress ends an illness early at half the interval count rounded up.
3. +10 to resistance with eligible rest and supplies; −10 when exerting or without water.
4. The five effect types and their sizes, reusing F13 injury penalties.
5. Epidemic clocks: 6 segments each, one per week.
6. D-05 and D-09 are optional by table agreement.

## 8. Acceptance

`tests/block1-nice-reference.test.mjs` checks that D-01 to D-12 are all present with unique IDs, that every catalogue entry names a potency, and the resistance outcome enumeration at target 50. Not playtested; F36 must test whether illness adds decisions about care and supplies or only attrition.
