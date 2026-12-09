# F18A — Lifestyle and Income Calibration

Fictional tabletop reference. Companion to F18 (economics and trade), DESIGN-NOTES 7.2 and GM-10. **Status: approved by Jason 2026-11-30 (Block 2 ruling 4, as drafted); numbers still need playtest. Originally Proposed.** The approved method (monthly take-home pay minus one lifestyle cost minus significant debt payments) had no dollar figures. This file gives one monthly reference cost for each of the five lifestyle labels and a ladder of approximate 2026 US net monthly pay, so a GM and the sheet's money fields can be filled in. It adds no new mechanic, no tax, household or credit mini-game, and no itemized bills.

**Marking.** *(P)* is a new number. Figures are rounded, illustrative 2026 US single-adult levels after tax, not a statistical survey, and the GM adjusts them for a costly or cheap place or a different campaign year (DESIGN-NOTES 7.2). Section 5 lists the judgment calls.

## 0. Simple monthly model (Block 1 simplification, author direction 2026-12-09)
This section is the default Core procedure and overrides any reading below that asks for itemized or recurring bookkeeping. It adds no number: every figure is in sections 1 and 2.

1. **Income.** The character's monthly income is the net figure for their occupation and experience from the ladder in section 2 (or a documented source, section 2 last paragraph). Existing values only.
2. **One flat expense.** The **player chooses an affordable lifestyle** from section 1 (one whose reference cost does not exceed the character's monthly income), guided by the occupation, the background and the starting location; the GM may veto a choice the background contradicts. Nothing is chosen automatically. The chosen lifestyle's reference cost is the flat monthly expense. It covers housing, utilities, food, insurance, basic transport and routine necessities; none of these is itemized or charged again.
3. **One subtraction.** **Monthly discretionary income = monthly income − flat monthly expense** (− any scheduled debt payment the character carries, counted once, F18B). Work it out **once at creation** and **again only when the occupation, income, lifestyle or a scheduled debt materially changes**. Write the one number on the sheet.
4. **Each month.** Add the discretionary income to available funds. Unspent money accumulates. Nothing else is deducted for routine living; no bills, rent, utility or food tracking.
5. **Starting housing.** Housing is assigned at creation from the starting location, the character's history and their lifestyle, as the comparable accommodation in the "What it looks like" column of section 1. It needs no purchase and no routine accounting. It may be owned, rented, financed or otherwise occupied as the background says, but that arrangement is never accounted for month to month, and **assigned housing is not a freely saleable asset** (it cannot be sold for cash unless a campaign event or the GM makes it one). Buying, financing or selling other property stays an ordinary voluntary purchase (F18B, F22A).
6. **Worked check (typical choices).** Patrol officer at $3,800 choosing Modest ($2,600): discretionary $1,200 (with a $300 car loan, $900). Detective at $5,500 choosing Comfortable ($4,200): $1,300. Gig driver at $2,400 choosing Poverty ($1,400): $1,000. Surgeon at $9,500 choosing Affluent ($7,500): $2,000. A character may choose a cheaper lifestyle than the income allows and keep more each month.

Sections 1 to 3 below are the reference behind this model and the optional detail; a table that wants more detail may use them, but nothing here makes the detail mandatory. Housing rent, utilities and the F22G reference rent are not extra expenses for a Core character.

## 1. Monthly lifestyle reference cost

One lifestyle covers rent or mortgage, utilities, phone, ordinary food, local transport, routine clothing and small purchases. Anything bigger is a separate, exceptional purchase (F18). **Housing (RF-99, author direction 2026-12-09):** ordinary housing, rent and utilities are inside the lifestyle, so an ordinary residential lease is recorded without a second rent charge and F22G reference rent is not an extra lifestyle expense; only an exceptional housing obligation that explicit existing authority records and the lifestyle does not include is charged, once (F22A, F22G 14). No housing percentage is defined.

| Lifestyle | Monthly reference cost *(P)* | What it looks like | Means tier it matches |
|---|---:|---|---|
| **Poverty** | **$1,400** | Shared or substandard housing, little margin, one setback is a crisis | 1–2 |
| **Modest** | **$2,600** | Own small rental, careful budgeting, an old car or transit | 2–3 |
| **Comfortable** | **$4,200** | Decent housing, a reliable car, some savings and leisure | 3 |
| **Affluent** | **$7,500** | Good housing, newer vehicles, travel, regular savings | 4 |
| **Wealthy** | **$15,000** | Large home, staff or services, significant investments | 5 |

The five-step ladder roughly doubles from Poverty to Affluent. A character may live below or above what their pay supports; the difference is the monthly remainder.

## 2. Net monthly income ladder

Use the row that matches the occupation, experience and place, not the occupation title alone. **Net** means take-home pay.

| Band | Net monthly income *(P)* | Typical fit |
|---|---:|---|
| **Entry** | $2,200 – $3,000 | Apprentice, trainee, junior staff, part-time or gig work |
| **Skilled** | $3,000 – $4,500 | Tradesperson, technician, nurse, patrol officer, teacher, early-career professional |
| **Experienced** | $4,500 – $7,000 | Senior technician, detective, engineer, manager, established professional |
| **Senior** | $7,000 – $11,000 | Specialist, physician, senior executive, partner, successful owner-operator |
| **Top** | $11,000 and up | Executive, owner of a significant business, high-earning specialist |

Pensions, benefits, rental income and other documented sources replace wages. Income stops or changes when its source does (F18). A character with no income can still live: they spend savings and the lifestyle falls one step when the money runs short, by the GM's judgment.

## 3. The monthly line

Net monthly income − lifestyle cost − significant debt payments = **monthly remainder.** A positive remainder is saved to the bank balance; a negative one draws it down.

| Example | Income | Lifestyle | Debt | Remainder |
|---|---:|---|---:|---:|
| Patrol officer, Skilled | $3,800 | Modest $2,600 | $300 car loan | **+$900** |
| Junior analyst, Entry | $2,700 | Modest $2,600 | $200 student loan | **−$100** |
| Detective, Experienced | $5,500 | Comfortable $4,200 | $0 | **+$1,300** |
| Gig driver, Entry | $2,400 | Poverty $1,400 | $0 | **+$1,000** |
| Surgeon, Senior | $9,500 | Affluent $7,500 | $1,200 mortgage extra | **+$800** |

*The surgeon's "$1,200 mortgage extra" is an illustrative scheduled debt payment above the lifestyle (counted once as significant debt, below). It is not a rule: F18B has no real-property category and no mortgage origination terms (RF-95), and nothing here adds any.*

**Starting funds.** Every character starts with $2,500 total (F18), which is about one Modest month. A character who spends more than their income for a few months is in trouble by arithmetic, with no hardship track needed (DESIGN-NOTES 7.2).

## 4. Other eras and Means

- **Signal Lost and Dead Zone.** There is no automatic grant and no fixed lifestyle cost. For Signal Lost the daily reference wage table of F22G 9a applies in nominal dollars (the GM's recorded wage overrides it), and prices use the market states and price factors in [F18C](../../Rules/World-Systems/F18C-Signal-Lost-Market-Procedure.md) on a local reference (dollars only); run Dead Zone on barter and local accounting with the days-of-food comparison in DESIGN-NOTES 7.2. Characters begin with assigned housing or shelter and no routine household expense tracking (Block 2, F22G 16).
- **Means.** A table using Means (0 to 6) does not use the dollar ladder. If it must convert, use the matching column in section 1.
- **Other places and years.** Multiply the lifestyle costs and the income ladder by one local factor the GM sets once for the campaign. Do not apply it item by item.

## 5. Judgment-call register

1. Lifestyle costs $1,400, $2,600, $4,200, $7,500 and $15,000 per month.
2. Net income bands: Entry, Skilled, Experienced, Senior and Top, with their dollar ranges.
3. Income below lifestyle drops the lifestyle one step by GM judgment when savings run out.
4. A single campaign-wide local factor for other places and years.

## 6. Acceptance

`tests/block2-calibration-reference.test.mjs` checks the remainder examples, that the lifestyle ladder is strictly increasing, and that $2,500 is one Modest month or less. Not playtested. F36 must test whether a Standard table finds the five costs plausible and whether Poverty to Comfortable gaps feel right to players who know their own budgets.

## Purchase financing integration
See F18B. Scheduled financing is included once in significant debt payments, not in lifestyle cost a second time. For example a $24,000 vehicle at the proposed 10% down/10% flat charge/48-month terms costs $495 monthly; $4,000 net less $2,600 Modest lifestyle and $495 debt leaves $905. Existing income/lifestyle calibration unchanged.

## Reconciled monthly processing
F18 Unified financial procedure supersedes any interpretation of “remainder is saved to the bank” as a separate posting: credit actual income once, debit paid expenses once, and display the planned remainder. **Under the simple model of section 0 the monthly posting is only the one discretionary amount.** A negative remainder draws down available bank funds only to the extent actual obligations are paid; no overdraft. Cash use requires explicit documented payment. Direct deposit, financing and lifestyle share a single cycle.
