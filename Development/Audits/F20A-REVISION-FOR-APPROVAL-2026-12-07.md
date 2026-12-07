# F20A revision for approval (2026-12-07)

Status: PROPOSED. Nothing here is approved. F20A stays classified Proposed until the creator approves it explicitly.
Companion files: Rules/World-Systems/F20A-Agricultural-Production-Procedure.md, tools/integrity/agri_model.py (run `python3 -I tools/integrity/agri_model.py`).

## Why the first draft was withdrawn
The first draft assumed work on 364 of 365 days and treated every calendar day as a worker-day. That makes labor appear unlimited and survival trivial. This revision separates worker-days from calendar days and states every annual labor assumption.

## Labor assumptions (worker-days, not calendar days)
- Usable days per worker-year = 6/7 x 0.85 x 365 = 266 (ASSUMPTION: one rest day in seven; 15% lost to weather, illness, travel).
- Household share 40% of usable days (ASSUMPTION: cooking, water, fuel, childcare, repair), leaving 160 productive days per worker-year, about 39.8 field-days per worker per quarter.
- 60 maintenance worker-days per household per year (ASSUMPTION). A draft animal serves 8 cultivated acres and costs 0.25 worker-day per day of care (ASSUMPTION).

## Parameters
| Parameter | Value | Basis |
|---|---|---|
| Ration | 2,000 kcal | ASSUMPTION |
| Net rations per acre (grain / potatoes / beans) | 547 / 756 / 482 | computed from yields, kcal densities (ASSUMPTION), seed fractions (ASSUMPTION), losses (ASSUMPTION; SOURCE FAO W1544E05 for ~5% traditional storage loss) |
| Field-days per acre by hand (grain / potatoes / beans) | 7.0 / 23.8 / 14.8 | SOURCE USDA SB 346 man-hours (wheat 56 h; 1910-14 potato 76 h and beans 47.2 h, scaled x2.5 to hand power as ASSUMPTION) at an 8-hour day |
| Labor multiplier: human / animal / machine | 1.00 / 0.65 / 0.33 | SOURCE USDA SB 346 (wheat 56 / 35 / 18.2 hours) |
| Conditions: favorable / normal / unfavorable / failure | 1.25 / 1.00 / 0.60 / 0.20 | ASSUMPTION |
| Diet mix grain / potatoes / beans | 60 / 20 / 20 | ASSUMPTION |
| Holding factor (fallow, boundaries) | 1.5 holding acres per cultivated acre | ASSUMPTION |
| About 1 acre per person order of magnitude | corroborated | SOURCE Resilience.org |

## Scenario results
| Scenario | Cultivated acres | Production vs need (rations/yr) | Spare worker-days/yr |
|---|---|---|---|
| S1 individual subsistence | 0.65 | 365 vs 365 | 92 |
| S2 household of four (20% margin) | 3.11 | 1,752 vs 1,460 | 224 |
| S3 cooperative, 5 households, 20 people, 2 draft animals | 15.56 | 8,760 vs 7,300 | 999 |
| S4 commercial settlement farm, 12 workers, 30 people, 8 animals | 58.4 | 32,850 vs 10,950 (surplus 21,900 marketable) | 396 |
| S5 poor harvest (S2, all unfavorable) | 3.11 | balance -409 rations; potato-only failure +12 | n/a |
| S6 recovery | n/a | CORRECTED in F20A-ASSUMPTION-TABLE-2026-12-07.md: shortfall 409 is unmet need, not debt; with a 10% carry loss, one normal year stores 263, two normal years cover a repeat poor year, and a repeat after one normal year is short 146 (the earlier 1.4 years and -117 used a debt model without carry loss) | n/a |

## Mechanical consequences
- Crop field labor is only 5-11% of productive time for subsistence households (22% commercial). Land, seed, tools, weather risk and storage are the binding limits, not field hours. This matches the historical record that survival farming is risky rather than labor-impossible.
- Survival is not trivial: a household with a 20% margin cannot absorb two consecutive poor years.
- Animals matter mostly for scale (S3, S4), not for the individual or household.
- Dairy is not calorie-positive: 2 forage acres yield about 780 rations a year but give up about 1,094 grain rations; it is a variety and trade good, not a staple.
- Spare days, not field days, are the resource other essentials compete for (see F22 labor).

## What was and was not retrieved
Retrieved and used: USDA SB 346 (ageconsearch.umn.edu/bitstream/153771/2/sb346.pdf), HSUS Da.ESS.04, NBER c1577 (Parker-Klein), FAO W1544E05, Resilience.org. Not retrieved this session and therefore tagged ASSUMPTION: kcal densities, seed fractions, fallow factor, condition multipliers, household share, ration definition, diet mix, animal parameters. The 1910-14 USDA figures describe early-mechanized U.S. farming, applied here to a low-mechanization setting by scaling; Dead Zone soil, climate and seed stock are not documented in the rules and are not invented.

## Decisions needed
1. Approve or amend the parameters marked ASSUMPTION (especially condition multipliers, household share, holding factor).
2. Ration definition (2,000 kcal) and the ration BVU anchor remain open; no BVU is derived here.
3. Whether F20A may then be promoted from Proposed.
