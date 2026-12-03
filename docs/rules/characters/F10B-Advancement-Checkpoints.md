# F10B — Advancement Checkpoints (skill checkpoint rolls and attribute advancement)

Fictional tabletop reference. Companion to F09, F10 and F06. **Status: Proposed, playtest required; the three rulings of 2026-12-01 in section 7 are approved.** F10 stays the authority for what earns a mark, how much a roll grants and the caps. F10B adds the one thing F10 left loose: *when* the checks are made, in what order, and what a record must contain, so a table or a program can run them the same way. It adds no die, pool or track.

**Marking.** *(P)* marks an originally proposed number or judgment call. The dated approvals and §7 disposition take precedence over historical *(P)* labels. Everything not marked *(P)* restates approved F10 and DESIGN-NOTES text.

## 1. Three checkpoints

| Checkpoint | When it happens | What it can produce |
|---|---|---|
| **Scenario checkpoint** | At the end of a meaningful scenario. The GM may combine sessions into one scenario. | One mark per general skill that was used with stakes or feedback. |
| **Downtime checkpoint** | At the end of a downtime block, or when a character's downtime is summarized. | One mark per completed 40 active hours of nonroutine practice in a skill (F10 section 1). Partial hours carry forward. |
| **Attribute checkpoint** | At most once per character per in-world month (at least 30 days since that character's last attribute checkpoint). | One check for one nominated attribute. |

A scenario and a downtime checkpoint can fall on the same day. Each mark still needs its own distinct activity; the same hours or the same scene never earn two marks (F10 section 5).

## 2. Skill checkpoint roll (restated from F10)

1. List the marks, oldest first.
2. For each mark, roll D100 against the skill's **current underlying value**. A result **strictly above** it succeeds. A skill at 99 needs no roll. A roll of 100 succeeds below 99 (the advancement roll is not task resolution).
3. On success roll D20 for the increase: 1-5 gives +1, 6-10 gives +2, 11-15 gives +3, 16-20 gives +4. The skill cannot pass 99.
4. On failure the mark is spent. No modifiers apply, and competency bonuses are not part of the roll.
5. The next mark in the list uses the new value.

Expected gain per mark is in F10 section 8. The examples in section 6 below use these exact steps.

## 3. Attribute advancement

**Eligibility.** For the month the player nominates one attribute. The GM approves it when the character did sustained, documented, relevant work with it for at least 30 in-world days. *(P)* *(Approved 2026-12-01)* The record shows **at least 20 active hours** of that work in the period, using the F10 hours ledger without double-counting hours already credited to a skill mark.

**Roll.** D100 strictly above the attribute's current underlying value gives +1, ceiling 100. There is no D20 increase, no modifier and no second check in the month.

**After the roll.**
- A failed check uses up that month's attribute checkpoint. The same evidence cannot be reused next month; a new month needs new work.
- A success changes dependent statistics under F06 (Health, Stamina, Resilience, Initiative, Movement index, Carry, Recovery) and the skill base floor(attribute / 2). Current Health, Stamina and stress are not refilled (F10 section 2).
- Disuse after six months stays as in F10: contextual unfamiliarity first, optional -5 in Advanced and Simulation, no automatic loss of the underlying value.

**Pace.** The chance of success each month is 100 minus the current value, in percent, so low attributes rise quickly and high ones slowly. Expected months for a character who nominates one attribute every month:

| From | To | Expected months |
|---:|---:|---:|
| 15 | 30 | 19.3 |
| 30 | 50 | 33.4 |
| 50 | 70 | 50.4 |
| 60 | 80 | 68.1 |
| 70 | 80 | 39.7 |
| 80 | 90 | 66.9 |

Expected gain at 80 is 0.20 per eligible checkpoint, as F10 section 8 states. These are *(P)* pacing observations, not tuning: F36 must test whether the pace feels too slow for scenario play and too fast for long downtime campaigns.

## 4. Order at a close *(approved 2026-12-01)*

When one close covers several checkpoints, resolve in this order so results never depend on table habit:

1. Skill marks, oldest first, each against the value left by the previous one.
2. The attribute check, if eligible.
3. Recalculate derived statistics and skill bases (F06).
4. Write the ledger entries.

The same attribute may be nominated in consecutive months; there is no cooldown. Because the attribute check comes after the skill checks, an attribute rise at this close never changes the targets of marks being resolved at the same close. It applies from the next close. Jason approved this order; there is no table option to reverse it.

## 5. Records for the shared development ledger

Three entry types extend the F10 ledger. A program should refuse an entry with a missing field, and should compute the result rather than accept it typed in.

| Entry | Fields |
|---|---|
| `skill-mark` | ID, character, skill, source (scenario or downtime), evidence or hours, date, state (open or spent). |
| `skill-check` | ID, mark ID, skill, value before, D100 roll, D20 roll (only if the D100 succeeded), increase, value after, date. The increase and value after are derived from the rolls. |
| `attribute-check` | ID, character, attribute, month (YYYY-MM), evidence note, active hours, GM approval, value before, D100 roll, value after, date. One per character per month. |

Corrections follow F10 "Post-play corrections". A missing roll leaves the entry pending; never invent one.

## 6. Examples

1. **Scenario with two skills.** After a scenario Mara has a mark in Stealth (underlying 62) and Persuasion (48). Stealth: D100 71, above 62; D20 13 gives +3, Stealth 65. Persuasion: D100 40, not above 48, mark spent, no change.
2. **Two marks in one skill.** Eight downtime weeks of 40 practice hours each give Ken two Mechanics marks at 75. First roll 76, D20 18 gives +4, 79. Second roll 78 fails against 79 and is spent.
3. **Attribute.** Priya (PER 52) logged 24 active hours of survey and observation work across 31 days; the GM approves. D100 52 is not above 52, so no change and the month is used. Next month with new work: D100 53 succeeds, PER 53. Her skill base from PER does not change (floor 53/2 = 26, floor 52/2 = 26), but Initiative = floor((DEX+PER)/2) is recalculated.
4. **Same close.** Marks and an attribute check on one close: the marks resolve against the old attribute, the attribute check follows, and any change in skill base applies from the next close.

## 7. Judgment-call register

| ID | Judgment call | Where | Status |
|---|---|---|---|
| A1 | Attribute eligibility needs at least 20 active hours of relevant work in the month | section 3 | **Approved 2026-12-01** |
| A2 | Order at a close: skills, attribute, recalculation | section 4 | **Approved 2026-12-01** |
| A3 | A failed attribute check uses the month and cannot reuse its evidence | section 3 | Proposed |
| A4 | Ledger entry types and required fields | section 5 | Proposed |
| A5 | No bar on nominating the same attribute in consecutive months | section 4 | **Approved 2026-12-01** (Jason declined a cooldown) |

Pace figures in section 3 stay Proposed observations for F36.

**Acceptance.** `tests/f10b-checkpoints-reference.test.mjs` enumerates the skill roll (every D100 and D20 pair), the attribute pace table, the ordering rule and the ledger validation. Not playtested; F36 must test pace and record keeping. No human sessions performed.
