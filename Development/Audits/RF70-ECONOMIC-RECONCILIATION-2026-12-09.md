# RF-70 economic reconciliation (2026-12-09)

Status: investigation and decision matrix, not canon. Authorized by the author on 2026-12-09. **No wage, yield, food price, tenant share, land value, labor figure or construction cost was changed.** RF-70 was **blocking** when this analysis was written; the author approved Option A on 2026-12-09 (see the addendum) and RF-70 is closed as an accepted design decision. Tool: `tools/integrity/return_reconcile.py`. Sources: F20A, F20B, F20D 11 to 16, F22G 5, the approved wage scale, the DZ catalogue values of hand tools, the F20A condition multipliers.

## 1. The comparison, reconstructed
One cultivated acre of the 60/20/20 ration mix (normal year, human-powered): gross 701.6 rations, less seed kept back and processing and storage loss 138.7 (already netted), net 562.9 rations, for 11.30 field-days. That is **49.8 net rations a field-day**, **24.9 times** the level 1 wage of 2 BVU for an owner and **18.7 times** for a tenant who keeps 75% (the landlord's 25% is 6.2 times). Both sides are one day, so the periods match; the earlier 14.5 times compared 159.6 field-days of output with 266 paid days and is superseded and not used. The unit is physical food per day against a money-like wage at the 1 BVU ration anchor; it is not an income comparison.

## 2. Ten separations (per acre and for the reference household farm)
1 gross 701.6 rations an acre. 2 household food 1,460 rations a year (four persons). 3 marketable surplus: **none** at need-sized acreage (2.59 acres), and the Dead Zone has no procedure that sells a surplus, so realized money income is not computable. 4 landlord obligation: 25% of net in kind (140.7 rations an acre). 5 operating costs: only seed and losses exist in canon (netted); no purchased input, repair or fuel cost exists; the 60 household maintenance days are not priced. 6 land: the only valuation is the 25% share (F22G use value 144 BVU an acre). 7 tools and capital: hand tools EQ-120, EQ-121 and EQ-122 are 8, 8 and 20 BVU (36 BVU one time); **no service life, depreciation or interest rule exists**. 8 labor: 11.30 days an acre, 22.6 BVU at level 1, 56.5 at level 3; the farm household needs 29.3 field-days, 18.4% of one worker's 159.6 productive days. 9 risk: condition multipliers exist (1.25, 1.00, 0.60, 0.20) but no frequency, so no expected return exists. 10 net return: the net rations above, before any charge the canon does not price.

## 3. Explanations tested with canonical data
| Explanation | Owner (times the wage) | Tenant | Status |
|---|---:|---:|---|
| X1 reproduced comparison (net rations per field-day over the level 1 wage) | 24.9 | 18.7 | verified: the baseline; equal days, net of seed and losses |
| X2 gross output compared with a wage | 31.0 |  | verified: not the cause (net is already used): gross would make the ratio larger |
| X3 landlord and tenant obligation | 24.9 | 18.7 | verified: owner and tenant differ by the 25% share only: the share does not change the disparity (the owner is 24.9, the tenant 18.7) |
| X4 tools charged in full every year (worst case, no service life rule) | 24.3 |  | verified bound: cannot explain: 36.00 BVU of hand tools against 1,460 rations a year |
| X5 the 60 household maintenance days charged to farming | 8.2 |  | hypothesis (F20A does not say they are farm labor): building, fence and tool repair and trade trips; reduces the ratio to about a third |
| X6 unfavorable year (x0.60) | 14.9 | 11.2 | verified: stays far above the wage: risk is declared, not rolled; no frequency exists |
| X7 failure year (x0.20) | 5.0 | 3.7 | verified: still above the wage: the lowest condition multiplier |
| X8 yield multiplier at which the owner equals the wage | 1.0 |  | verified arithmetic: x0.040: far below the lowest approved multiplier (0.20) |
| X9 output valued at the catalogue grain price (1.3333 BVU a ration) | 33.2 | 24.9 | verified: direction opposite: valuing food at its retail price enlarges the ratio |
| X10 level 3 farm labor (5 BVU a day) | 10.0 | 7.5 | sensitivity: approved wage scale; competencies do not change field labor (RF-90) |
| X11 labor omitted from F20A (processing, hauling, storage, marketing): multiple of field-days that would equalize | 1.0 |  | verified arithmetic; the amount is a gap: field labor would have to be 24.9 times larger (281.4 days an acre) for parity |
| X12 household production spread over several workers | 24.9 | 18.7 | verified: not a cause: output per field-day does not depend on the number of workers |
| X13 land contribution (landlord share, the canonical valuation of land) |  |  | verified: 140.7 rations an acre, 12.4 rations per field-day = 6.2 times the wage; the share needed for land alone to absorb the gap is 96.0% |

**Verified:** the ratio is reproduced; it is not a period mismatch, not gross-for-net, not the landlord share (it only moves owner to tenant), not household distribution, not explained by canonical tool or seed and loss costs (at most about 2.5%), not removed by any approved condition multiplier (even a failure year leaves 5.0 and 3.7 times; parity needs a yield of x0.040). **Hypotheses, not verified:** the 60 maintenance days attributed to farming (8.2 times, not stated by F20A to be farm labor); labor omitted from F20A (processing, hauling, storage, marketing), which would have to be 24.9 times larger (281.4 days an acre) to equalize.

## 4. Root cause
The two approved anchors (1 BVU is a ration; a level 1 day is 2 BVU) with the F20A labor figures imply that direct field labor is 0.040 BVU of a ration's 1 BVU anchor value (96.0% is something else) at level 1, 0.100 at level 3. Land, tools, seed, risk, processing, storage and distribution would have to carry the remainder, and the canon prices only land (25%) and seed and losses. F20A itself says the binding limits are land, seed, tools, weather risk and storage, not labor (F20A 8), and DR-26 confirmed that the Dead Zone is a subsistence and mixed economy in which a wage alone is not assumed to support a household. So the disparity is the arithmetic product of the anchors and the labor figures. **Whether it is a defect or the intended result of a land-scarce economy (a wage laborer cannot become a farmer without land access, which the GM controls, default zero) is an author decision**; the tests cannot decide it.

## 5. Decision matrix
Household subsistence in every option is read from F20D 14: a paid-only household is short 1,071 to 1,310 rations a year at the current wage; a farm household of four needs 29.3 field-days (18.4% of one worker's productive days).

| Option | Interpretation | What changes | Worked example | Owner / tenant | Subsistence effect | Dependencies and risks |
|---|---|---|---|---|---|---|
| **A. Preserve all values; record the interpretation (recommended)** | Land access, seed, tools and risk gate farming; wage labor is the supplement; 24.9 and 18.7 are physical output per day, not wage equivalents | Text only: F20B and F20A state that the ratio is not an income comparison and that hired farm labor is paid under existing wage and F23A provision rules | none | 24.9 / 18.7 | none | No cascade; leaves hired-farm-labor pay far below its output (a hand produces 49.8 rations a day for 2 BVU), which matters only if the GM creates farm jobs; RF-70 would close as accepted design intent only if you approve |
| **B. Add indirect farm labor (processing, hauling, storage, marketing, repair) to F20A** | The direct field figure understates total labor | A new labor figure per acre or per ration (needs a source; none exists in canon) | x2 gives 22.6 days an acre | 12.4 / 9.3 at x2; 6.2 / 4.7 at x4; 2.5 / 1.9 at x10 | household field days double or more; less spare time; the seasonal cap halves | F20A 2 and 8, F20D 11 to 16 and every RF-86 scenario, acreage limits; a sourced figure is required, not a target ratio |
| **C. Raise the level 1 wage** | The wage understates labor | Level 1 wage (all wages scale) | 5 BVU: 10.0 / 7.5; 10 BVU: 5.0 / 3.7 | see the second table below | at 10 BVU a paid year buys 82% of four persons' grain | Re-opens DR-04, DR-11 to DR-13 rents, construction labor cost (house labor value 7,625 at 10 BVU), BVU definitions, F22G land value, RF-58 to RF-64: a very large cascade |
| **D. Re-anchor the ration below 1 BVU** | Food is overvalued in BVU | The 1 BVU = ration anchor | ration 0.25 BVU: about 6.2 | about 6.2 / 4.7 | wages buy 4 times as many rations | Breaks the approved anchor and every Dead Zone price; not recommended |
| **E. Charge capital and risk to the farm** | Tools, animals and risk have a cost | A new amortization and risk charge (no canonical amount exists) | tools at 36 BVU a year are 2.5% of a 2.59-acre farm's output | 24.3 / 18.2 | negligible | Cannot reconcile the gap alone; useful only with option B |

Extra field labor (option B):

| Extra field labor | Days an acre | Owner | Tenant | Household field days (share of one worker's 159.6) | Acres one farmer can work by season |
|---|---:|---:|---:|---|---:|
| x1 | 11.3 | 24.9 | 18.7 | 29.3 (18.4%) | 8.17 |
| x2 | 22.6 | 12.4 | 9.3 | 58.6 (36.7%) | 4.08 |
| x4 | 45.2 | 6.2 | 4.7 | 117.3 (73.5%) | 2.04 |
| x10 | 113.0 | 2.5 | 1.9 | 293.2 (183.7%) | 0.82 |

Wage level (option C):

| Level 1 wage | Owner | Tenant | Year of paid work (159.6 days) | Rations bought | Share of four persons' grain | House labor value if every wage scales |
|---|---:|---:|---:|---:|---:|---:|
| 2 BVU | 24.9 | 18.7 | 319.2 | 239 | 16.4% | 1525 |
| 5 BVU | 10.0 | 7.5 | 798.0 | 599 | 41.0% | 3812 |
| 10 BVU | 5.0 | 3.7 | 1596.0 | 1197 | 82.0% | 7625 |

**Recommendation.** Option A: no canonical value or mechanic is shown to be wrong, a large disparity is what the stated design intent (a subsistence economy where land, not labor, is scarce) produces, and every alternative needs a new number or re-opens approved anchors. Combine it with a one-line rule that every ratio of this kind is labeled 'physical output per day', and keep the gaps (unpriced capital, operating costs and risk frequency, and the lack of a surplus-sale procedure) as recorded dependencies. If you prefer to treat the disparity as a defect, option B is the least disruptive, but it needs a sourced labor figure.

## 6. Unchanged and not reopened
Wages, yields, food prices, tenant share, land values, construction costs, RF-86 (closed) and every other finding keep their status.

## Addendum 2026-12-09: Option A approved
The creator approved Option A: all numerical values and mechanics are preserved and the output-to-wage disparity is accepted as consistent with the approved Dead Zone subsistence economy. Owner 24.9 times and tenant 18.7 times the level 1 daily wage compare the anchor value of physical output per field-day with the daily wage; they are not equivalent personal income, cash earnings or realized profit. The clarification is in F20A 9a, F20B 1 and F20D 12. RF-70 is closed as an accepted economic design decision; related findings on wages, rents, employment availability and household affordability keep their statuses, and capital depreciation, operating costs, risk frequency and surplus-sale procedures remain unresolved dependencies.
