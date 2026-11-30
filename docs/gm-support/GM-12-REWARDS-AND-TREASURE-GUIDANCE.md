# GM-12 — Rewards and Treasure Guidance

**Status: Proposed GM guidance.** Companion to F10 (advancement), F17 (equipment), F18 (economics), F22, F23, F24 and F26, and to GM-10 (finances). Amounts are Proposed and use the approved F18A Modest monthly lifestyle cost ($2,600) as the reference, rather than starting funds. Existing ratios are retained; this is flexible fictional compensation guidance. **Marking.** *(P)* marks a new number or judgment call; the register at the end lists them.

## 1. Principles

- **There is no experience award.** Advancement is competency-based: it comes from completed learning (F10, CCDD-19), not from kills, treasure or session count. A reward never grants levels, CDR or free skill. A reward can, however, **open a door to learning** (section 4).
- **Rewards are things the world would plausibly give.** A job pays what the client can pay. An abandoned cache holds what people left. An opponent carries what they would carry (F17), not a treasure hoard. The GM does not generate loot to balance a fight.
- **Scarcity is the baseline.** In Signal Lost and Dead Zone, goods are worth more than money and a full cache can be life changing. Core settings run on ordinary pay (GM-10, F18).
- **Variety beats volume.** Money, goods, access, information, standing, equipment, assets and learning are all rewards. Give a mix.
- **Rewards follow stakes and time, not violence.** A dangerous job pays more than a safe one. A job solved by talk pays the same as one solved with force.
- **No obligation to reward.** Some jobs pay nothing but good will; some pay late; some pay in a favor (F18 obligations).

## 2. Kinds of reward

| Kind | What it is | Where it lives |
|---|---|---|
| **Funds** | Cash or credit for a job | F18, GM-10 |
| **Goods** | Supplies, fuel, food, trade stock, parts | F20 supply lots, F17 |
| **Equipment** | A tool, vehicle, weapon or kit of a specific kind | F17, the catalogues |
| **Access** | A key, a pass, an invitation, permission to use a place or a route | F16, F22 |
| **Information** | A lead, a record, a contact, a map | F15 clue rules |
| **Standing** | Goodwill from a person, faction or community (F16 standing, ±1 to ±3) | F16, F23 |
| **Assets** | A building, land, an animal, a shop share | F17, F22 |
| **Learning** | A mentor, a book, a workshop, qualifying practice | F10, section 4 |

## 3. Sizes *(P)*

Funds per character for a job, as a share of the F18A $2,600 Modest monthly lifestyle reference (P). The fee also scales with risk, time and the client's means; use this as a range, not a price list.

| Size | Share | At $2,600 (P) | Typical fit |
|---|---:|---:|---|
| **Token** | 2% | $52 | A favor, a delivery, a small errand |
| **Minor** | 5% | $130 | A day's honest work, a modest risk |
| **Moderate** | 20% | $520 | A session-long job with real risk |
| **Major** | 60% | $1,560 | A multi-session job, serious danger or high skill |
| **Exceptional** | 150% | $3,900 | A campaign-changing job, a rare opportunity |

**Goods.** Convert by value at the setting's scarcity (GM-10: ×1, ×2 to 5, ×5 to 20). A moderate fee in a scarce setting is a few days of supplies for the group, not a bag of cash.

**Equipment and assets.** Price them from the catalogues and treat them like funds. One notable item per major job is plenty. A rare or unique item needs a reason it exists and a reason the characters do not already own it.

**Standing.** A job well done is a minor or significant event (±1 or ±2). A major event (±3) should reshape what the audience will do for the characters. Standing is never a payment that is spent; it is a record of goodwill (F16).

## 4. Learning as a reward

Advancement is by hours of qualifying learning and assessment (F10, TRAINING-PROGRESSION-REVISION). A reward may be an **opportunity** to train, not progress itself:

| Reward | What it gives |
|---|---|
| **A mentor** | A qualified teacher for a competency; supervised practice earns the supervised credit rate (F10) |
| **Resources** | Access to a workshop, a library, a lab, practice equipment (F10 resource verification) |
| **Time** | A stretch of downtime protected from other duties |
| **A place** | A recognized practice setting where assessment is possible |

None of these adds hours or levels by itself. The character still does the qualifying hours and passes the assessment.

## 5. Planning a job's reward

1. **Who is paying, and what can they pay?** A county office pays in fees and a letter of reference; a farm pays in goods; a faction pays in access and favors.
2. **How risky and how long was it?** Use the size table as a starting point.
3. **Pick a mix.** One main reward and one or two smaller ones of a different kind.
4. **Add a cost or a string.** Many rewards come with an obligation (F18), a rival, or a question (a person who wants to know where the group got the item).
5. **Record it.** F18 for payments and debts; F17 for items; F16 and F23 for standing; F24 for world effects.

## 6. Searches and finds

For loose finds (RT-08 in GM-11), the GM picks the item from the catalogues, not from a loot list. A found item has an owner, a condition (F17 wear) and sometimes a trace of who left it. Do not let a find replace the need to buy, repair or craft in the long run; a cache is a windfall, not an income.

## 7. Judgment-call register

1. (P) Rebase the existing percentages (2%, 5%, 20%, 60%, 150%) on F18A's approved Modest monthly cost of $2,600: $52, $130, $520, $1,560, $3,900. Preserve ratios; these are per-character examples, not guaranteed rates.
2. Standing as a reward: ±1 or ±2 for ordinary jobs; ±3 for major.
3. Learning opportunities as rewards, never as free progress.
4. One notable item per major job.

## 8. Acceptance

`tests/block1-nice-reference.test.mjs` checks the percentage-to-dollar table against the revised $2,600 baseline; the source expectation is migrated in Block 4, not disabled. tests/block4-reference.test.mjs checks the same reference against F18A. Not playtested; F36 must test whether the sizes feel right against F18A's approved lifestyle ladder.

**Calibration note (P):** a Moderate fee of $520 is one fifth of a Modest month. A four-character party receiving that fee each costs the client $2,080; the GM checks the client's means and may instead negotiate a smaller total or noncash benefit. No mandatory payment, automatic wealth increase or change to F18A.
