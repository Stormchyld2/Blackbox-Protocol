# F20A — Agricultural production procedure (PROPOSED)

Status: **Proposed (P), not canonical.** Written under the creator's direction of 2026-12-07 (block B) to make agriculture executable. It answers decision D2 with the recommended option (a): one abstract yield per plot per season with a spoilage fraction. **Every number below is a proposed parameter awaiting creator approval**; none is researched real-world agronomy. F20 owns food units and stock accounting, F17 the physical stock, F21 and F22 production projects and facilities, F18 sales; this file adds only the production numbers they lack. It does not add real-world farming instructions.

## 1. Units
- **Ration unit** (F20): one person-day of food. A package is never silently a ration count; each conversion is stated.
- **Plot:** the area one worker can plant, tend and harvest with a garden hand-tool set (EQ-120).
- **Worker-day:** 8 active hours (the approved labor-day accounting unit).
- **Season:** one quarter of the campaign calendar year. A plot gives **one harvest per growing season**, and at most one growing season per year per plot in this procedure (no winter crop). Season boundaries follow the campaign date (F11, F24).

## 2. Crops
| Step | Worker-days per plot | Needs |
|---|---|---|
| Plant | 6 | seed (EQ-089 set covers 4 plots), garden hand tools (EQ-120), competency G-011 level 2 (or level 1 working under a level 2 lead) |
| Tend | 12 | water (hose EQ-121 or carried water), fencing where animals are present (EQ-122) |
| Harvest | 6 | tools as above |

Yield per completed plot: **120 ration units**, modified by the season's declared condition (poor ×0.5, normal ×1, good ×1.25), which comes from the regional world-state indicators (F24), not from a roll. No harvest before all 24 worker-days are done (F20). Unfinished work yields nothing and keeps spent inputs spent.

## 3. Storage and spoilage (per season in storage, recorded once as a loss)
| Class | Loss | Condition |
|---|---|---|
| Fresh, uncooled | 50% | none |
| Dry or cool store | 10% | dry store, vermin-proof container |
| Processed (dried, canned, preserved) | 2% | processing at 1 worker-day per 30 rations, competency G-003 or the processing recipe's own, kit EQ-127 or EQ-126 |

## 4. Livestock (abstract)
| Unit | Feed per day | Output per day | Competency |
|---|---|---|---|
| Poultry flock (6 birds) | 1 feed unit | 1 ration unit | G-018 |
| Dairy animal | 3 feed units | 4 ration units | G-019 |

A feed bag (EQ-124) is 30 feed units; a plot of forage gives 120 feed units. Care takes 0.25 worker-day per unit per day. An animal without feed produces nothing and, after 3 days, is lost (recorded once).

## 5. Economy
Labor and goods follow the approved BVU model; this file defines no price. A ration unit's Dead Zone BVU value has no anchor today (no food item is priced in the Dead Zone catalogue), and it must not be derived from dollars; the reference model reports the labor-parity value only as a check.

## 6. Eras
Core, Signal Lost and Dead Zone use the same procedure. Availability of seed, tools and containers follows the catalogue codes of the cited items for the era; where an input is Unavailable, the plot cannot start.

## 7. Open decisions for the creator
Approve or change the parameters (yield 120, 24 worker-days, loss fractions, livestock rates), the one-harvest-per-year simplification, and the anchor for a ration unit's Dead Zone BVU value.

**Balance finding from the reference model (`tools/integrity/agri_model.py`):** at these numbers a household of four with two workers needs 13 plots and uses 364 of its 365 available field and processing days, and a poor season leaves it short, so subsistence farming absorbs essentially all of the household's labor. That may be intended (farming is hard) but it leaves no room for other work. A yield of 160 per plot would need about 10 plots and about 294 worker-days. The model proves the procedure is executable and consistent; it does not prove it is fun or balanced, which needs table playtesting.
