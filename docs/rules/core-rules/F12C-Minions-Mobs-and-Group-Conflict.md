# F12C — Minions, Mobs and Group Conflict

Fictional tabletop reference. Companion to F12, F12A, F12B and F23. **Status: Proposed, optional, playtest required.** F12 deliberately has no numeric multiple-opponent bonus, and this file keeps that. It gives the GM two speed tools for crowds of weak opponents (**minions** and **mobs**) and one optional abstraction for larger clashes (**forces**). Combat stays one D100 check, one D20 harm roll and one reaction per round. No new die is added.

**Marking.** *(P)* marks a new number or judgment call; section 6 lists them.

## 1. Minions *(P)*

A **minion** is an NPC the GM designates as a nameless, lightly committed opponent: a hired thug, a panicked bystander with a weapon, a feral animal in a pack. A minion is built like any NPC (Novice tier, NPC-ARCHETYPES). Only two things differ:

- **One-hit rule.** The first time a minion takes harm after armor (1 or more), it is **out of the fight**. It is not necessarily dead: it falls, flees, surrenders, or is incapacitated. Roll no HP. The GM decides which, from the fiction and the harm profile.
- **No heroics.** A minion never makes decisions beyond the immediate fight and breaks at the first real cost: if half or more of their group are down, remaining minions may flee or surrender (GM's call, not a roll).

Named NPCs, rivals and anyone the story cares about are never minions. A minion who proves interesting can be promoted to a full NPC at any time.

## 2. Mobs *(P)*

A **mob** is a group of identical minions the GM runs as one participant (F11 already lets the GM roll once for a group, with one initiative slot). A mob is **2 to 8 minions**.

**Mob attack.** Each round the mob makes **one D100 check per distinct target**. The target's single reaction applies to that check as usual (F12: one reaction per round). The result sets how many minions land a hit:

| Result of the mob's check | Minions who hit |
|---|---:|
| Failure, or the target wins | 0 |
| Standard success (attacker strictly wins) | 1 |
| Strong success | 2 |
| Exceptional success | 3 |
| Critical success | 4 |

The number of hits is capped by the number of minions who can reach the target (positions around the target; the GM sets this, **4** by default for an open space) and by the mob's current size. **Each hit rolls its own D20 harm** with the minions' weapon profile, armor and degree (the mob's category sets the degree bonus for the first hit only; later hits use standard degree +0). Armor applies once per hit as usual.

**Why this is not a bonus.** The mob does not get a numeric bonus to hit. It gets *more chances to land harm when it wins*, in proportion to its size, and a defender's single reaction still opposes it. A single defender facing four minions faces the same attack check as one minion but a larger expected harm result.

**Mob attrition.** When the mob takes harm, each hit that gets through removes **one minion** (one-hit rule). Area effects (F12B) remove any minion inside the area on a hit. Suppress (F12) pins a mob like any group.

**Mixed groups.** A group of different minions can be split into mobs by weapon type (a mob of armed minions, a mob of unarmed). A named NPC leader acts separately.

## 3. Defending against a mob

A target facing a mob has the usual options: evade, use cover, retreat, parley, or use the environment. Numbers matter: a lone character in the open facing six minions is in real danger and the GM should signal it clearly before it escalates (a warning of intent, a visible group). Surrender and withdrawal are legitimate (F12). A group of minions will often break before the characters do.

## 4. Group conflict at scale: forces *(optional)* *(P)*

For events larger than a scene (a settlement defense, a convoy ambush, a standoff between two groups), the GM may run the clash with **forces** instead of individuals. This is not a mass-combat game; it is a way to resolve what happens when many people on each side are fighting while the player characters do something that matters.

**Force rating** (a whole number 1 to 5):

| Rating | Rough size (people) | Example |
|---:|---|---|
| 1 | 4 to 8 | A patrol, a work crew |
| 2 | 9 to 20 | A guard post, a raiding party |
| 3 | 21 to 50 | A small militia, a convoy escort |
| 4 | 51 to 120 | A town's defense |
| 5 | 121 or more | A large faction's field force |

**A clash round** (about a minute to a quarter hour, as the fiction sets):

1. **Each side's leader makes one opposed D100 check** using **Leadership** (or Resource Management for a logistics-driven clash). Apply distinct R03 modifiers:
   - **Rating difference:** +10 per step for the larger force, up to **±30**.
   - **Ground:** cover, high ground or a prepared position ±10 or ±20.
   - **Supply and morale:** well supplied or fresh +10; short or exhausted −10.
   - **Surprise:** the surprising side +10 for the first round only.
   - Player-character actions in the scene (see 3 below) can add up to **+10** in total.
2. **Compare** with the normal opposed procedure (category then margin, ties no change). The winner inflicts losses:

| Winner's category | Loser's force |
|---|---|
| Standard | −1 rating *(minimum 0)* only if the margin is 20 or more; otherwise position shifts |
| Strong | −1 rating |
| Exceptional | −1 rating and the loser must withdraw or surrender |
| Critical | −2 ratings |

3. **Player characters** are not abstracted. Between clash rounds the GM runs their scenes at personal scale (F12) or as an F15A-style task (cut the power, find the hidden path, hold a doorway). A success in one of those scenes gives the leader up to **+10** on the next clash check; a failure can give up to **−10**. Characters in the thick of it take harm from the scene's hazards, not from the force clash.
4. **Rating 0** means the force is routed or destroyed. It can regroup after a recovery period (F24).

Force clashes are a story tool for the GM to decide *who wins and what it costs* when the answer should depend partly on what the characters did. They never replace the characters' own scenes.

## 5. Quick reference

| Situation | Tool |
|---|---|
| A few nameless thugs | Minions: first harm takes them out |
| A crowd of up to 8 the same | Mob: one check per target; strong or better can hit twice or more |
| A settlement or convoy clash | Forces: leader's opposed check, ratings fall |
| A named opponent | Full NPC; no one-hit rule |

## 6. Judgment-call register

1. One-hit rule for minions (any harm after armor takes the minion out).
2. Mob size 2 to 8; one check per target; hits by category 1, 2, 3, 4; default positions 4.
3. Degree bonus applied to the first hit only.
4. Force ratings 1 to 5 with size bands.
5. Clash round: opposed Leadership or Resource Management; ±30 cap from rating difference; ground ±10 or ±20; supply ±10; surprise +10; character actions ±10 total.
6. Losses by category (standard needs margin 20 or more to cost a rating).

## 7. Acceptance

`tests/block1-nice-reference.test.mjs` enumerates the mob hit-count distribution over all 100 D100 results and defender targets, and the force clash outcomes. Not playtested; F36 must test whether mobs are too lethal, whether the one-hit rule feels cheap, and whether force clashes remain a story tool.
