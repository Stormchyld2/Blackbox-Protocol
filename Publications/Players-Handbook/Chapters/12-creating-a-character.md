# Chapter 12 — Creating a character

*Sources: F07.1 (approved 2026-12-01), F07.2–F07.12, F07A (age bands standard, approved 2026-12-01), F07B, F08, F09, F18, F28A, DESIGN-NOTES 1.5, 2.3–2.6 and CCDD-12/20, STARTING-INVENTORIES. Numerical defaults are provisional pending playtesting (F36). Marked [Proposed] where a source is still Proposed. Status: working draft; written to be read by players.*

Characters in Blackbox are built, not rolled. You spend a fixed budget of points on seven attributes, an occupation, skills and competencies, then record what the character owns. Nothing is random and nothing is a class. An occupation says where a character has been, not what they must become. If you would rather start playing now, the ten pregenerated characters were built with exactly these steps; see 12.13.

## 12.1 Before you start
Creation follows the table's **campaign agreement** (Session Zero, optional but recommended; Chapter 1 and the GM Handbook). Ask the GM for four things before you begin:

- **The era.** This chapter builds a character for the Blackbox Protocol era. Signal Lost and Dead Zone use the same steps with different budgets for occupational skills and competencies (12.5, 12.7); their other creation details come with those books.
- **The resource tier.** The GM sets the campaign to *constrained*, *ordinary* or *well-supported*. It decides how complete your starting kit is (12.9).
- **Optional rules.** Your table may use the Resolve module (12.10), the long-campaign aging review (12.2), a gentler death variant, or other options from the campaign agreement.
- **Restrictions.** The GM may limit occupations, gear or house rules for the campaign. Anything that departs from this chapter is written down and approved by the GM. It never overrides the core rules silently.

A character who carries on from one era to the next never receives a second creation budget. They keep their attributes, skills, competencies and whatever they actually still own (Chapter 11).

## 12.2 Who is your character?
Start with a short concept: a name, an age, where they come from, what they did for a living, what they care about, and why they work with the other characters. Two or three sentences are enough. The identity prompts below help; answer as many as you like. They are optional and they have no mechanical effect by default.

| Prompt | What to decide |
|---|---|
| **Manner** | How they carry themselves; what strangers notice first |
| **Principles** | What they hold to even when it costs them |
| **Bonds** | Who or what they are answerable to |
| **History** | One thing they are proud of, one they would change, one person who shaped them, one place they will not go back to |
| **Complication** | Something unresolved that could cause trouble |
| **Wants** | What they want in a year, in ten years, and what they fear to want |
| **Relationship to the group** | Why they are here and what would make them leave |

The GM may build a scene from a bond or a complication, offered and never forced. Your character's personality and goals always belong to you.

**Age.** Player characters are adults. Age is part of the character's history and how they present, and it has one small effect on the sheet: a trade. After you set your attributes (12.3), you may make **one age trade** for your starting age band. It moves up to 5 points between attributes, never changes the 350 total, and keeps every attribute between 15 and 80. Take less, or none, if you like.

| Starting age | Age trade (up to 5 points) | Also |
|---|---|---|
| 18 to 29 | Move points from INT, PER, WIL or PRE into STR, CON or DEX | None |
| 30 to 49 | None | None |
| 50 and over | Move points from STR, CON or DEX into INT, PER, WIL or PRE | One personal skill may take up to 25 points instead of 20 (12.6) |

The trade is the same size in both directions, so no age is better than another. It is a record on your sheet, with your starting age. Age never adds a penalty to a roll, never sets a maximum age and never reduces an attribute below the creation range. Tables that cover many in-world years may also use the **aging review**: once for every ten full in-world years after the start, a character aged 50 or older may move up to 5 attribute points between the physical attributes (STR, CON, DEX) and the mental and social ones (INT, PER, WIL, PRE), in either direction. The total stays 350. A character who starts at 52 has already taken the 50 and over trade, and first reviews ten years later.


A character's history does not hand out mechanical benefits by itself. A benefit comes from a creation rule in this chapter or from a GM-approved record. Writing "former detective" in the history does not grant detective skills; choosing the occupation does.

## 12.3 Attributes
Every character has seven attributes: **STR, CON, DEX, INT, PER, WIL** and **PRE**. They are described in Chapter 3.

1. Write 30 next to each attribute. That is 210 points.
2. You have **140 additional points** to spend on any attribute.
3. You may **reclaim** points from any attribute, down to a minimum of 15, at one for one. Every point you reclaim adds one point to the pool you can spend. You may reclaim up to 15 from each attribute.
4. When you are done, the seven attributes total **exactly 350** and every attribute is between **15 and 80**.

There is no attribute minimum for an occupation. Injuries and disadvantages never give extra points. After creation an attribute can grow slowly through play, to a natural ceiling of 100 (Chapter 11).

**Example.** STR 20, CON 25, DEX 50, INT 80, PER 70, WIL 60, PRE 45. The player reclaimed 10 from STR and 5 from CON, which made 155 points to spend: DEX +20, INT +50, PER +40, WIL +30 and PRE +15. Total 350, all within range. This is a clever, observant, physically weak character.

Choose attributes first. Everything you pick later depends on them, and changing an attribute afterwards means rechecking each skill and competency that relies on it.

## 12.4 Derived statistics
Work these out from your attributes after you finish allocating them. Use effective attributes and round down. Write down how you got each number, so you can recompute it if an attribute changes.

| Statistic | Formula | Use |
|---|---|---|
| Health max | floor((STR + CON) / 10), minimum 1 | Wounds you can take (Chapter 6) |
| Stamina max | floor((CON + WIL) / 2) | Spendable physical reserve |
| Resilience | floor((WIL + CON) / 2) | Pressure reference; not a pool you spend |
| Initiative | floor((DEX + PER) / 2) | Turn order (below) |
| Movement index | floor((STR + DEX + CON) / 3) | Walk distance per round is the larger of 1 and floor(index / 5) metres |
| Carrying reference | STR × 1.10231 lb, printed to the ounce and rounded down (the original definition is STR × 0.5 kg) | Load comparison; not a hard limit |
| Recovery index | floor((2 × CON + WIL) / 3) | Rest recovery (Chapter 6) |

Stamina and resilience can have the same value but they are different things. If an attribute later drops, the maxima drop with it, and a current value above the new maximum is lowered to it. A rise in a maximum never refills a pool.

**Initiative.** Initiative is rolled. When an encounter starts, every participant rolls one D20 and adds an **initiative modifier IM = floor((Initiative − 50) / 10)**. IM runs from −4 (Initiative 15 to 19) through 0 (50 to 59) to +3 (80). The highest total acts first, and the roll sets the line-up for play. Ties go to the higher Initiative, then the higher PER, then are simultaneous. The die is rolled once per encounter. The GM may skip the roll and use the Initiative statistic itself as the score for a faster scene. Chapter 5 gives the full procedure.

**Stress and conditions** start at zero, unless the table agrees on a history that explains otherwise.

## 12.5 Occupation
Choose an occupation from the occupation list. Occupations are backgrounds, not classes: there are fourteen families (Investigator, Law Enforcement, Military, Medical, Scientist, Technology Specialist, Engineer, Tradesperson, Outdoorsman, Agriculturalist, Emergency Responder, Criminal, Academic and Researcher, Civilian) and hundreds of specific occupations. You may pick any plausible occupation for your concept, and an occupation does not lock you out of any skill later.

An occupation grants:

- **Occupational skill points.** Five ordered skills receive bonus points (below).
- **Granted competencies.** The competencies listed in the occupation's profile, at their documented levels, free of the personal budget (12.7).
- **One professional advantage** (below).
- **A modest personal kit, one plausible contact, and an access record** (12.9).

An occupation does not give you employment, authority, a license, a weapon, a vehicle or access to restricted places. Credentials and your actual appointment are recorded separately. Having been a nurse does not mean you can walk into a hospital.

### Occupational skill points
Your total occupational budget is 100 points, spread across five distinct skills. In the Blackbox Protocol era:

| Slot | 1st | 2nd | 3rd | 4th | 5th |
|---|---:|---:|---:|---:|---:|
| Blackbox Protocol primary occupation (100) | +30 | +25 | +20 | +15 | +10 |

The skills are named in the occupation's profile, in order. Signal Lost and Dead Zone spread the same 100 points across more backgrounds:

| Era | Primary | Secondary backgrounds |
|---|---|---|
| Blackbox Protocol | 100 (30 / 25 / 20 / 15 / 10) | None |
| Signal Lost | 80 (25 / 20 / 15 / 10 / 10) | One of 20 (10 / 5 / 5) |
| Dead Zone | 60 (20 / 15 / 10 / 10 / 5) | Two of 20 each (10 / 5 / 5) |

A secondary background represents real history and grants skill points only. It does not grant credentials, a kit, an advantage or a contact. The same skill can receive occupational points from several slots, but the combined occupational bonus in one skill is at most **30**; spread any excess among other relevant skills in steps of five.

**Alternative skills.** If the profile's skill does not fit your version of the occupation, the GM may approve an **occupation-relevant alternative** that replaces exactly one of the five skills, at that slot's points. It is a swap, not an extra grant: the replaced skill gets nothing from that slot and the alternative gets exactly those points. Totals, distinct skills and the 30 cap still apply. Write down the slot, the replacement skill, why, and that the GM approved it. A skill listed in a profile as a suggested alternative still needs the GM's agreement.

**Custom, unemployed and student characters.** If no listed occupation fits, or the character is between jobs, a student or retired, work from actual prior experience with the GM. Use the same budget and distribution with the five skills that match what they did. No fictional credentials are required.

### Professional advantage
Pick **one** grounded advantage, with the GM's agreement: a **professional contact** (one named, willing person with defined access and limits), **institutional access** (a specific authorized facility or service while the institution exists), a **practiced workflow** (once per in-world day, halve the setup time for a routine task you know), **resource familiarity** (recognizing the ordinary supplies of your profession on sight), or a **mentor** (one named instructor). Advantages never guarantee success, never allow rerolls and never grant free gear. Write down the source, scope, conditions and expiry. Access can lapse; knowledge does not.

## 12.6 Skills
There are 30 general skills (Chapter 4). Each starts at **half of its governing attribute, rounded down**. Add your occupational points, then spend your **personal pool of 100 points**:

- **Maximum 20** personal points in any one skill (25 in one skill if you are 50 or over, 12.2).
- Whole points only.
- No skill may go above **85** at creation, from all sources together (base, occupational and personal).

If a skill would exceed 85, move the excess to another skill before you finish. There is no conversion of unspent personal points to anything else, so spend them all. Personal points represent hobbies, education, secondary work and anything outside the main occupation.

**Example.** PRE 40, Persuasion governed by PRE: base 20. A BP occupation puts +30 in Persuasion and the player adds 0: skill 50. A skill governed by PER 60 starts at 30; occupational +25 and personal +20 makes 75.

## 12.7 Competencies
A skill says how well you do something in general. A **competency** records demonstrated, practical ability in one defined application, for example General interviewing, Observation and note taking, or Open-source information research. The full list and the way they grow are in Chapter 11.

Each competency has a **complexity** c from 1 to 7 and a **level** L from 0 to 5. The level gives a modifier to checks inside the competency's scope:

| Level | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Modifier | +0 | +5 | +10 | +15 | +20 |

Level 1 counts as a real, foundational level, even though its modifier is +0. Only the highest applicable competency modifier counts on a check.

1. **Take what the occupation grants.** The profile's competencies come free, at the listed levels. A competency whose prerequisite you do not meet is dropped until history justifies it; the GM may approve equivalent prior learning.
2. **Spend your personal budget.** You get **10 points** in Blackbox Protocol (15 in Signal Lost, 20 in Dead Zone). Moving a competency from level O to level L costs **c × [M(L) − M(O)]**, where M(0) = 0 and M(L) = 2^(L−1) otherwise (1, 2, 4, 8, 16). Level IV and V choices need documented history and GM approval.
3. **Check the prerequisites.** Some competencies need others at certain levels, or access to training and equipment. Missing equipment does not erase a competency.
4. **Unspent competency points are lost.** Spend them at creation or not at all.

If the same competency appears more than once, keep the highest justified level. Do not add them.

**Example.** General interviewing is complexity 2. Raising Observation and note taking (c = 2) from level 2, which the occupation granted, to level 3 costs 2 × (4 − 2) = 4 points. Raising Open-source information research (c = 3) from 2 to 3 costs 3 × (4 − 2) = 6. Together that is the whole 10.

**Specializations.** There is no separate specialization track. A narrow specialty is simply a competency with a narrow scope, and its bonus is the level modifier in the table above, which is 5 × (level − 1) and only the highest applicable one counts. A narrow specialty never becomes a general skill.

**Development Record.** Add up each unique competency's value as 100 × c × (2^L − 1). The total is your **Competency Development Rating (CDR)**. You cannot spend it. It sets how many training slots you have as you advance (Chapter 11).

## 12.8 Languages [Proposed]
Record each language separately, with a rating from 0 to 5 for speaking and understanding, for reading, and for writing. A fluent speaker is not automatically literate. Your history sets your starting languages, with the GM's approval, and there is no extra budget. The ratings and what they allow are in F07B. Moving into a new era never grants a language.

## 12.9 Starting funds and gear
**Funds.** In the Blackbox Protocol era you begin with **$2,500 total**. You divide it between cash in hand and money in a bank account, however you like. It is one allowance, not $2,500 of each. The GM may change the amount for the campaign. Extra savings, property, vehicles and debts must come from your history with the GM's approval. Your occupation does not multiply your funds, and kit items are never turned into cash.

In Signal Lost you begin with **$1,500**; in Dead Zone, **100 BVU** (one BVU is one standard adult daily food ration). Starting kits are never deducted. A character who moves between eras gets no new grant; they keep what they actually have.

**Kit.** Your occupation provides a modest personal kit from the equipment catalogue: ordinary clothing, personal effects, and basic portable tools for your work. The resource tier decides how complete it is:

| Tier | What you start with |
|---|---|
| Constrained | An incomplete kit; leave out two items of the GM's choice |
| Ordinary | The occupation's full kit |
| Well-supported | The full kit plus the occupation's extra items, or authorized shared access, never unrestricted ownership |

Everyone also carries the era's basics. In the Blackbox Protocol era that is a smartphone, a flashlight and a water bottle.

**What a kit does not include.** No weapons are issued by an occupation, and no vehicle. Weapons and armor are available only where your occupation's authority really gives access (a police officer, a soldier, a security guard) and only with the GM's approval. Armor pieces stack up to a total rating of 3 (Chapter 5). Shared and employer equipment is recorded as borrowed or institutional, not as yours.

**Contact and access.** You start with one plausible contact and a record of any facilities you may use. Contacts do not guarantee help, and former-employer access lapses unless the campaign says otherwise.

**Load.** Add up the mass of what you carry, including containers, and compare it with your carrying reference (12.4). Up to the reference is normal.

## 12.10 Relationships, standing and Resolve
**People and groups.** Write down who matters to the character. A bond to a person or an organization can be recorded as an obligation or as faction standing. Standing is a number from −10 to +10 held by a group toward you, and it starts at **0** unless your history says otherwise.

**Resolve [Proposed, optional].** Blackbox Protocol has no luck or hero-point mechanic by default; when the stakes justify the risk, you Push (Chapter 2). A table can add the Resolve module (F28A). Each character holds 0 to 3 Resolve, refreshing to 2 at the start of each session, and spends it for a bounded bonus or to soften stress. Resolve is not bought at creation. If the table uses it, write your Resolve on the sheet.

## 12.11 Check and finish
Before play begins, go through the list in order. The GM, or the digital tool if you use one, reviews it with you.

1. The era and any campaign restrictions are written down.
2. Seven attributes, total 350, each 15 to 80, with the age trade (if any) recorded and within its band.
3. Derived statistics match the formulas.
4. Occupation chosen; skill slots total 100 (or 80 + 20, or 60 + 20 + 20); combined occupational bonus per skill at most 30; any alternative approved and recorded.
5. Personal skill points total 100, at most 20 per skill, no skill above 85.
6. Granted competencies recorded; personal competency points do not exceed the budget; prerequisites hold.
7. One advantage recorded with its scope.
8. Languages and identity notes recorded (optional).
9. Funds equal the campaign's starting amount, split between cash and bank.
10. Kit matches the resource tier; restricted gear has the GM's approval.
11. Faction standing is 0, stress is 0, and no injuries unless the table agreed a history.

An **error** (for example a total of 351) must be fixed before you play. A **warning** (for example a prerequisite that needs a documented history) needs a fix or the GM's written exception. A **note** only informs. Rework is allowed until play starts: if you change an attribute, recheck the skills and competencies that depend on it, and fix the ones that no longer qualify rather than leaving them. Once the first session begins, only the GM corrects a mistake, with a note on the record.

A finished character record carries: identity and history, the campaign and era, attributes, occupation and qualifications, skills, competencies, the advantage, derived statistics, funds and kit, any approved exceptions, and the ruleset version.

## 12.12 Worked example: Dana Reyes
Dana is the first of the pregenerated characters, a private investigator who used to examine insurance claims.

**Attributes.** STR 45, CON 50, DEX 45, INT 60, PER 60, WIL 50, PRE 40. They total 350, all between 15 and 80.

**Derived.** Health floor(95 / 10) = 9. Stamina floor(100 / 2) = 50. Resilience 50. Initiative floor(105 / 2) = 52, so IM = floor(2 / 10) = 0. Movement index floor(140 / 3) = 46, so Dana walks floor(46 / 5) = 9 m per round. Recovery floor(150 / 3) = 50. Carrying reference 49 lb 9 oz (45 × 1.10231 lb = 49.604 lb, rounded down to the ounce).

**Occupation.** Private Investigator (Investigator family). Occupational points: Persuasion +30, Search +25, Computing +20, Research +15, Forensics +10, which is 100.

**Personal pool.** Streetwise +20, Surveillance +20, Deception +15, Vehicle Operation +15, Communications +10, Endurance +10, Stealth +10. That is 100, and no skill gets more than 20.

**Resulting skills.** Persuasion 20 base + 30 = 50. Search 30 + 25 = 55. Computing 30 + 20 = 50. Research 30 + 15 = 45. Forensics 30 + 10 = 40. Streetwise 30 + 20 = 50. Surveillance 30 + 20 = 50. Deception 20 + 15 = 35. The rest follow the same arithmetic.

**Competencies.** General interviewing is granted at level 3 for free. Observation and note taking (c 2) is raised from 2 to 3 for 4 points, and Open-source information research (c 3) from 2 to 3 for 6. That is all 10 personal points. Dana's CDR is 100 × 2 × 7 + 100 × 2 × 7 + 100 × 3 × 7 = 4,900.

**Kit and funds.** Ordinary tier: smartphone, LED flashlight, water bottle, digital camera, voice recorder, notebook and forms, magnifier and UV light. The player splits $2,500 between cash and bank, and the GM confirms any obligations (Dana's rent and her unpaid client, for example) before play.

## 12.13 Faster ways to start
- **Pregenerated characters.** Ten ready-made characters follow the same rules and are valid at the table with no changes. Players may rename them, adjust their concept and fill in the funds and identity lines, but the numbers stay as printed.
- **Paper or digital.** The printed character sheet and BlackBox software follow the same steps and must produce the same character. Digital tools are optional and never give an advantage.
- **Later changes.** After play begins, characters change through advancement (Chapter 11), not by rebuilding. A new occupation in play never reapplies starting points.
- **If your character dies or retires.** The player creates a successor with the same budget, with up to 14 days of training before the first session; nothing carries over for free (F07A).

## Quick reference

| Step | What to record | The numbers |
|---|---|---|
| 1 Era and campaign | Era, tier, optional rules | Ask the GM |
| 2 Concept | Name, age, history, prompts | Prompts optional; age trade of up to 5 attribute points by band |
| 3 Attributes | STR CON DEX INT PER WIL PRE | Start 30, spend 140, reclaim up to 15 each, total 350, range 15–80 |
| 4 Derived | Seven statistics | Formulas in 12.4 |
| 5 Occupation | Five ordered skills, competencies, one advantage | BP 100: 30/25/20/15/10; combined cap 30 |
| 6 Personal skills | Anything else | 100, max 20 per skill, ceiling 85 |
| 7 Competencies | Granted plus personal | Budget 10; cost c × [M(L) − M(O)] |
| 8 Languages | Per language | Ratings 0–5, GM approval |
| 9 Funds and kit | Cash, bank, kit | $2,500 total; kit by tier |
| 10 Relationships | Standing, Resolve | Standing 0; Resolve optional |
| 11 Check | Review and sign off | Errors block play |
