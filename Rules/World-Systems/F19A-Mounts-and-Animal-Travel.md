# F19A — Mounts and Animal Travel

Fictional tabletop reference. Companion to F19 (travel and environment), F20 (supplies), F17 (load) and the animal records (`World/Setting/HAZARDS-AND-ANIMALS.md`, AN-01 to AN-12). **Status: horses-only riding-animal restriction owner-approved; detailed mounted and animal travel mechanics remain proposed, playtest required.** F19B now supplies approved fictional foot-speed calibration. The proposed mounted and animal travel rules express speeds as **ratios to the foot speed for the segment**; they do not replace the F19B baseline. Animal numbers are fictional gameplay statistics, not zoological data.

It adds no die and no new pool except the animal's own **stamina**, which reuses the F13 stamina arithmetic. **Marking.** *(P)* marks a new number or judgment call; section 7 lists them.

## Owner ruling — horses only

**Approved by Jason:** horses (AN-02) are the only supported riding animals. Cattle remain draft animals; dogs and goats/sheep retain their existing non-mounted pack or herd roles. The mounted gait and mounted combat procedures apply only to horses. No wild or other domestic animal is a supported mount; do not create new mount profiles. All existing numerical proposals remain unchanged.

## 1. How speed works

Let **v** be the foot-walking speed the GM declares for the segment (F19: terrain, weather, route). Duration still equals distance divided by speed, rounded up, plus stops (F19). Mounted speed is a multiple of v:

| Gait | Speed | Stamina cost to the animal *(P)* | Notes |
|---|---:|---|---|
| **Walk** | **1.25 × v** | 2 per hour | Sustainable all day on good footing |
| **Trot** | **2 × v** | 5 per hour | The usual hard-travel gait; fatigues the rider too (F19 exertion) |
| **Gallop** | **4 × v** | 4 per 10 minutes | Only on open, firm ground; a short burst, not a travel gait |

**Broken terrain** (steep, rubble, dense woods, deep mud): mounted speed is capped at **1 × v** and gallop is infeasible. **Dead or collapsed roads** use the GM's declared terrain; a mount is never faster than the ground allows.

## 2. Animal stamina and rest *(P)*

An animal has **stamina = floor(CON / 2)**. A horse (CON 60) has 30; cattle (CON 65) 32; a working dog (CON 40) 20. Stamina falls by the gait cost each hour. Rest restores **max(1, floor(Smax / 4))** per quiet hour, as F13 gives for characters, and a night of rest restores the rest if feed and water are adequate. At **0 stamina** the animal stops: it will not carry a rider or pull a load until it has rested at least one hour (and recovered at least one quarter of its maximum). It is never harmed by this; pushing an exhausted animal on is not a rule, it is a decision with consequences from the GM (a lame animal, a lost mount). No automatic HP loss.

**Example.** A fresh horse starts at 30. Eight hours at a walk costs 16, leaving 14. On another day, four hours of trot costs 20 and leaves 10; an hour's quiet rest restores 7, to 17.

## 3. Load

An animal's **carrying reference** is the same STR formula as characters (about STR × 1.1 lb, F17), multiplied by a **quadruped load factor of 3** *(P)* for pack and riding animals: a horse (STR 70) carries about 231 lb of rider and gear in the normal band. Bands follow F17 and F19: normal ×1, burdened speed ×0.75 and double stamina cost, heavily burdened speed ×0.5 and triple stamina cost. Cattle drawing a cart or sledge use the same figures for the load pulled on a smooth surface, **doubled** *(P)*. A rider counts toward the load: a 180 lb rider and 40 lb of kit use 220 of a horse's 231.

## 4. Riding and handling

- **Skill.** Riding and driving use **Animal Husbandry** (INT) unless the competency catalogue adds a riding specialization; a tagged specialization counts as a distinct R03 modifier. Vehicle Operation covers wheeled carts (F12 chase rules name "the appropriate riding skill for mounts").
- **Routine.** Walking an animal you know, on good ground, is routine.
- **Trot** is standard when the footing is good and the rider is comfortable; challenging (−10) on rough ground or at night.
- **Gallop** is challenging (−10) on firm ground, difficult (−20) on rough ground or in a crowd. A failure slows the animal to a walk and ends the burst; a critical failure throws the rider: environmental harm at the **Low** profile (F13), and the mount runs off unless it is bonded or tied.
- **Spooking.** A flighty animal (the horse's "flees from danger") may bolt at gunfire, fire or a threat. The GM calls for an Animal Husbandry check when it matters, challenging for an untrained animal, standard for a trained one. A bolt ends a chase turn like a failed move (F12).
- **Mounted combat.** The rider attacks at the usual F12A modifiers with **−10** at a gallop and no extra penalty at a walk or trot, as for shooting from a moving vehicle (F12B uses −20 for a car; a horse is easier to control). The mount is a large target: attacks against it are favorable (+10).
- **Dismounting and mounting** costs the movement allowance.

## 5. The animal table

| ID | Animal | Walk | Trot | Gallop | Stamina | Pack and draft notes |
|---|---|---:|---:|---:|---:|---|
| AN-01 | Dog (working) | 1 × v | 1.5 × v | 3 × v | 20 | Carries a light pack up to STR × 1.1 lb ×1 (about 38 lb); no rider |
| AN-02 | Horse | 1.25 × v | 2 × v | 4 × v | 30 | Rider or pack; the mount of this file |
| AN-03 | Cattle | 0.75 × v | none | none | 32 | Draft only: pulls load doubled; does not carry riders |
| AN-05 | Goat or sheep | 1 × v | 1.5 × v | none | 22 | A very light pack up to STR × 1.1 lb ×1; herd travel at their pace |
| Wagon with a team | 0.75 × v | 1.25 × v | none | the team's | Needs a road or firm ground; Vehicle Operation for the rig |

Other animals (AN-04, AN-06 to AN-12) are not travel animals. Taming a wild animal does not make it a supported mount.

## 6. Feed, water and care *(P)*

A mount or draft animal needs **4 food ration units per day** (a person needs 1, F20); a dog needs 1 food; a goat or sheep 1. Water follows the shared reference table in section 6a. Where forage is available along the route, the GM may waive the food cost for a day. Heat, cold and heavy work double the day's water and food need, as F20 does for characters; the doubling applies once to a day however many of those conditions apply, and no other modifier is added. An animal without feed loses its stamina recovery for that day; one without water at the end of a day will not travel the next until watered. **Care** (grooming, hoof and tack checks) is a daily Animal Husbandry maintenance task, routine if the character has the time; skipping it for several days is a story complication, not an automatic penalty. **Connection to F20 and F17 (no new tracking):** these are F20's abstract ration units (a water unit is the F20 planning quart; animal consumption is a supply cost, not load; carried water counts under the carry-capacity document section 7 item 3). An animal's units are a declared supply cost subtracted from the same inventory stock and days-of-supply number as the party's (F20 Block 5 items 6 and 7; the carry-capacity document section 7 item 3), never a separate animal ledger. The water values are the author-approved species table in section 6a (RF-104); food values are unchanged.

## 6a. Animal water reference table (author-approved 2026-12-10, RF-104)

This is the one authoritative daily water table for animals. F20A reads the same values for livestock and derives annual need from them; no other table or number may be used. The data is `World/Equipment-and-Commerce/ANIMAL-WATER-REFERENCE.json` and the tool is `tools/integrity/animal_water.py`. The values are **standardized gameplay references, not universal physiological requirements**; they come from extension and veterinary sources (NDSU AS1763, OMAFRA, USDA NRCS, eXtension, PetMD) and sit inside the sourced range of each species.

| Animal | US quarts per day |
|---|---|
| Horse | 36 |
| Draft cattle | 44 |
| Milking cow | 100 |
| Dog | 1.5 |
| Goat | 8 |
| Sheep | 6 |
| Laying hen | 0.3 |

- **Unit.** One US quart is one F20 water ration unit and counts 2.1 lb when carried (C3). Fractions are kept: a hen is 0.3 a day, ten hens 3.
- **Consumption is not transport.** The table is what an animal drinks in a day. Only water actually loaded counts for carried load (Advanced and Simulation) and only once, at 2.1 lb a quart plus the container's empty mass. Drinking has no mass.
- **Local water.** An animal that drinks at suitable water found or reached through the existing F20 and F19 resource-access procedures (a source on the route, a settlement or farm supply) takes nothing from carried stock that day. Carried water is drawn only for the part the animal cannot drink at a source.
- **No double counting.** One animal-day is charged once, to the procedure that supplies it: the party's F17 stock while travelling, or the farm or settlement (F20A) while the animal is housed there. A day charged to one is not charged to the other. This uses the shared F17 stock and the party's days-of-supply number; there is no animal ledger.
- **Conditions.** The reference is for normal temperature and moderate activity (a milking cow at about 50 lb of milk). Heat, cold and heavy work double the day once, as section 6 says. Production, lactation and workload are already inside the reference value and are not added again; the GM does not stack a second multiplier. (Status note, author decision 2026-12-10: the data support doubling for heat and heavy work on horses and cattle, while the cold doubling and the poultry doubling exceed the sourced physiological factors; they are retained as **intentional gameplay abstractions**, not physiological claims, and need no further adjustment unless a mechanical contradiction is shown.)
- **Annual need** for livestock is the daily value times 365 at reference conditions (F20A).
- **Not an expansion.** The table covers exactly the animals above; other animals have no approved value.

## 7. Judgment-call register

1. Gait multiples (1.25, 2, 4 times declared foot speed) and the terrain cap.
2. Animal stamina = floor(CON / 2); gait costs 2, 5 and 4 per 10 minutes; rest as F13.
3. Load factor 3 for riding and pack animals; draft doubled.
4. Riding uses Animal Husbandry (no new skill).
5. Mounted combat −10 at a gallop; mount attacked at +10.
6. Animal feed: 4 food ration units per day for large animals and the section 6a water table (F20 ration units drawn from the same stock; see section 6).

## 8. Acceptance

`tests/block1-nice-reference.test.mjs` checks the stamina examples, the load figures and the animal table's arithmetic. Not playtested; F36 must test whether mounted travel makes long journeys trivial, and whether feed costs are a meaningful decision.
