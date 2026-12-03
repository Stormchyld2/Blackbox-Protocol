# F23A — Followers, Allies and Hirelings

Fictional tabletop reference. Companion to F23 (factions), F16 (standing and obligations), F18 (economics), F11 (action economy) and the NPC archetypes (`World/Characters/NPC-ARCHETYPES.md`). **Status: Proposed, playtest required.** It covers the non-player characters who work with a party: who they are, what they do in a scene, what they cost, and how their loyalty is recorded. It adds no new die or track; loyalty is F16 standing.

**Marking.** *(P)* marks a new number or judgment call; section 7 lists them.

## 1. Four kinds of helper

| Kind | Who | What binds them | Who runs them |
|---|---|---|---|
| **Contact** | Someone who answers a call or shares information | Goodwill and standing | GM, off-screen |
| **Ally** | An independent person with their own goals who works alongside the party for a time | Shared goal; F16 standing | GM |
| **Hireling** | Someone paid for a defined job | A contract: scope, pay, duration (F18 obligation) | GM, directed by the hirer within scope |
| **Follower** | A long-term companion, apprentice or retainer who has tied their path to a character | Loyalty; F16 standing | GM, with the player's direction in scenes |

A helper is always a full NPC: seven attributes, the usual derived statistics, general skills and the same rules for harm, recovery and stress. There is no separate NPC advancement system (NPC-ARCHETYPES). Use the three archetype tiers (Novice, Competent, Expert) to set their skills.

## 2. In a scene

- **Initiative and actions.** A helper takes its own turn in the order, with its own main action, movement and reaction (F11). A helper is never a free extra action for the player.
- **Direction.** The player may give a helper an instruction as incidental speech (a sentence). The helper carries it out as they see fit; the GM decides how a stressed or frightened helper behaves, and the helper's player-facing answer is the GM's.
- **Command limit** *(P)*. A character can actively direct **max(1, floor(PRE / 25))** helpers at a time in an encounter (PRE 50 gives 2). Others act on their own as the GM runs them.
- **Assistance.** A helper who helps with a check uses F11A Help and counts toward the R02 cap (+5 each, +10 total).
- **Harm.** Helpers take harm and are stabilized as any NPC (F13). Their loss, if close to a character, is a distinct pressure event (F14A), usually moderate.

## 3. Cost *(P)*

F18A now supplies approved monthly income and lifestyle guidance, not a universal daily wage table. Costs are therefore stated as **ratios to what the hirer's own character would earn for the same time**, so they follow whatever calibration is adopted.

| Helper tier | Price for the job, relative to the hirer's own daily earning for equivalent work | Typical use |
|---|---|---|
| Novice | **0.5×** | Labor, lookouts, drivers |
| Competent | **1×** | Technicians, guides, guards |
| Expert | **2×** | Specialists, advisers, couriers with trusted routes |

Add **Hazard**: dangerous work (an armed guard, a ride through bad territory) costs **+50%** *(P)*. In Signal Lost and Dead Zone settings, pay is usually goods or supply lots (F20) rather than cash, at the scarcity prices in GM-10. Hirelings also need **provisions** (one food and one water ration unit per day, F20), which the hirer supplies.

A helper is **never** purchased outright. People are not property, and a follower's cost is the care and risk the character takes on, not a price.

## 4. Loyalty is standing

A helper's attitude toward a character is an F16 **standing** (−10 to +10) with a stated scope. It starts at **+1** for a hireling on a fair contract, at **+3** for an ally who shares the goal, at **+4** for a new follower, and at **0** for a contact. Standing changes only by evidenced events: ±1 minor, ±2 significant, ±3 major, exactly as F16 says. There is no morale roll (F12) and no automatic check.

| Standing | What the helper will do *(P)* |
|---|---|
| +6 to +10 | Takes real risk or spends their own resources for the character |
| +2 to +5 | Does the job and covers ordinary risk |
| −1 to +1 | Does only the stated job |
| −5 to −2 | Refuses risky tasks, withholds effort, may quit at a natural break |
| −10 to −6 | Leaves, informs on or acts against the character if the fiction offers a way |

These are cues for the GM, not scripts; the helper still has their own goals and judgment.

**What moves standing.** Keeping promises, paying on time, sharing danger fairly and treating the helper with respect raise it. Breaking a contract, leaving them to danger, using them for something outside the agreement and abandoning them lower it. A helper who is badly used leaves; one who is well treated may bring the character trouble out of loyalty.

## 5. Acquiring and losing helpers

- **Hiring.** The GM sets availability from the setting and the market (F18, F22, F24). The hire is an F18 obligation: parties, scope, pay, duration, termination terms.
- **Persuading an ally.** F16 social checks and the ally's own goals. An ally is not owed.
- **Followers.** A follower arrives through play, not a purchase. They commit when a character has earned **+4 standing** with someone who wants a longer path: an apprentice, a rescued survivor, a mentee.
- **Leaving.** A helper leaves at the end of a contract, at a natural break, or when standing reaches −6. They are not removed arbitrarily by the GM and their departure should be foreshadowed.
- **Death.** A helper's death follows F13. A character may mourn or avenge; no rule demands either.

## 6. Quick reference

| Question | Answer |
|---|---|
| How many can I direct in a fight? | max(1, floor(PRE / 25)) |
| Do helpers get free actions? | No; they act on their own turns |
| What do they cost? | 0.5×, 1× or 2× your daily earning for the job; +50% if dangerous |
| How do I know they will stay? | Their F16 standing; −6 or lower and they leave |
| Do they level up? | They use the normal NPC rules; no separate advancement |

## 7. Judgment-call register

1. Four helper kinds and their binding (contact, ally, hireling, follower).
2. Command limit max(1, floor(PRE / 25)).
3. Cost ratios 0.5×, 1×, 2× with +50% for hazard, using comparable daily earnings; F18A now supplies monthly context without a universal daily conversion.
4. Starting standing: hireling +1, ally +3, follower +4, contact 0.
5. Standing bands applied to helper behavior (the helper behavior table).
6. Followers commit at +4 standing; leave at −6.
7. People are never bought outright.

## 8. Acceptance

`tests/block1-nice-reference.test.mjs` checks the command limit across PRE 1 to 99 and the cost ratios. Not playtested; F36 must test whether helpers crowd the table or make parties safer than the design intends.

**Publication reference:** GM Handbook Block 4 includes a worked helper example; proposed ratios, limits and standing thresholds unchanged.
