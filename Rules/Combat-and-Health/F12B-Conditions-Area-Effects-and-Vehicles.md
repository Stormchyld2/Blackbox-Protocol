# F12B — Conditions, Area Effects and Vehicle Combat

Fictional tabletop reference. Companion to F12, F12A, F13 and F14. **Status: Approved by Jason 2026-11-30 (all judgment calls, as drafted); numbers still need playtesting.** Uses only D100 checks, the R03 ladder, the single D20 harm roll and the existing F12/F13 outcome ladders. No new dice, pools or tracks except the vehicle **Hull** pool in Section 4. Explosive and incendiary entries are abstract game classes: they carry no composition, construction or deployment detail and imply no real-world performance.

**Marking.** *(P)* marks a judgment call; Jason approved every (P) as drafted on 2026-11-30 (Section 5). The marker stays so playtests know which values were design choices.

## 1. Conditions

A condition is a short-lived state with a fixed effect, a cause and an end. Conditions apply as ordinary situational modifiers: distinct conditions stack on the D100 target as R03 modifiers, the same condition never stacks with itself, and a target already below 1 is clamped to 1 only after all modifiers are summed. Injury penalties (F13) and stress bands (F14) remain separate and are not duplicated here. If summed penalties exceed −40 the GM should rule the task infeasible.

**Penalty cap and evaluation order (author decision 2026-12-10; Quick Start, Casual and Standard presets).** Advanced and Simulation keep the existing cumulative penalties with no −30 cap (the −40 infeasibility rule above still applies); Custom follows its selected modules. In Quick Start, Casual and Standard, resolve in this order: (1) **Feasibility first.** Judge the situation on the *raw, uncapped* penalties; if the raw sum exceeds −40 (or the fiction makes the task impossible) the task is infeasible and no roll is made. The cap below never converts an infeasible situation into a roll. (2) **Cap.** Add the injury penalty (highest once), stress band penalty (highest once) and condition penalties; their combined modifier cannot be worse than **−30**. (3) **Difficulty.** Apply the R03 task difficulty separately, not counted toward the −30. (4) Add bonuses, clamp the target to 1–99 and roll. Worked case: raw injury −30, stress −20, condition −10 is −60, so the task is infeasible; raw injury −20, stress −10, condition −10 is −40 (not over −40), capped to −30, then difficulty applies.

| Condition | Effect | Ends |
|---|---|---|
| **Prone** | The prone character takes −10 on Close Combat attacks and DEX evasion. Attackers at engaged get +10 against them. Ranged attacks from far or beyond take −10 against a prone target (low profile). Cover rules apply normally. | Standing costs the movement allowance. Dropping prone is incidental and free. |
| **Dim light** | −10 on tasks that rely on sight. | When lighting improves. |
| **Dark** | −20 on tasks that rely on sight. | Light source, dawn, power restored. Matches hazard H-22. |
| **Blinded** | Sight-based tasks infeasible. Attacks need a known position by sound or contact and take −30; ranged attacks beyond near are infeasible. | Source sets duration; flash effects last until the end of the character's second turn after exposure. |
| **Deafened** | Hearing-dependent tasks infeasible; −10 to PER checks that rely on sound; cannot receive spoken orders unless seen. | Source sets duration. |
| **Dazed** | −10 to all checks and no reaction until the end of the character's next turn. | End of next turn. |
| **Burning** | At the start of each of the burning character's turns: one D20 environmental harm roll, Moderate profile, no degree bonus; armor counts only if it protects against fire and heat. | A main action to put it out: routine with water, sand or a smothering cloth in reach; otherwise one standard D100 Athletics check. Leaving the fire source alone does not end it. |
| **Held and Restrained** | As F12 grappling. | As F12. |
| **Suppressed** | −10 to attacks while pressure lasts. | As F12 (shooter's next turn). |
| **Exhausted** | Zero stamina blocks strenuous activity. | As F13. |
| **Helpless** | Cannot act or react; attacks against a helpless character at engaged range are **routine** (no attack roll), resolve as a standard success (degree bonus +0) and then roll harm normally. | Condition that caused helplessness ends. |
| **Unconscious** | Helpless, unaware, cannot perceive events. See below. | See below. |

**Unconscious and incapacitated.** F13 says to record consciousness separately; this is how:

- A character reduced to zero HP is **unconscious if unstable** (severe or critical injury, or an established life-threatening condition) and **conscious but incapacitated if stable**. Incapacitated characters cannot take ordinary actions but can speak a few words and perceive their surroundings. (P)
- A character knocked out by a non-injury cause (gas, sedative, strangulation, a concussive effect the source declares) is unconscious for the duration the source sets. (P)
- An unconscious character regains consciousness when stabilized and at least one hour has passed, or when HP is restored above zero, whichever comes first, and remains incapacitated at zero HP until recovery restores HP. (P)
- An adjacent character can use a main action to wake a character put to sleep or stunned by a non-injury cause; this is routine unless a drug or poison is involved, in which case the exposure rules (F13) apply. Waking an unstable unconscious character needs stabilization first.
- Nonlethal intent still follows F12: noninjurious effects spend stamina, not HP, and "knocked out" by declaration alone is not a harm substitute.

## 2. Area effects (one rule)

An area effect is any source that harms or affects everyone in a region: an explosive, a fire burst, a flare, a gas release, a collapsing structure. Use this one procedure.

**Record.** Each effect has a *Profile* (Low to Extreme, or none for non-harm effects), a *Reach* (**Contained** = the origin's engaged band; **Wide** = engaged and near; **Massive** = engaged, near and far) and any *Rider* (a condition or fire).

**Procedure.**
1. Place the origin in a band. For a thrown or launched device, the placer makes one Athletics or Firearms check at the ordinary difficulty: on success it lands where intended; on failure the GM shifts the origin one band; on critical failure the GM chooses a worse spot, possibly the placer's own band. Timed effects trigger at the start of the placer's next turn; instant effects trigger when placed. Anyone may spend movement before a timed trigger.
2. Roll **one D20 once** for the whole effect: base harm 1–4, plus the Profile adjustment. This is the **effect total**.
3. Every character, NPC or object in Reach checks **one D100 evasion** (DEX, as a reaction; the usual one reaction per round). The difficulty is the GM's R03 choice, standard by default. Partial cover is +10 and substantial cover is +20 on this check (cover helps here instead of penalizing an attacker). Complete obstruction means the target is unaffected by the direct effect.
4. Outcome (the same ladder as F13 exposure): **strong or better**, no harm; **standard success**, half the effect total, rounded down; **failure**, the full effect total; **critical failure**, the full effect total and the GM may add a condition from Section 1 (no extra harm).
5. Distance: targets in the origin's band take the Profile as given. Each band farther lowers the Profile one step (Low steps to none). Apply this before halving.
6. Subtract armor once, only if it protects against the harm type (explosive and fire effects: Impact or Fire and heat as the entry says). No degree bonus on area effects.
7. Riders: a fire rider sets failing targets **Burning**; a flash rider and smoke rider resolve as in the table.

| Effect class | Profile | Reach | Rider |
|---|---|---|---|
| Flash and noise device | none | Wide | Strong+: unaffected. Standard: Dazed. Failure: Dazed, Blinded and Deafened. |
| Smoke or obscurant | none | Wide | Area becomes Dark for ten rounds; ordinary sight rules apply. |
| Fragmentation device | High | Wide | None. |
| Incendiary or fuel burst | High | Contained | Failure: Burning; the area becomes a fire hazard until it burns out. |
| Demolition charge | Extreme | Wide | Against vehicles and structures the effect total is doubled before armor. (P) |
| Hazard explosion (fuel fire, H-11) | High to Extreme by scale | GM sets | As the hazard entry. |
| Gas or toxin release | Per exposure | GM sets | Use the F13 exposure rule instead for intervals. |

Witnessing a large effect is a distinct pressure event for F14; the GM declares moderate (10) or high (20) intensity. This pack adds no stress rule of its own.

**Balance (exact enumeration, evasion target 50, unarmored):** expected HP loss at the origin is 1.90/2.67/3.45/4.22 at targets 30, for Low/Moderate/High/Extreme respectively; at target 50 it is 1.50/2.12/2.75/3.37; at target 70 it is 1.10/1.57/2.05/2.52. Armor 2 at target 50 cuts these to 0.38/0.75/1.31/1.87. An area effect is intentionally stronger than one attack against one defender (about 1.4 times a same-profile single attack at target 50) because everyone in Reach is exposed and it is rarely repeated. Not playtested.

## 3. Weapon-linked conditions

Called shots do not exist. The Advanced functional objective option (F12, −20) remains: shooting out a tire or an engine, binding hands, or blinding a lamp gives a temporary functional condition instead of extra harm. Vehicle-specific objectives are in Section 4.

## 4. Vehicle combat

Vehicles reuse the chase subsystem (F12), the collision hazard H-12 and the ordinary action economy. Vehicle Operation is the skill for driving; passengers use their own skills. Animals and riders use the animal's Health (World/Setting/HAZARDS-AND-ANIMALS.md) and the same rules where applicable.

**Vehicle record.** A vehicle has a **Hull** pool (integer, like HP), a **Hull armor** 0–3 (against Projectile and Impact only), a **speed class** (Slow = Low, Urban = Moderate, Road = High, Highway = Extreme, used for collision harm), and whether it is **enclosed** or **open**.

| Vehicle | Catalogue | Hull | Hull armor | Top speed class | Cover |
|---|---|---:|---:|---|---|
| Bicycle | EQ-108 | 2 | 0 | Slow | Open |
| Electric bicycle | EQ-109 | 3 | 0 | Slow | Open |
| Motorcycle | EQ-110 | 6 | 0 | Road | Open |
| All-terrain vehicle | EQ-115 | 8 | 0 | Urban | Open |
| Passenger car | EQ-111 | 12 | 1 | Highway | Enclosed |
| Pickup truck | EQ-112 | 14 | 2 | Highway | Enclosed |
| Cargo van | EQ-113 | 14 | 2 | Road | Enclosed |
| Farm tractor | EQ-114 | 16 | 2 | Slow | Open |
| Rowboat or canoe | EQ-116 | 4 | 0 | Slow | Open |

All values are approved judgment calls (P), on the same 2–20 range as character HP.

**Driving.** Holding a course on a clear road is routine and uses the movement allowance. Maneuvering in a consequential situation (pursuit, evasion, ramming) uses the driver's main action. In a chase, the opposed check is the one F12 already defines. A vehicle two or more speed classes faster than the other keeps or breaks contact without rolling (routine); the slower vehicle cannot close at all.

**Shooting from a vehicle.** A passenger attacks with their weapon at −20 from a moving vehicle (−10 if the vehicle is Slow, no penalty if stationary). The driver cannot make a ranged attack from a moving vehicle with a two-handed weapon; a one-handed weapon takes the same penalty and costs the driver's main action. (P)

**Attacking a vehicle.** The vehicle is a large object: attack difficulty is favorable (+10) at near and standard at far. A moving vehicle's driver may use the reaction on Vehicle Operation as the defense check. On a hit, roll harm normally; subtract Hull armor if the damage is Projectile or Impact; the result reduces Hull. Occupants are *not* harmed by an attack on the vehicle itself; an attack aimed at occupants takes the cover rule: partial cover (−10) for enclosed vehicles, none for open. A functional-objective attack (−20) can disable wheels, an engine or steering instead of dealing Hull harm. (P)

**Hull states.** At half Hull or less the vehicle is **damaged**: −10 to Vehicle Operation. At zero Hull it is **disabled**: it coasts to a stop within the round and the chase ends; repair uses F21 and Mechanics. Wrecked (not repairable by ordinary means) is a GM judgment for demolition and fire. Hull recovers only through repair.

**Ramming and collisions.** At engaged range a driver may use a main action to ram or sideswipe: opposed Vehicle Operation against the defender's reaction. The attacker wins on the ordinary rule. Collisions and crashes (losing control after a critical failure, a ram, hitting an obstacle) resolve with the F12 environmental harm procedure:

1. **Profile by speed class:** Slow Low, Urban Moderate, Road High, Highway Extreme (H-12). A sideswipe or same-direction ram uses one class lower (minimum Low); a head-on or fixed-obstacle collision uses the current class.
2. Roll **one D20** for the whole collision. Each vehicle takes the profile result against its Hull, minus Hull armor. If one vehicle's Hull exceeds the other's by 6 or more, the smaller vehicle takes +1 profile step (maximum Extreme) and the larger takes −1 (minimum Low). (P)
3. **Occupants** take the same result: enclosed vehicle, one profile step lower (minimum Low); open vehicle, the full result. Worn armor does not mitigate a collision (F13 falls rule). No evasion check, no degree bonus.
4. Fuel fire after a severe collision is the GM's call under hazard H-11 and then uses Section 2.

Vehicle damage never double-counts: harm to Hull and harm to occupants are separate events from one roll.

## 5. Judgment-call register (all approved 2026-11-30, playtest required)

1. Prone, Dazed and light/dark penalties and the −40 infeasible guideline.
2. Unconscious is tied to the unstable/stable split at zero HP, and the wake rule.
3. Helpless attacks are routine standard successes.
4. Burning is a Moderate D20 per turn; the put-out rule.
5. Area effect procedure: shared D20, evasion ladder mirroring F13 exposure, one-step falloff per band, cover as a bonus on evasion, no degree bonus, demolition doubled against vehicles and structures.
6. Effect classes and their profiles and reach.
7. Vehicle Hull values, Hull armor, speed classes and enclosed/open assignments.
8. Vehicle combat: −20 from a moving vehicle, large-object attack difficulty, collision profile table and the Hull-difference step, occupant step-down.

## 6. Dependencies and tests

F12 owns the chase subsystem and the harm formula. F13 owns injury, stability and exposure. F14 owns pressure. H-11, H-12 and H-22 in `World/Setting/HAZARDS-AND-ANIMALS.md` are consistent with this file. `tests/f12a-weapons-reference.test.mjs` also checks the area-effect balance figures and the collision profile ladder by enumeration.
