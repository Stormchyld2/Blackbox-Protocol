# F28A — Hero Resource Decision and the Optional Resolve Module

Fictional tabletop reference. Companion to F28 (complexity and optional rules), R02 (retries and pushing), R04 (circumstance D20) and F14. **Status: Decision approved by Jason 2026-11-30: no hero resource in Core, with Resolve as an optional module.** The Resolve numbers in section 5 (pool size, refresh, earning, spends, Team Resolve) remain **Proposed** and need playtest.

The benchmark games each carry some way for a player to bend a bad roll or protect a character: luck, fate, inspiration, hero points. Blackbox Protocol has none written. This file records the decision, argues for a default, and specifies the optional module so the ruling is a choice between finished options.

**Marking.** *(P)* marks a new number or judgment call. Section 6 lists them.

## 1. The question

Should a player have a resource they spend to improve a result or avoid a consequence, and if so, what is the default?

## 2. What the game already has

| Existing tool | What it already does | Source |
|---|---|---|
| **Push** | Once per failed, non-critical check, declare an extra risk and cost before rolling again. A second failure costs the declared consequence. | R02 |
| **Assistance** | Up to two helpers give +5 each. | R02, F11A Help |
| **Reactions** | One defense per round, declared before dice. | F11, F12 |
| **Circumstance D20** | Optional independent opportunity or complication. | R04 |
| **Recoverable stress** | Stress is fully recoverable; strong successes add none. | F14 |
| **Failure is not a dead end** | A failed roll costs time, trust or resources, never the path. | F15 |

Push is already a risk-for-reroll valve. What the game lacks is a way for a *player* to protect a *moment*: to spend something finite on a roll they know matters.

## 3. Options

| Option | What it is | For | Against |
|---|---|---|---|
| **A. None** | Written down as a deliberate choice. Push, assistance and recoverable stress are the safety valves. | No new bookkeeping. Keeps the grounded thriller tone and the D100 probabilities in R06 intact. Matches canon that failure has costs but never kills the story. | A player at a crucial roll has only Push. No way to reward a character taking on a complication. |
| **B. Optional Resolve module** (section 4) | A small per-session pool. Spend one for +10 before a roll or to halve one stress gain. | Gives players one deliberate lever. Bounded and refreshes, so it never builds into permanent power. | One more thing to track. Pushes outcomes toward success. |
| **C. Core hero point** | Every character always has Resolve and it is part of the rules text. | The most consistent with other games. | Changes the core probabilities. Weakens the tension the game is built on. |

## 4. Decision (approved by Jason, 2026-11-30)

**Adopt A for the Core text, and ship B as a labeled optional module** in the Core appendix and in the GM Handbook. The Core Rulebook states plainly: "Blackbox Protocol has no luck, fate or hero-point mechanic by default; use Push (R02) when the stakes justify the risk." A table that wants a lever turns on Resolve at Session Zero (F28 optional rules; a Session Zero line item, F03). This keeps canon unchanged and makes the optional lever a table choice, not a rules change. *(P)*

Option C is not recommended: it would move the default probabilities that R06 documents and that the combat balance work is built on.

## 5. The Resolve module (optional, Proposed)

### 5.1 The pool
Each player character has **Resolve** (a whole number, 0 to 3). It is a play resource, not an attribute, a derived statistic or a stress track. It never reduces anything else and no event removes it permanently. *(P)*

- **Refresh.** At the start of each session, a character holding less than **2** Resolve is raised to **2**. A character holding 3 keeps it. The maximum held is **3**. *(P)*
- **Earn.** When a player *accepts* a complication the GM proposes (a cost in time, resources, position or comfort that does not require a roll), the character gains **1 Resolve**, to a maximum of 3. At most **one** Resolve per scene. The GM may propose; the player may refuse. *(P)*
- **Spend.** Each spend costs **1**.

### 5.2 Spends

| Spend | When | Effect |
|---|---|---|
| **Edge** | Before the dice are rolled on one D100 check the character makes | **+10** as a distinct R03 modifier. The final target is still clamped to 1 to 99 after all modifiers. |
| **Steady** | After a WIL check for a pressure event has resolved | The stress gained from that event is **halved, rounded down**. |

**What Resolve cannot do.** It cannot be spent after the roll to change the result (so it is not a reroll). It does not change a critical failure (100) or the critical success (01) on the dice. It cannot create a clue, replace the Push rule or let a character do what is impossible. It cannot be spent on someone else's check. One Edge per check and one Steady per event. *(P)*

### 5.3 What Edge is worth

Using the R06 category table (success total equals the clamped target):

| Target T | With Edge (T+10) | Total success chance gained |
|---:|---:|---:|
| 30 | 40 | +10 points |
| 50 | 60 | +10 points |
| 70 | 80 | +10 points |
| 90 | 99 | +9 points (clamp) |

The gain is a flat 10 percentage points on total success except at the top of the range, where the clamp at 99 limits it. A character with target 50 who spends Edge goes from 50% to 60% success. This is about one extra success in ten attempts, deliberately smaller than a full reroll.

### 5.4 Shared party resource variant *(P)*
A table may use **Team Resolve** instead: one pool for the whole party, set at the start of each session to **the number of player characters**, maximum **that number plus 1**. Any player may spend from it using the 5.2 spends; accepted complications earn **1 Team Resolve** per scene as in 5.1. The pool is spent by the character making the check. Use this variant when a table wants the group, not individuals, to make the lever decision. It is a variant of the same module, not an additional one.

### 5.5 What it is not
Resolve is not luck, which has no in-fiction reason to run out, and it is not a gambling mechanic. It is a bounded, visible commitment: a player who spends it is saying that this roll is the one that matters. Nothing about it affects stress, injury, recovery or the F10 competency record.

### 5.6 Completion rules (2026-12-07, Proposed)

These close the places where 5.1 to 5.5 left the table to improvise. They change no number above.

- **Scene.** A scene is one continuous stretch of play in one place with one immediate purpose, as the GM frames and closes it. A change of place or of purpose ends it. The "one Resolve per scene" limit counts per scene so defined.
- **Accepted complication.** The GM offers it before a roll or outside any roll and states a concrete cost in time, resources, position or comfort. It must not be a consequence already due from a roll, any harm, stress or injury, or a cost the character could not reasonably accept. Refusing costs nothing and cannot be pressed. The Resolve is earned only when the cost actually applies in play.
- **Timing.** Edge is declared before the dice on one check and applies to that roll. A Push reroll (R02) is another roll of the same check: Edge does not carry to it and cannot be spent again. Steady is spent once per pressure event, after the WIL check has resolved, and only on the stress that event gave.
- **Stacking.** Edge is a distinct R03 modifier. It adds to assistance (R02) and to any dial modifier such as the Forgiving +10 to stabilize (F28B), and the final target is clamped to 1 to 99 once, after all modifiers.
- **Never spent on.** Death, deterioration boxes or any mortality outcome; a critical result; a clue; an impossible act; someone else's check. A medic may spend their own Edge on their own stabilization check.
- **Persistence.** The pool is written on the sheet as "Resolve __ / 3" and carries between sessions. The session refresh only raises a pool below 2 to 2; it never lowers one. Turning the module off preserves the written value but it cannot be spent; turning it on again resumes it.
- **Team Resolve.** The pool is set at the start of each session to the number of player characters present at that session start, with maximum one more. A campaign uses individual pools or Team Resolve, never both, and changes only at Session Zero or a campaign boundary.
- **Approval.** These rules and every number in section 5 remain Proposed. The module is off in every preset; Custom may switch it on only as explicit playtest content with table agreement (F28 manifest), including when the Forgiving dial intends it.

## 6. Judgment-call register

1. **The default is "no hero resource" for Core, with Resolve as an optional module. Approved by Jason 2026-11-30.** The remaining numbers are Proposed.
2. Resolve range 0 to 3, starting each session at 2.
3. Earned by accepting a GM-proposed complication, at most 1 per scene.
4. Edge is +10 declared before the roll; Steady halves one stress gain, rounded down.
5. Resolve cannot affect critical results, cannot create clues, and cannot be used after the roll.
6. Team Resolve variant: pool equals the number of PCs, maximum PCs plus 1.

## 7. Consistency with canon

- **Human only; no ancestries.** Resolve is the same for every character.
- **Stress stays fully recoverable.** Steady reduces a gain; nothing here causes permanent loss.
- **D100 for skills, D20 for initiative.** Resolve adds a modifier; it adds no die.
- **Point-based creation, competency-based advancement.** Resolve is not bought at creation and is not advancement.

## 8. Acceptance

`tests/block1-reference.test.mjs` and `tests/canonical-integrity-resolve.test.mjs` enumerate the Edge effect against the R06 category table across targets 1 to 99, checks the clamp and the halving rule, and checks that Resolve caps hold. Not playtested; F36 must test whether Edge is used too often, too rarely, or only at the last moment.
