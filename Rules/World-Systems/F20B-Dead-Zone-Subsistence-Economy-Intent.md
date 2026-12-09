# F20B Dead Zone Subsistence Economy: Design Intent and Affordability Reconciliation

Status: **Approved setting and design intent (2026-12-09, DR-26 Option A); no value changed.** The intent is the approved setting. The calculations below are an analysis of the existing reference values; they are **not** proof that those values are balanced, and findings RF-21 to RF-24, RF-70 and RF-75 to RF-78 stay open. Era: Dead Zone only; Core and Signal Lost wages are in dollars and are not covered.

## 1. Economic design intent (approved setting)
The Dead Zone economy is primarily a **subsistence and mixed-production economy**.
- Many households produce some or most of their own food; farming, household labor, trade and barter are important sources of livelihood.
- Paid wage labor may **supplement** household production.
- **Landless workers and households need explicit consideration.** Nothing here says every household farms, and no rule guarantees a landless character access to land, a plot, tools or seed.
- Wage employment **alone** is not assumed to support an entire household under the existing reference values.

This records the setting. It does not claim the calculations are balanced, and it adds no mechanic.

## 2. Values kept unchanged
The 1 BVU per ration anchor; Dead Zone wages of 2, 3, 5, 8 and 12 BVU a day; agricultural yields and land values; the 25% landlord share; construction labor costs; facility costs; rents; equipment and kit values; household food requirements.

## 3. Reproduced affordability results (`tools/integrity/wage_food_review.py`)
Units: 1 BVU = one ration (anchor); grain 1.3333 BVU a ration at catalogue prices; level 1 wage 2 BVU for each of 266 usable paid days (a year of 532 BVU); food is eaten on 365 days.

| Result | Value | Basis |
|---|---:|---|
| One level 1 worker, grain for one person | 486.67 of 532.00 BVU = **91.5%** (residual 45.33) | individual |
| Household of four, grain for four, one level 1 earner | 1946.67 BVU = **3.66 times** the level 1 earnings (365.9%) | household |
| Household of four, one earner at level 1, 2, 3, 4, 5: earnings as a share of grain cost | 27.3%, 41.0%, 68.3%, 109.3%, 164.0% | household |
| Wage needed a working day to feed four | 7.32 BVU (grain at catalogue price), 5.49 BVU (grain at the anchor) | household, 266 paid days against 365 eating days |
| Farm net output per worker-year against the level 1 annual wage | **14.5 times** (10.9 times after the 25% share) | DR-13 basis |
| Effect of the landlord share | none on the gap: total net output stays 24.2 times the wage per field-day at every share | DR-13 sensitivity |

**Individual against household.** The 91.5% result is one person's grain; the 3.7 times result is four people's. They are different bases and must not be compared with each other. **DR-11 housing example.** The 133.0% figure (rent 41.5% plus grain 91.5%) combines the rent of the **five-person** family house (221 BVU a year, 44.20 per person) with the grain of **one** person. It is an annual, same-worker comparison, but the household bases do not match. Like for like, five people's grain is 2433.33 BVU and rent plus that grain is 498.9% of one level 1 wage. The 133.0% figure is retained as recorded (RF-61) and is not used to reach any conclusion here.

## 4. Gameplay scenarios (executable under existing rules?)
| Scenario | Result from existing data | Executable | Gaps recorded |
|---|---|---|---|
| 1. Landless level 1 worker | full employment earns 532.00 BVU against 486.67 of grain (residual 45.33); half employment earns 266.00 (residual -220.67) | partly | no rule for how many paid days can be found; no shelter or non-food cost rule |
| 2. Landless household of four, one earner | needs 1946.67 BVU of grain a year, 3.66 times the level 1 earnings of 532.00; level 3 covers 68.3%, level 4 covers 109.3% | arithmetic only | no rule for dependants' labor, a second earner, gleaning or shared meals; wage-only household subsistence unresolved |
| 3. Farming household with land | 2 workers, household of four, 3.11 cultivated acres: production 1752 against need 1460, spare days 224 (F20A section 8); on leased land at the 25% share the household keeps 1314 and is short 146 until it works about 4.15 acres | yes for an owner or custodian | tenant sizing undefined (RF-75); land access is not guaranteed (RF-77) |
| 4. Agriculture plus paid work | spare 224 days at level 1 earns 448 BVU and at level 2 672 BVU (F20A spare days; same basis as RF-24) | partly | availability, season and continuity of paid work undefined (RF-76) |
| 5. Food-production interruption | poor year: 1051 produced against 1,460 needed, unmet 409 rations (a shortage, not a debt); buying it costs 545.33 BVU at 1.3333 per ration against 448 BVU of level 1 spare-day wages; one normal year rebuilds a store of 263 | yes | no relief or credit procedure; no Dead Zone seasonal price rule (RF-28) |

## 5. Cross-system check
Agriculture, wages, food prices, property, construction and survival were checked for consistency (see `consistency` in the tool output): the units and the 266 and 365 day bases agree. The new inconsistencies are the tenant sizing (F20A assumes the household keeps the harvest, F22G takes 25%), and F23A's hirer provisions against F22D crew costs that count wages only.

## 6. Findings
Existing and unchanged: **RF-70 stays blocking**; RF-21 to RF-24 (affordability), RF-25 and RF-28 stand; DR-11 (RF-56 to RF-61), DR-12 (RF-62 to RF-68) and DR-13 (RF-69 to RF-74) findings stand. **Wage-only household subsistence remains unresolved.** New in DR-26: RF-75 tenant sizing (F20A against F22G); RF-76 no rule for the availability and continuity of paid work (blocking for economic-system validation); RF-77 no rule for land or plot access for landless households; RF-78 F23A hirer provisions not reflected in F22D crew costs. Nothing is closed or downgraded because the design intent is now confirmed.

## 7. Supplemental mechanisms
Two unapproved mechanisms are compared in F20C. Neither is authorized.
