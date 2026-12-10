# GM-02 — Combat and Encounter Quick Reference
**Status:** Canonical-source-derived printable GM aid; no new mechanics. **Sources:** `Rules/Combat-and-Health/F12-Combat.md`; `Development/DESIGN-NOTES.md` R01–R06; F11, F13, F14, F17. Fictional tabletop abstraction only.

## Encounter flow
| Step | GM reference |
|---|---|
| Establish stakes | Participants, awareness, intent, position, feasible actions, consequences |
| Round | **6 seconds** (F11/F12) |
| Turn resources | **One main action, movement and reaction**; main may convert to movement |
| Initiative | Each participant rolls **D20 + IM** once at the start (IM = floor((Initiative − 50)/10)); highest first. Ties: higher Initiative stat, then PER, then simultaneous |
| Surprise | Surprised participants lose **main, move and reaction in round 1 only**; no extra round, no automatic hit (F11 4.2) |
| Delay / Ready (Advanced-optional) | Delay: act after any later turn, score drops to that slot. Ready: spend main action; response uses reaction (F11 4.3) |
| Joining | Roll D20 + IM on joining; act in that slot this round if later than the current turn, else next round (F11 4.4) |
| Position | Engaged / near / far / out of reach (abstract bands) |
| Reaction defense | Aware, eligible defender declares **before dice**; DEX evasion or applicable Close Combat defense |
| Attack vs defense | D100 category then signed margin; attacker must **succeed and strictly win**; ties and both-fail cause no hit |
| No reaction available | Resolve ordinary attack check |
| End | Stakes resolved, withdrawal/disengagement, or meaningful opposition ends |

**Standard actions (proposed):** aim, help, hide, take cover, use item and the rest are listed in F11A. Minor NPCs, NPC Groups and force clashes (optional) are in F12C.

## Cover and attack modifiers
| Situation | Modifier / outcome |
|---|---|
| Partial cover | −10 to attack **if not already in difficulty** |
| Substantial cover | −20 to attack **if not already in difficulty** |
| Complete obstruction | Direct attack infeasible |
| Equipment out of reach | Attack infeasible |
| Retreat | No automatic extra attacks |
| Multiple opponents | No universal numerical bonus |
| Advanced fictional functional objective | Existing −20 option and temporary condition **instead of additional harm**, where feasible |

## Damage: D20 only
**Roll one D20** after a successful harmful action. Read the base harm, then add profile and success-degree bonuses; subtract armor once.

| D20 | Base harm |
|---|---:|
| 1–5 | 1 |
| 6–10 | 2 |
| 11–15 | 3 |
| 16–20 | 4 |

| Harm profile | Add | Success degree | Add |
|---|---:|---|---:|
| Low | +0 | Standard | +0 |
| Moderate | +1 | Strong | +1 |
| High | +2 | Exceptional | +2 |
| Extreme | +3 | Critical | +3 |

**Penetrating harm before the current-HP clamp = max(0, D20 base + profile + degree − armor).** Armor **0–3** applies once. **Stacked armor (approved 2026-11-30; playtest required):** several worn armor pieces add together, capped at **3**; subtract the total once per hit. Environmental harm normally has no success-degree bonus. No additional dice, no armor roll and no minimum penetrating harm. F13 determines injury from penetrating harm before the current-HP clamp, not merely the actual HP decrement.

**Example:** D20 **12** gives base harm **3**; Moderate +1, Strong +1, armor 2 ⇒ **3 HP lost**. The previous D6 example is superseded. Profiles are abstract, not real-world weapon specifications.


## Weapon, range and condition quick reference (approved 2026-11-30)
Full text in F12A and F12B. Class harm: unarmed and improvised Low; knives, hatchets, clubs Moderate; axes, machetes, bows, handguns, SMGs High; rifles, shotguns, support weapons Extreme.

| Weapon class | Engaged | Near | Far |
|---|---:|---:|---:|
| Hand weapons | +0 | — | — |
| Handgun, SMG | +0 | +0 | −20 |
| Rifle, carbine | −10 | +0 | +0 |
| Shotgun | +0 | +0 | −30 |
| Bow / crossbow | −20 / −10 | +0 | −20 |

| Condition | Effect |
|---|---|
| Prone | −10 own Close Combat and evasion; engaged attackers +10; far attackers −10 |
| Dim / Dark / Blinded | −10 / −20 / −30 (sight tasks) |
| Dazed | −10 all checks, no reaction until end of next turn |
| Burning | Moderate D20 each turn; main action to put out |
| Unconscious | Helpless; zero HP and unstable means unconscious |

**Area effect:** roll one D20 once (base + profile); each target one DEX evasion: strong+ none, standard half (round down), failure full; one profile step lower per band from the origin; armor once.

## Saving a fallen teammate — quick procedure
Summary only; the authoritative text is F13 "Saving a fallen teammate". Each attempt uses up one trauma kit (EQ-056), success or failure; the first aid kit (EQ-055) is daily care only.
1. **At zero HP:** character is incapacitated, not automatically dead. Mark **unstable** for severe/critical injury or an established life-threatening condition; otherwise stable.
2. **Teammate aid:** a teammate with applicable medical training, suitable resources and an available **main action** makes the existing **Medicine D100 check**. Success stabilizes; ordinary failure expends the action/resources; critical failure additionally marks **one deterioration box**.
3. **If still unstable:** mark one box at the end of each **subsequent** unresolved unstable round, never the initial depletion round. **At the configured box limit (three by default; F28B) resolve mortality.** Other eligible teammates can try on later turns; protection and evacuation use normal actions.
4. **After stabilization:** deterioration stops, but HP and consciousness do not automatically return. Use F13 rest and recovery rules. No extra rescue mechanic or automatic revival.

## Encounter record (one line per participant)
| Participant | D20 | IM | Score | Aware / surprised | Range band | Main used? | Move used? | Reaction used? | Delay / readied | Current condition / resources |
|---|---|---|---|---|---|---|---|---|---|---|
| __________ | ___ | ___ | ____ | ____ | ____ | □ | □ | □ | ____ | __________ |
| __________ | ___ | ___ | ____ | ____ | ____ | □ | □ | □ | ____ | __________ |
| __________ | ___ | ___ | ____ | ____ | ____ | □ | □ | □ | ____ | __________ |
| __________ | ___ | ___ | ____ | ____ | ____ | □ | □ | □ | ____ | __________ |


**Boundary:** F13 owns injury, recovery and mortality. F14 owns stress and psychological consequences. No automatic morale roll or D&D-style challenge rating. Rolled initiative is approved (2026-12-01); its conversion values require playtest. Surprise, delay/ready and joiner procedures remain provisional. Do not double-count cover, armor or impairment.

## Simple encounter-scaling guidance (GM advice, not rules)
Use the party's overall skills, equipment, and circumstances—not HP alone. These bands are quick reminders, never encounter restrictions or a challenge-rating formula.

| Character durability | GM starting point |
|---|---|
| Low (3–5 HP) | Favor Low-harm threats, limited opposition, and clear ways to avoid or leave combat. |
| Average (6–10 HP) | Ordinary encounters with a mixture of threats, adjusted to circumstances. |
| High (11+ HP) | More dangerous opposition may be reasonable if skills, armor, and situation support it. |

**Playtest check:** Include a 3-HP participant, an 8-HP participant and a 16-HP participant; test limited reactions, cover, retreat, surrender, and multiple opponents. Record whether players had meaningful choices before incapacitation. No HP-based enemy bans, automatic modifiers, new dice, or changes to damage.

## Encounter danger without a challenge rating (P)
Start with the actual objective, not a required fight. Compare the threatened characters' remaining HP, applicable armor, expected harm profiles, relevant skill targets, available reactions and feasible exits. A specialist tier changes competence, not HP. A group that faces more consequential actions than it can answer is in greater danger even when individual opponents are inexperienced. Use GM-05's existing card and F12/F13 for resolution.

- **Manageable (P):** The characters can pursue the objective without accepting direct harm, and withdrawal remains credible. A failed check may cost time or trust rather than begin combat.
- **Dangerous (P):** Opposition can inflict consequential harm or prevent the preferred approach. Signal the danger, make alternatives discoverable and allow the group to change its objective.
- **Severe (P):** The expected harm, exposure or lack of retreat makes incapacitation credible before the party can accomplish its aim. Warn clearly; do not assume the group will or must engage.

These are descriptions, not ratings, encounter budgets or modifiers. Reassess when circumstances change. Example: an exhausted courier with 3 HP and no applicable armor faces an environmental Moderate hazard. A D20 result of 12 gives 3 + 1 = 4 harm, enough to incapacitate. An uninjured 8-HP character taking the same hit remains at 4 HP. The scene is not automatically safe for the latter; use ordinary F13 severity and recovery. Give both the option to decline exposure.

**Judgment-call register (Block 3):** (P) qualitative danger labels and preparation questions only. Existing mechanics and NPC profiles unchanged; Core sample NPC decision L11 remains with Jason.

**Acceptance:** `tests/block3-reference.test.mjs` checks the example. Not playtested; F36 must test whether the advice communicates danger without forcing combat.

## Minor NPC and NPC Group quick reference (F12C)
A designated Minor NPC leaves the fight on the first point of penetrating harm; this need not mean death. An NPC Group consists of 2–8 identical Minor NPCs, one initiative slot and one opposed attack check per distinct target per round. Successful strict wins produce 1/2/3/4 hits for Standard/Strong/Exceptional/Critical, capped by remaining group members and those able to reach the target (default four in open space). Each hit uses its own D20 harm; only the first receives the degree bonus. Armor applies per hit. Each penetrating hit against the group removes one Minor NPC; named leaders retain full records. Track current group size on the existing encounter record. No new mechanics.

## Optional force-clash desk reference (F12C)
For fictional group conflicts beyond personal-scale scenes. Keep player characters at personal scale. A clash round spans roughly one to fifteen minutes as established by the GM.

| Rating | Approximate people |
|---:|---:|
| 1 | 4–8 |
| 2 | 9–20 |
| 3 | 21–50 |
| 4 | 51–120 |
| 5 | 121+ |

| Existing F12C modifier | Value |
|---|---|
| Rating difference | +10 per step for larger force; rating adjustment capped at ±30 |
| Ground | ±10 or ±20 |
| Supply and morale | +10 fresh/well supplied; −10 short/exhausted |
| Surprise | +10 first round only |
| Player scene contribution | Up to ±10 total on next check |

Each leader makes an opposed Leadership D100 check (Resource Management for a logistics-driven clash). Use R03 distinct modifiers and normal category-then-margin comparison; ties and both-fail leave the situation unchanged. Do not double-count circumstances.

| Winning degree | Losing force outcome |
|---|---|
| Standard | −1 rating if winner's margin exceeds loser's by at least 20; otherwise position shifts |
| Strong | −1 rating |
| Exceptional | −1 rating and withdraw or surrender |
| Critical | −2 ratings |

Rating cannot fall below zero. Zero means routed or destroyed in the fiction, not automatic death of every participant; regrouping follows F24 where appropriate. Resolve PC harm only through their personal scenes. Strategic expansion is reserved for the later supplement.

**Worked example — fictional settlement dispute:** Two equal rating-2 forces have Leadership targets of 60 and 50, with no situational modifiers. The first leader rolls 25 (strong success); the second rolls 40 (standard success). Strong beats standard, so the second force falls from rating 2 to rating 1. The GM narrates reduced effective cohesion and people leaving the confrontation, not a fixed casualty count. The PCs continue their own scene; a successful contribution can affect the next clash check within the existing F12C limit. The GM reassesses whether the conflict continues.

**Table record:** Round ___ | Force A rating ___ | Force B rating ___ | Effective targets ___ / ___ | Rolls ___ / ___ | Outcome ___ | PC scene consequence ___ | Continue? ___

**Verification:** Source-derived reference only; no new numerical mechanics. Playtest rating loss, withdrawal and meaningful PC participation. F12C is the rule owner.
