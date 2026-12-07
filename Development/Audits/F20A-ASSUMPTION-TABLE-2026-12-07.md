# F20A consolidated assumption table (2026-12-07)

Status: reference parameters APPROVED by the author on 2026-12-07 (21:57Z) as adjustable defaults; the 20% margin is a planning assumption. Conversions, shortage handling and livestock are in F20A sections 5a, 5b, 6 and remain Proposed. Every figure here is reproducible with `python3 -I tools/integrity/agri_model.py --full`. Sensitivity is for the household-of-four scenario (two workers, 20% margin) with one parameter moved at a time.

## 1. Gross production versus usable rations (per cultivated acre, normal year)
| Crop | Gross rations | Seed kept | Processing loss | Storage and spoilage loss | Usable rations | Usable share of gross |
|---|---:|---:|---:|---:|---:|---:|
| Grain | 675 | 68 | 30 | 30 | 547 | 81% |
| Potatoes | 1,046 | 157 | 0 | 133 | 756 | 72% |
| Beans | 552 | 44 | 10 | 15 | 482 | 87% |

Gross = yield in lb x kcal per lb / 2,000. Seed is retained first; processing (threshing, winnowing, grinding, cleaning) and storage or spoilage losses apply to what remains. The earlier single "loss" figure (10%, 15%, 5%) is unchanged in total and is now split in two so each can be approved separately.

## 2. Parameter table
| Parameter | Proposed value | Basis | Justification | Sensitivity (household of four) | Gameplay implication |
|---|---|---|---|---|---|
| Ration | 2,000 kcal | ASSUMPTION | One person-day of food under F20 | 1,800 gives 2.80 acres; 2,400 gives 3.74. Poor-year shortfall unchanged | Sets land needed; does not change relative risk |
| Grain yield | 900 lb/acre | SOURCE USDA SB 346 (15 bu wheat) | Hand-era yields | -20% gives 3.59 acres; +20% gives 2.79 | Land, not labor, is the limit |
| Field labor by hand | 56 / 190 / 118 h per acre (grain / potatoes / beans) | SOURCE grain; ASSUMPTION potatoes and beans scaled x2.5 | USDA man-hours, hand scaling | Field labor is only 5-11% of productive time, so changes move spare days by a few days | Labor is rarely the binding limit |
| Labor multiplier human / animal / machine | 1.00 / 0.65 / 0.33 | SOURCE USDA SB 346 | Wheat hours 56 / 35 / 18.2 | Animal 0.95 almost removes the benefit (mutation M84) | Animals matter for scale |
| Usable days | 266 per worker-year (6/7 x 0.85 x 365) | ASSUMPTION | Rest day plus weather, illness and travel | Moving it shifts spare days only | Worker-days are not calendar days |
| Household share | 40% | ASSUMPTION | Cooking, water, fuel, childcare, repair | 30% gives 277 spare days; 50% gives 171 | Controls spare time for other essentials |
| Seed fraction | 10% / 15% / 8% | ASSUMPTION | Seed for next planting | Included in usable share above | Seed is a real constraint |
| Processing loss | 5% / 0% / 2% | ASSUMPTION | Hand threshing and grinding | Loss x0.5 gives 2.96 acres; x1.5 gives 3.29 | Small |
| Storage and spoilage loss | 5% / 15% / 3% | ASSUMPTION (FAO W1544E05: about 5% traditional storage) | Potatoes keep worst | Same as above | Favors grain and beans for stores |
| Condition multipliers | 1.25 / 1.00 / 0.60 / 0.20 | ASSUMPTION | Favorable, normal, unfavorable, failure | **Most sensitive parameter.** Unfavorable 0.45: poor-year shortfall 672 and NNPP shortfall 845. 0.75: shortfall 146 and NNPP shortfall 0 | Decides whether poor years hurt or are survivable |
| Diet mix | 60 / 20 / 20 | ASSUMPTION | Balanced starch, tuber, legume | Not varied | Spreads crop risk |
| Holding factor | 1.5 holding acres per cultivated acre | ASSUMPTION | Fallow, paths, boundaries | No effect on balance; changes land claimed (4.67 acres) | Land claims and ownership |
| Maintenance | 60 worker-days per household-year | ASSUMPTION | Building, fence, tool repair | Within 224 spare days | Competes with other projects |
| Draft animal | 8 cultivated acres per animal; 0.25 worker-day per day of care | ASSUMPTION | Plow-team scale | Only used for cooperatives and farms | Gives scale, adds care labor |
| Carry loss | 10% of stored surplus per year | ASSUMPTION | Pests, spillage, spoilage beyond first year | 5% gives NNPP shortfall 284; 20% gives 400 | Stores cannot grow without limit |
| Surplus margin | 20% above need | Scenario design choice | Lets a normal year build a store | Not varied | Household can survive one poor year but not two |

## 3. Consecutive-year verification
Rule used: the store cannot go negative. A year's unmet need is a recorded shortfall in rations, not a debt to repay. The store loses 10% per year. Household of four needs 1,460 rations per year.
| Sequence | Years shortfall (rations) | Store after each year | Total shortfall |
|---|---|---|---:|
| NNNN | 0, 0, 0, 0 | 263, 499, 712, 904 | 0 |
| PNNN (poor then recovery) | 409, 0, 0, 0 | 0, 263, 499, 712 | 409 |
| NNPP | 0, 0, 0, 328 | 263, 499, 81, 0 | 328 |
| NPNP | 0, 146, 0, 146 | 263, 0, 263, 0 | 292 |
| NNNPP | 0, 0, 0, 0, 136 | 263, 499, 712, 273, 0 | 136 |
| PP | 409, 409 | 0, 0 | 818 |
| UUU (three unfavorable) | 409 each | 0 | 1,227 |
| FNNN (potato failure only) | 0 | 11, 273, 508, 720 | 0 |
Results. One poor year leaves 409 of 1,460 rations (28%) unmet and a normal year does not repay it. A one-year store of 263 covers 64% of a repeat poor year (short 146). Two normal years rebuild a store of 499, enough to cover a repeat poor year. Two poor years in a row leave 818 unmet. A potato failure alone is absorbed. This corrects the earlier figures of 1.4 years and -117, which treated the shortfall as debt and ignored carry loss.

## 4. Mechanical consequences for approval
1. A household on a 20% margin survives one poor year at reduced rations but needs about two good years to be safe again.
2. The unfavorable multiplier (0.60) is the decision that matters most. Approving 0.60 means poor years hurt; 0.75 makes them mild; 0.45 makes two poor years severe.
3. Land and weather, not labor, limit subsistence farmers. Labor becomes limiting only for larger farms.
4. No hunger consequence is defined here; shortfall maps onto the F20 deprivation tracking.

## 5. Not decided here
The ration BVU anchor (1 BVU = a standard adult daily food ration) is approved and retained. Conversions and the F20 shortage link are in F20A 5a and 5b (Proposed); see `tools/integrity/agri_reconcile.py`.
