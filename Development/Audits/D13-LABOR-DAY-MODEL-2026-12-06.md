# D13 — Dead Zone labor-day valuation model (2026-12-06)

**Status.** The five rates, the competency-level mapping, the eight-active-hour accounting unit, fractional-hour valuation and final engagement-level rounding are **creator-approved (rates 2026-12-06; mapping, unit and rounding 2026-12-07)**. Every number is derived by `tools/integrity/bvu_labor.py` and pinned by `tests/canonical-integrity-bvu-labor.test.mjs`. **Dead Zone only.** Signal Lost and Blackbox Protocol labor stays in their dollar economies (F18); no BVU appears there. No rate has been changed or silently rebalanced.

## 1. Rates (labor only, BVU per labor day)

| Competency level of the work | Tier | BVU per day | BVU per hour (exact) |
|---|---|---:|---:|
| I (fundamentals) | Unskilled labor | 2.00 | 0.25 |
| II (basic practical) | General experienced labor | 3.00 | 0.375 |
| III (independent) | Skilled trade | 5.00 | 0.625 |
| IV (advanced) | Advanced technical | 8.00 | 1 |
| V (mastery) | Specialist professional | 12.00 | 1.5 |

**Level mapping (approved 2026-12-07).** The tier follows the canonical competency level (I–V, DESIGN-NOTES Competencies) of the lead competency the work actually requires, not the worker's job title or highest qualification: a skilled trade worker doing carrying is paid as unskilled for that work. The 50 Core recipes in `CRAFTING-RECIPES-CORE.json` require levels I and II only, so they price at the first two tiers.

## 2. Reconciliation with time and work procedures

- **One labor day = 8 labor hours of active work** (approved 2026-12-07 as the accounting unit): the accounting unit of F21 recipes (labor minutes and labor hours). It is a valuation unit, **not an entitlement**: F11 section 6 says available active time is the interval minus sleep, duties, travel, recovery and other exclusive commitments, with no universal daily allowance, and an actor cannot allocate overlapping exclusive work.
- **Fractional and hourly valuation.** Value = rate × hours ÷ 8 at full precision (0.25, 0.375, 0.625, 1, 1.5 BVU per hour). Part-hours are allowed; nothing is rounded until the final transaction.
- **One engagement, one transaction.** Pay for one engagement (a job, a day, a week) is summed at full precision and rounded once at the quarter-BVU, half up (D4/D13). Paying hour by hour would round each hour separately and inflate pay (general experienced: 4.00 BVU for eight single-hour payments against 3.00 for the day), so it is not the procedure.
- **No double counting.** Labor is never added to the price of a finished catalogue item (the ladder already prices finished goods). Labor-only value covers services and the labor of a project; **materials, consumables, equipment use, facility use and transport are separate charges**. Concurrent workers are paid for their own hours; F11 counts the elapsed clock as the union of concurrent intervals, not the sum, and payment follows each worker's own exclusive hours.
- **Labor is not a market-multiplier good.** The D4 market multipliers (Surplus to Critical Shortage) apply to goods. A settlement's demand for labor is expressed by the GM adjusting the baseline for that settlement; the baselines are starting points, consistent with the F18 employment record and with DESIGN-NOTES, which says rates are illustrative and adjustable.

## 3. Connection to services

Employment and wages; crafting and manufacturing (labor hours from the recipe times the rate for the required level, plus materials separately); repairs; agriculture and livestock; construction (F22); property and facilities (F22A); medical care; transportation; other services. In every case the service price is labor value plus separate materials, equipment, facility and transport charges, and recipe or project data states the labor hours and required level. Agricultural, construction and facility labor-hour data are not yet in canon (Dead Zone recipes are unauthored), so those links are structural now and numeric later.

## 4. Validation (arithmetic against the approved ladder; no rate changed)

Days of labor to afford a ladder item (one labor-day rate; see `--validate` for the full table):

| Item (BVU) | Unskilled | General | Skilled trade | Advanced | Specialist |
|---|---:|---:|---:|---:|---:|
| Claw hammer (5.00) | 2.5 | 1.7 | 1.0 | 0.6 | 0.4 |
| First aid kit (8.00) | 4.0 | 2.7 | 1.6 | 1.0 | 0.7 |
| Handgun (62.50) | 31.2 | 20.8 | 12.5 | 7.8 | 5.2 |
| Hunting long gun (100.00) | 50.0 | 33.3 | 20.0 | 12.5 | 8.3 |
| Riding horse and tack (125.00) | 62.5 | 41.7 | 25.0 | 15.6 | 10.4 |

- **Subsistence.** One ration is 1 BVU (the staple anchor), so an unskilled day buys two rations, general three, skilled trade five. A worker with one dependent at unskilled pay has no surplus for anything else.
- **Starting funds.** 100 BVU equals 50 unskilled, 33.3 general, 20 skilled-trade labor days.
- **Merchant capacity.** An independent operator's 40 BVU weekly capacity equals about 20 unskilled or 8 skilled-trade labor days; chain branch 120 equals 24 skilled-trade days. One skilled worker's six-day week is 30.00 BVU.

**Contradictions and balance concerns (reported; rates unchanged).**
1. Equipment is cheap relative to labor: a skilled trade worker affords a handgun in 12.5 days and a long gun in 20. For a scarcity setting this means availability, merchant refusal and capacity, not price, are the real limiters.
2. A single skilled worker's weekly wage (30.00) almost fills an independent merchant's weekly capacity (40.00); markets in small settlements will saturate quickly if workers sell produce in addition to their wages. This is plausible for a small market but not tested.
3. Unskilled labor has almost no surplus above subsistence, while the 100 BVU starting funds equal fifty days of such work: starting funds may be generous relative to earning power. K = 4 was approved as a baseline, not as proof of balance, so this is recorded for the F36 calibration.
4. **Not validated:** agricultural output, livestock yield, and production costs (no Dead Zone yields or recipes exist in canon). These check against this model only after the agriculture and crafting blocks.
5. Dead Zone monthly finances: F18's monthly pay-less-lifestyle step is dollar-based and has no Dead Zone BVU equivalent yet; this is an open item for the agriculture/property block, not a creator decision.

## 5. Recorded for the appropriate reconciliation block (2026-12-07)

Economic validation continues against agriculture, livestock, manufacturing, repairs, construction, settlement demand, merchant purchasing capacity and subsistence. **Unresolved, not decided here:** Dead Zone monthly finances and living-expense procedures (no monthly BVU step, yields or recipes exist in canon); they belong to the agriculture, property and economy reconciliation blocks. Rates are not to be rebalanced silently; any change goes through a creator decision.
