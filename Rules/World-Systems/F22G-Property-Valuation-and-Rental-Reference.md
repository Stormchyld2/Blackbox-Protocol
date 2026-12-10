# F22G — Property valuation and rental reference procedures (PROPOSED)

Status: **Proposed (P), not canonical.** The Core wage mapping was approved as a provisional wage reference on 2026-12-09 (DR-12, Option B). The rent procedure was approved provisionally by the author on 2026-12-09 (DR-11, Option B): all values and formulas are preserved, it is not economically validated or balanced, and the findings in section 8 are unresolved. Developed under the author's decision of 2026-12-07 that rejected the universal lease formula (price / 120 months + upkeep) in F22B. It supplies standardized valuation and rental **reference procedures** for review, so that rent and value do not depend on arbitrary GM pricing. Reproduce with `python3 -I tools/integrity/property_valuation.py`. Parameters marked P are assumptions for approval. No dollar is converted to BVU and no BVU to dollars.

## 1. What this covers and what it keeps
Purchase, rental, lease, custody, cooperative ownership, labor agreements and recognized claims all remain (F22B section 2, F22E). **Core** transactions are in dollars. **Signal Lost** uses dollars where a market works, and agreements, custody and emergency allocation where it does not. **Dead Zone** uses claims, custody, barter, labor, cooperative ownership and negotiated leases (leases are allowed). The procedures below give a **reference** the parties can start from or the GM can check a price against; any agreed price, a recorded sale or a settlement ruling takes precedence.

## 2. Inputs, each from a recorded source
- **Labor:** hours from F22D (era-adjusted for mechanization), valued at the mixed crew wage (15% lead, 35% skilled, 50% general labor).
- **Wage by era:** Dead Zone uses the approved BVU scale 2, 3, 5, 8, 12 per 8-hour day. Core and Signal Lost use the reference wage table of section 9a (approved 2026-12-09), calibrated to the F18A net monthly income bands as a dollar wage (monthly income divided by 21.7 working days; the mapping of levels to bands is P: level 1 bottom of Entry, 2 Entry midpoint, 3 Skilled, 4 Experienced, 5 Senior midpoint). It is a net take-home reference; employer cost is not modelled.
- **Materials:** a separate term, quantity times unit value, from F18 quotes (Core, Signal Lost) or the approved Dead Zone framework (BVU). Approved unit values for construction materials do not exist for most materials (F22H valuations are held, RF-07), so every value below is a **labor-only lower bound (floor)**; the sensitivity column that adds materials at 50% of labor is an **illustration, never a default** (section 13).
- **Condition:** 1.00, 0.85, 0.65, 0.40, 0.20 (F18 factors). **Unusable property (F22C) uses the 0.20 factor** (author decision 2026-12-10); it is a valuation factor only, never functional capacity (F22C 4c, F22F 3). The other factors and the valuation procedures are unchanged.
- **Location and demand:** the approved F18C market states 0.75, 1, 1.25, 1.5, 2.
- **Upkeep:** F22C, 10% of construction labor hours a year, labor only, for every facility **except a qualifying single-household residence** (shelter hut, small dwelling, family house), whose routine maintenance is the household maintenance allowance of F20A (60 worker-days) and carries no separate upkeep term (section 12).
- **Capacity:** F22F installed units; **productive capacity** limits what a tenant can bear.
- **Land:** Dead Zone cultivated land has a use value from yield (sections 5 and 10), used in Dead Zone only. Core and Signal Lost land is valued by the **recorded land quote** of section 11, a dollar amount in the property record; there is no reference price table.

## 3. Wages used
| Level | Core $ per day | Dead Zone BVU per day | Core blended $ | Dead Zone blended BVU |
|---:|---:|---:|---:|---:|
| 1 | 101.38 | 2 | 110.60 | 2.50 |
| 2 | 119.82 | 3 | 113.37 | 2.65 |
| 3 | 172.81 | 5 | 127.77 | 3.30 |
| 4 | 264.98 | 8 | 160.14 | 4.45 |
| 5 | 414.75 | 12 | 214.87 | 6.10 |

## 4. Valuation and rental reference
**Replacement value** = (mixed-crew labor value + materials) × condition. **Cost rent per year** = (replacement value × (1 / service life + owner return) + annual upkeep) × market state, where annual upkeep is **zero for a qualifying single-household residence** (section 12) and the F22C amount for every other facility. Service life: timber frame 40 years, masonry or mortar 60, earthen 30, concrete 80 (P). Owner return 2% a year (P). **Reference rent** = the cost rent, limited for a productive facility to **25% of the annual productive value** of its installed capacity (stations × 266 usable days × the level III wage; P). Where that ceiling is below the cost rent, the facility cannot be leased on a commercial basis and the realistic arrangement is custody, cooperative ownership or a labor agreement. A purchase price is the replacement value of the improvements; a lease or rent is the reference rent of the improvements. Land is a separate term (section 11 for Core and Signal Lost, sections 5 and 10 for Dead Zone). No formula divides price by a fixed number of months.

| Facility | Core labor value $ | Core rent $/yr | Core rent with materials sensitivity | DZ labor value BVU | DZ rent BVU/yr | DZ with materials sensitivity | DZ rent in level III worker-days (share of usable days) |
|---|---:|---:|---:|---:|---:|---:|---|
| family house | 22024 | 991 | 1487 | 1525 | 69 | 103 | 13.8 (0.05) |
| kitchen or restaurant | 39644 | 5418 | 6144 | 2745 | 375 | 425 | 75.0 (0.28) |
| barn | 33036 | 4791 | 5534 | 2288 | 332 | 383 | 66.4 (0.25) |
| industrial hall | 198218 | 26264 | 29485 | 13725 | 1818 | 2041 | 363.6 (1.37) |
| workshop | 22024 | 3010 | 3413 | 1525 | 208 | 236 | 41.6 (0.16) |

Condition 0.65 lowers the rent by about 11%; the market state 1.5 raises it by 50%. The industrial hall serves 24 worker-stations, so its rent is shared among its workers or a cooperative; one tenant household cannot bear it.

## 5. Dead Zone land use value
A cultivated acre yields about 576 net rations in the F20A mix (60% grain, 20% potatoes, 20% beans). A landlord share of 25% (P) gives a use value of **144 BVU per acre per year** at 1 BVU per ration. This is high next to the wage scale (a field laborer earns 3 BVU a day) because one ration is the unit of both: the wage scale and the ration anchor imply that land is worth far more than labor. This is reported, not resolved; the share is the adjustable parameter.

## 6. Findings
1. Core labor-only rents are far below real-world market rents because land and materials are omitted. For Core and Signal Lost the reference is a **floor**; a quoted or comparable rent governs where one exists.
2. Dead Zone rent for a house is 13.8 level III worker-days a year (0.05 of the 266 usable days; 0.09 of the 159.6 productive days left after household work, RF-86) before land and materials (N-2; it was 44.2 worker-days with the separate upkeep charge). The F22B validation's tenant burden of 45% of usable days for a house was computed on the earlier basis and is superseded.
3. Materials unit values are the main missing input; the materials block supplies them.
4. The 25% ceiling and the service lives are assumptions; the examples show the ceiling does not bind for a three-station workshop and the hall.

## 7. Open decisions
Approve or change the service lives, the owner return, the 25% ceiling, the 25% landlord share and the Core wage mapping. (Core and Signal Lost land: decided, section 11.) Validation is on residential, commercial, agricultural and industrial examples above; the author's review is requested before anything is approved.

## 8. Author decision DR-11 and recorded findings (2026-12-09)
**Decision (Option B, provisional).** The rent procedure of section 4 is kept with every value and formula unchanged: reference rent = min(cost rent, 25% of productive value); cost rent = (value × (1 / service life + 2%) + upkeep) × market state; lives 40, 60, 30 and 80 years; upkeep, depreciation, materials assumptions and example inputs as written. No revised rent, affordability threshold, alternative cap or economic mechanic is added. It is **provisionally approved, not economically validated, balanced or publication-ready**. Reproduce the figures below with `python3 -I tools/integrity/rent_reference_review.py`.

**Rent examples and the productive-value cap** (Core in dollars a year, Dead Zone in BVU a year):

| Facility | Era | Cost rent | Productive value | 25% cap | Reference rent | Cap binds | Margin (cap minus cost rent) |
|---|---|---:|---:|---:|---:|---|---|
| family house | Core | 991 | not defined | not defined | 991 | not evaluated | not applicable |
| family house | Dead Zone | 69 | not defined | not defined | 69 | not evaluated | not applicable |
| kitchen or restaurant | Core | 5,418 | not defined | not defined | 5,418 | not evaluated | not applicable |
| kitchen or restaurant | Dead Zone | 375 | not defined | not defined | 375 | not evaluated | not applicable |
| barn | Core | 4,791 | not defined | not defined | 4,791 | not evaluated | not applicable |
| barn | Dead Zone | 332 | not defined | not defined | 332 | not evaluated | not applicable |
| industrial hall | Core | 26,264 | 1,103,219 | 275,805 | 26,264 | no | 249,541 (10.5 times) |
| industrial hall | Dead Zone | 1,818 | 31,920 | 7,980 | 1,818 | no | 6,162 (4.4 times) |
| workshop | Core | 3,010 | 137,902 | 34,476 | 3,010 | no | 31,466 (11.5 times) |
| workshop | Dead Zone | 208 | 3,990 | 998 | 208 | no | 790 (4.8 times) |

**Why the cap never binds.** Productive value is defined only for facilities with a workshop function (stations × 266 days × the level III wage). That is 3 of the 14 mapped facilities (workshop, office, industrial hall) and 2 of the 5 examples; for the family house, kitchen and barn it is not defined, so no cap is evaluated and the reference rent equals the cost rent. For the three facilities where it is defined the cap is 3.8 to 11.5 times the cost rent (cap to cost rent: workshop / Core 11.5; workshop / Dead Zone 4.8; office / Core 9.0; office / Dead Zone 3.8; industrial hall / Core 10.5; industrial hall / Dead Zone 4.4), and still at least 1.9 times at the highest F18C market state (x2). The cap would bind only if the installed worker-stations were fewer than the reciprocal of that ratio of the current count. The result therefore comes from the definition (a narrow productive value) and from the structure (rent per station is a small fraction of 25% of a full year's level III wage), not from one example input. The cap and its definition are not changed.

**Materials.** F22G adds materials at 50% of labor as a sensitivity only. F22H (Proposed, not approved) takes off the Dead Zone family house at 3050 BVU of materials, or 1550 without building wire, which is 2.00 and 1.02 times the labor value of 1525 BVU. Effect on the Dead Zone family house cost rent (labor-only 69 BVU a year after N-2; 221 before it):

| Materials assumption | Materials BVU | Share of labor | Cost rent BVU a year | Change from labor-only |
|---|---:|---:|---:|---:|
| F22G sensitivity (50% of labor) | 762 | 0.50 | 103 | +49.3% |
| F22H materials without wiring | 1550 | 1.02 | 138 | +100.0% |
| F22H materials with wiring | 3050 | 2.00 | 206 | +198.6% |

No F22H ratio is substituted: F22H is Proposed, its take-off exists only for the family house and only in Dead Zone BVU, and Core has no dollar material prices (RF-07), so no Core comparison is possible. Labor-only rents are floors.

**Upkeep and depreciation.** Cost rent adds three terms to the value: straight-line depreciation (value ÷ service life), the 2% owner return, and annual upkeep (F22C, 10% of construction labor hours). The service lives carry no stated assumption about maintenance, and F22C has no end-of-life event for a facility maintained in full, so it is not established whether depreciation and upkeep fund the same deterioration and replacement or separate costs. Terms and sensitivity (the last column shows the rent if the depreciation term overlapped upkeep; it is not a change to the rule):

| Facility | Era | Life (years) | Depreciation | Owner return | Upkeep | Depreciation share | Upkeep share | Rent without depreciation |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| family house | Core | 40 | 550.6 | 440.5 | 0 | 55.6% | 0.0% | 440.5 |
| family house | Dead Zone | 40 | 38.1 | 30.5 | 0 | 55.6% | 0.0% | 30.5 |
| kitchen or restaurant | Core | 60 | 660.7 | 792.9 | 3964 | 12.2% | 73.2% | 4756.9 |
| kitchen or restaurant | Dead Zone | 60 | 45.8 | 54.9 | 274 | 12.2% | 73.1% | 328.9 |
| barn | Core | 40 | 825.9 | 660.7 | 3304 | 17.2% | 69.0% | 3964.7 |
| barn | Dead Zone | 40 | 57.2 | 45.8 | 229 | 17.2% | 69.0% | 274.8 |
| industrial hall | Core | 80 | 2477.7 | 3964.4 | 19822 | 9.4% | 75.5% | 23786.4 |
| industrial hall | Dead Zone | 80 | 171.6 | 274.5 | 1372 | 9.4% | 75.5% | 1646.5 |
| workshop | Core | 60 | 367.1 | 440.5 | 2202 | 12.2% | 73.2% | 2642.5 |
| workshop | Dead Zone | 60 | 25.4 | 30.5 | 152 | 12.2% | 73.1% | 182.5 |

**Affordability (Dead Zone, one level 1 worker, full employment).** Sources: wages 2, 3, 5, 8 and 12 BVU a day (approved), at most 159.6 paid days a year (F20A: 266 usable days less the 40% household share; corrected from 266 on 2026-12-09, RF-86), rent of the family house 69 BVU a year (section 4), grain 1.33 BVU per ration at 365 rations per person per year (486.67 BVU). Earnings, rent and grain are all annual figures, so the periods are compatible, and the worker is the same. The household is **not** the same: the rent is for the family house, which houses 5 persons, while the grain is for one person. For one level 1 worker the reported figures reproduce:

| Level | Annual earnings | Rent | Grain for one person | Combined | Residual BVU |
|---:|---:|---:|---:|---:|---:|
| 1 | 319.2 | 21.6% | 152.5% | 174.1% | -236.47 |
| 2 | 478.8 | 14.4% | 101.6% | 116.1% | -76.87 |
| 3 | 798 | 8.6% | 61.0% | 69.6% | 242.33 |
| 4 | 1,276.8 | 5.4% | 38.1% | 43.5% | 721.13 |
| 5 | 1,915.2 | 3.6% | 25.4% | 29.0% | 1359.53 |

At level 1 the combined burden is 174.1% of earnings, a shortfall of 74.1% before any other expense (N-2, 2026-12-09: it was 221.7% while the family house rent still carried a separate upkeep charge, and 133.0% when earnings assumed 266 paid days, which the shared labor budget does not allow). For one earner feeding a household of four the grain alone is 609.9% of earnings and with the house rent 631.5% (it was 679.1%). The failure is documented as it stands; no subsidy, extra income, wage change, alternative food price or other mechanism is assumed. Level 3 and above pass for one person (level 2 no longer does); the table does not claim any household is typical.

**Findings (RF-56 to RF-61, all unresolved for final publication review):** RF-56 the productive-value cap never binds and is defined for 3 of 14 facilities; RF-57 materials are understated and the F22H reconciliation is unresolved; RF-58 possible upkeep and depreciation overlap (up to 17.2% of the rent for the facilities that carry an upkeep term; 55.6% for the qualifying residence, which carries none); RF-59 Dead Zone housing rent is 21.6% of a level 1 worker's earnings at the 159.6-day paid ceiling (69.2% before N-2, 41.5% at 266 days, superseded by RF-86); RF-60 rent plus grain for one person is 174.1% of those earnings (221.7% before N-2, 133.0% at 266 days; a different household basis for rent and grain); RF-61 the Core wage mapping repeats the level 1 and 2 inversion (RF-32) in dollars.

## 9. Author decision DR-12: Core wage mapping (2026-12-09)
**Decision (Option B).** The Core and Signal Lost daily reference wage stays **daily wage = F18A net monthly take-home income ÷ 21.7 working days**, with the F18A bands, the divisor, the level assignments, every wage value, the construction labor costs and the DR-11 rents unchanged. It is a **provisional wage reference**, not a validated occupational or competency-based compensation system. Reproduce with `python3 -I tools/integrity/wage_mapping_review.py`.

**Worked table** (the difference column is the mapped wage minus the unrounded calculation, in dollars):

| Level | F18A income band | Monthly take-home income | Working-day divisor | Calculated daily wage | Mapped daily wage | Difference | Source |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | Entry $2,200 – $3,000 | $2,200 (bottom of Entry) | 21.7 | 101.3825 | 101.38 | −0.0025 | F18A section 2 (band); F22G section 2 (mapping, P) |
| 2 | Entry $2,200 – $3,000 | $2,600 (Entry midpoint) | 21.7 | 119.8157 | 119.82 | +0.0043 | F18A section 2 (band); F22G section 2 (mapping, P) |
| 3 | Skilled $3,000 – $4,500 | $3,750 (Skilled midpoint) | 21.7 | 172.8111 | 172.81 | −0.0011 | F18A section 2 (band); F22G section 2 (mapping, P) |
| 4 | Experienced $4,500 – $7,000 | $5,750 (Experienced midpoint) | 21.7 | 264.9770 | 264.98 | +0.0030 | F18A section 2 (band); F22G section 2 (mapping, P) |
| 5 | Senior $7,000 – $11,000 | $9,000 (Senior midpoint) | 21.7 | 414.7465 | 414.75 | +0.0035 | F18A section 2 (band); F22G section 2 (mapping, P) |

Levels 1 and 2 share the Entry band: level 1 takes its bottom ($2,200) and level 2 its midpoint ($2,600), a premium of $18.44 a day (18.2%). Every monthly figure matches the stated rule against the F18A band (Skilled 3,000 to 4,500 gives 3,750; Experienced 4,500 to 7,000 gives 5,750; Senior 7,000 to 11,000 gives 9,000). **Rounding:** no source stated a convention when DR-12 was recorded; section 9a (2026-12-09) adopts cents, halves up. No value lies on a half-cent boundary, so no value changed. The blended Core wages (110.60, 113.37, 127.77, 160.14, 214.87) and the family house Core rent as of that decision (3193, superseded by section 12: 991) were unchanged by DR-12 itself.

**Occupational income versus competency levels.** F18A section 2 says to use the band row that matches the occupation, experience and place, not the occupation title alone; its bands are net take-home pay for occupations, and Entry includes part-time and gig work. No canonical rule authorizes converting an occupational band into the wage of a competency level I to V, or says that the five levels correspond to five bands. The conversion is F22G's own assumption.

**Signal Lost.** F18C states only that prices, funds, wages and purchases stay in dollars as in F18; F18A section 4 gives Signal Lost no income ladder (prices use F18C market states, dollars only). No source sets Signal Lost wages independently of Core or says the Core bands apply. F22G applies the Core wages to Signal Lost without an adoption rule. No inflation, scarcity or emergency adjustment is added.

**Working days.** The divisor of 21.7 days a month is 260.4 days a year (about a five-day week, 260 ÷ 12 = 21.67). The 266 usable days of F20A are 365 × 6/7 × 85% = 265.93, rounded to 266 (six working days in seven, 15% lost to weather, illness and travel), which is 22.1667 days a month. The difference is 5.6 days a year (2.15%). They are different assumptions made for different purposes (paid days implied by monthly pay, and usable agricultural days), not a reconciled pair. Effects: construction labor cost is hours ÷ 8 × the daily wage and does not use a day count, so replacement values and rents are unaffected. The F22G productive value multiplies the Core level III wage by 266 days, giving $45,967 a year against $45,000 implied by the monthly income (+2.15%); that ceiling never binds (RF-56). Neither divisor is replaced.

**Findings (RF-62 to RF-68, as first recorded; RF-62 and RF-64 were decided in section 9a, and RF-65 and RF-67 are resolved by the 9a statements "Separate from the 266 days" and "Rounding. Cents, halves up"; the rest stay unresolved for final publication review):** RF-62 occupational income used as a competency-level wage with no conversion authority (blocking for wage-system validation); RF-63 levels 1 and 2 share one band and differ only by the bottom or midpoint rule; RF-64 Signal Lost wages have no independent source or adoption rule (blocking); RF-65 21.7 versus 266 working days; RF-66 the 21.7 divisor has no canonical source and F18A bands include part-time work; RF-67 no rounding convention is stated; RF-68 F18A bands are 2026 US single-adult levels adjusted by a GM local factor that F22G does not apply.

## 9a. Author decisions RF-62 and RF-64: reference wage table and Signal Lost inheritance (2026-12-09, Option B)
**Core daily reference wage table (approved reference figures; playtest pending).** The daily reference wage for work requiring competency level I to V is:

| Level | Daily reference (dollars, eight-hour day) |
|---:|---:|
| I | 101.38 |
| II | 119.82 |
| III | 172.81 |
| IV | 264.98 |
| V | 414.75 |

- **Basis.** Net take-home pay is the simplified game basis for labor cost. Employer taxes, benefits and overhead are outside the current model.
- **Calibration.** The figures follow the F18A net monthly income ladder divided by 21.7 paid days a month (section 9 above); the F18A calibration and the 21.7 conversion are preserved. The F18A local factor, where a campaign sets one, applies once to the table and not again to any item.
- **Rounding.** Cents, halves up (as F18C). No value changes.
- **Not universal compensation.** The table is a reference for pricing labor in these procedures. It is not a universal occupational salary, not a pay scale for any employer, and does not say what a given worker earns. Actual compensation follows the applicable employment record and existing rules (F18, F18A).
- **Separate from the 266 days.** The 21.7 paid days a month convert monthly pay to a daily figure. The 266 usable agricultural days (F20A) are a separate allowance used for agricultural and Dead Zone time budgets. Neither replaces the other.
- **Dead Zone.** Unchanged: 2, 3, 5, 8 and 12 BVU per labor day (F18). No dollar is converted to BVU or the reverse.

**Signal Lost wages.** Signal Lost inherits the Core daily reference wage table in nominal dollars. Where the GM's employment record establishes a different wage for a position, the recorded wage takes precedence. There is no universal numerical cap on that discretion; the wage must be explicitly recorded. No wage is scaled automatically by scarcity, inflation, emergency conditions or F18C market-state factors. Falling purchasing power when prices rise is an accepted feature of Signal Lost. Employment availability, the wage agreed and whether it is actually paid are three separate matters: this section sets only a default wage; availability and payment reliability stay with the GM's employment record.

**What this resolves.** RF-62 (no conversion authority for the level wages) and RF-64 (no independent source or adoption rule for Signal Lost wages). RF-63, RF-65, RF-66, RF-67 and RF-68 remain separately tracked and are not closed by this decision.

## 10. Author decision DR-13: Dead Zone land value (2026-12-09)
**Decision (Option B).** The Dead Zone land use value stays **landlord share (25%) x net rations per cultivated acre x 1 BVU per ration**, giving **144 BVU per cultivated acre per year** and **96 BVU per held acre** (1.5 held acres per cultivated acre). It is **provisionally approved, not validated or reconciled**. The 25% share is an **unsourced, adjustable gameplay assumption**, not a historically or economically validated standard. No share, yield, fallow, wage or food-price value is changed; every figure below is produced by `tools/integrity/land_value_review.py` from the canonical agriculture model (`agri_model.py`).

**Worked table, reference mix (60% grain, 20% potatoes, 20% beans; rations at 1 BVU each).** Gross is the harvest before deductions; production costs here are only the ones the model contains (seed kept back, then processing and storage loss, all in rations); net is what is left to share. No cash costs, tools, draft animals or labor payments are in the model, and none are added.

| Land category | Cultivated acres | Held acres | Fallow acres (share of held) | Gross rations | Production costs (rations) | Net rations | Landlord share | Annual value BVU | Per cultivated acre | Per held acre |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Reference mix, 1 acre | 1 | 1.5 | 0.5 (33.3%) | 725 | 149 | 576 | 25% | 144 | 144 | 96.0 |
| Reference mix, 10 acres | 10 | 15 | 5 (33.3%) | 7247 | 1489 | 5757 | 25% | 1439 | 144 | 96.0 |
| Reference mix, 40 acres | 40 | 60 | 20 (33.3%) | 28986 | 5957 | 23029 | 25% | 5757 | 144 | 96.0 |

By crop (one cultivated acre, hand labor): grain 675.0 gross, 546.8 net, 136.7 BVU landlord share, 7.0 field-days; potatoes 1046.5 gross, 756.1 net, 189.0 BVU, 23.8 field-days; beans 551.8 gross, 482.3 net, 120.6 BVU, 14.8 field-days. The mix is 724.7 gross and 575.7 net rations per cultivated acre (net is 79% of gross), so 25% of 575.7 is 143.9, shown as **144**. **The 96 figure follows from the canonical relationship:** 143.9 / 1.5 = 95.9, shown as **96**, using the fallow factor of 1.5 held acres per cultivated acre (a third of held land is fallow). Both figures are reproduced.

**Wage against farm return.** The canonical level 1 wage is 2 BVU for an 8-hour day (F22G section 3); level 2 is 3 BVU (the "3 BVU" of section 5 is the level 2 wage, and "field laborer" is not mapped to a level). An acre of the mix takes 11.9 field-days by hand, so:

| Measure (per field-day unless stated) | Value | Meaning |
|---|---:|---|
| Gross rations | 60.9 | harvest before seed and losses |
| Net rations | 48.4 | after seed, processing and storage; 24.2 times the level 1 wage |
| Landlord share (25%) | 12.1 | return to land ownership, 6.0 times the wage |
| Tenant keeps (75%) | 36.3 | return to the working household, 18.1 times the level 1 wage (12.1 times level 2) |
| Per worker-year | 7721 net rations on 13.4 acres | 14.5 times the 532 BVU annual level 1 wage (10.9 times after the landlord share) |
| Labor cost of an acre at level 1 | 23.8 BVU | the 25% land value is 6.0 times it; net output is 24.2 times it |

The worker-year row uses the F20A day basis: 266 usable days, 60% of them field work (159.6 field-days; the 40% household share is excluded), the same 266 days for the wage. The comparison is a ratio of an in-kind farm return (net rations, valued at 1 BVU) to a cash wage for an 8-hour day, both in BVU and both per day or per year, so the units and periods match. It is **not** a like-for-like comparison of compensation: net farm output pays for labor, land, tools, draft animals and risk together, while the wage pays only labor. The model has no tool, animal or capital cost, so how much of the return belongs to capital rather than labor cannot be separated from the model. **The disparity does not depend on the landlord share:** total net output is 24.2 times the wage per field-day at any share, and the working household keeps 18.1 times the wage even at 25%; the tenant's retained return would fall to the level 1 wage only at a landlord share of 95.9% (a retained 4.1%). Changing the share therefore moves income between the landlord and the tenant and does not remove the gap between farming and wage labor. Under comparable assumptions the gap persists (RF-70).

**Landlord share sensitivity (analytical scenarios only; none is an approved gameplay value; 25% is the canonical share).**

| Share | Landlord BVU per cultivated acre | Per held acre | Tenant keeps per field-day | Tenant over level 1 wage | Total net over wage |
|---:|---:|---:|---:|---:|---:|
| 10% | 58 | 38.4 | 43.5 | 21.8 | 24.2 |
| 15% | 86 | 57.6 | 41.1 | 20.6 | 24.2 |
| 20% | 115 | 76.8 | 38.7 | 19.4 | 24.2 |
| 25% (canonical) | 144 | 96.0 | 36.3 | 18.1 | 24.2 |
| 30% | 173 | 115.1 | 33.9 | 16.9 | 24.2 |
| 40% | 230 | 153.5 | 29.0 | 14.5 | 24.2 |
| 50% | 288 | 191.9 | 24.2 | 12.1 | 24.2 |

**Valuation basis.** Land is valued here at the ration anchor (1 BVU per ration). At the Dead Zone catalogue's own prices per ration equivalent (grain 1.3333, beans 1.6129, potatoes 4.2857 BVU) the same net acre is worth 1241 BVU and a 25% share 310 BVU, 2.2 times the anchor value; the two valuations are not reconciled and are part of DR-26. **Cultivated against held:** the 144 BVU is per cultivated acre and the 96 BVU per held acre; this section does not say which acreage a lease charges for, and the 1.5 fallow factor is an ASSUMPTION (agri_model.py); forage land for draft animals is outside both.

**Findings (RF-69 to RF-74, all unresolved for final publication review):** RF-69 the 25% landlord share is unsourced; RF-70 farming returns are 18.1 to 24.2 times the level 1 wage per field-day (10.9 to 14.5 times per worker-year) at any share (blocking for economic-system validation); RF-71 gross, net, landlord and labor figures are different economic quantities and the model has no capital or cash cost; RF-72 cultivated against held acreage and the leased unit are undefined; RF-73 ration-anchor and catalogue-price valuations differ by 2.2 times; RF-74 "field laborer" at "3 BVU" in section 5 is not mapped to a competency level and is the level 2 wage, not level 1. RF-06, RF-21 to RF-24 (affordability) and RF-08 (no Core or Signal Lost land procedure) stay as recorded. DR-11 rents and DR-12 wages are unchanged. DR-26 is the root-cause review.

## 11. Author decision RF-08: Core and Signal Lost land quote (2026-12-09, Option A)
**Status: author-approved decision, Proposed procedure (no land values exist or are invented).** Core and Signal Lost land has no reference price. Its value is an explicit **land quote** recorded on the property record before any sale or lease that includes land. Dead Zone land (sections 5 and 10, BVU, yield-based) is not used in Core or Signal Lost, and no quote is converted to BVU.

**The land quote field.** The property record (F22A) carries the land quote as two things together: a state, **recorded** or **absent**, and, when recorded, an amount in the era currency (dollars in Core and Signal Lost), its source, its date and the area. The accepted sources, in order of precedence, are an agreed price between the parties, a recorded comparable sale in the same campaign, and a ruling by the authority that issued the title. A recorded amount of **$0 is valid** when it is written with its source (for example a nominal conveyance); it is a recorded value, not an absent one. A blank or unwritten quote is absent and is never read as $0.

**Four cases.**
| Case | Price or rent | Notes |
|---|---|---|
| Land only | land quote | no improvements term |
| Improvements only (the sale or lease does not include land) | replacement value x condition (section 4) | no land quote needed |
| Combined land and improvements | land quote + improvements' replacement value x condition | the improvements are counted once; condition applies to the improvements only, never to the quote |
| Land in the sale, quote absent | **the sale or lease of the land cannot be completed** | not $0 and not a floor; the parties use custody, possession or a recognized claim (F22E), or record a quote |

A lease that includes land records the agreed land rent in the same way; an absent land rent means the land cannot be leased, while an improvements-only lease follows section 4. The F22G improvement values stay labor-only floors for structures, never a price for land.

**No second adjustment.** A recorded quote is already local: the F18A local factor is not applied to it again. In Signal Lost the F18C market state is applied once, when the quote is made. No appreciation, capitalization or land-tax formula exists. Reproduce with `python3 -I tools/integrity/starting_assets.py`.

**Worked example (labor-only improvements from section 4, quote supplied by the table's parties).** Core family house improvements $22,024 (condition 1.00). With a recorded land quote of Q the combined price is $22,024 + Q; at condition 0.65 it is $14,315.60 + Q (the quote is not discounted). Land only: price Q. A recorded Q of $0 gives $22,024. An absent Q gives no price at all. Q is never supplied by this document.

## 12. N-2: residential upkeep and the household maintenance allowance (author direction 2026-12-09)
**Contradiction removed.** F22B 3, F22C 5 and DESIGN-NOTES 8.4 state that a single-household residence up to the family-house mapping (shelter hut, small dwelling, family house) has no separate F22C upkeep ledger and no upkeep charge, because the household maintenance allowance of F20A (60 worker-days a year) covers it. Sections 2, 4 and 8 of this document nevertheless charged such a residence an F22C upkeep of 10% of construction hours inside the rent. The upkeep term is now **zero** for those three residences (`property_valuation.SMALL_RESIDENCES`). Every other facility keeps its upkeep unchanged.

**Rules.**
1. **Owner-occupied residence.** Routine maintenance is the household allowance, counted once. The household's 60 worker-days are not charged again as upkeep, rent or a maintenance fee.
2. **Exceptional leased residence.** A lease does not create a market or a maintenance fee. The **owner (lessor)** is responsible for routine maintenance by default. A tenant supplies maintenance labor only where the parties record that arrangement in the lease; that labor is counted once, against the same household allowance, and is never added to the rent.
3. **Depreciation stays separate.** Straight-line depreciation (value ÷ service life) and the 2% owner return remain in the cost rent; they are not upkeep and are not removed. Whether depreciation and upkeep fund the same deterioration remains RF-58.
4. **Not changed:** the material basis (labor 1525 BVU, the 50% sensitivity, F22H 1800 and 3300), service lives, owner return, market states, condition factors, wages and every non-residential rent.

**Recalculation, Dead Zone family house** (value 1525 BVU after condition 1.00, life 40, owner return 2%, market x1): before, (1525 × (1/40 + 0.02) + 152) = 68.63 + 152 = 220.6, reported 221; now 1525 × 0.045 = 68.625, reported 69 (the tool's unrounded value is 68.62; the 0.01 difference is the tool's rounding of the labor value and does not change the reported figure). Monthly equivalent 5.72 BVU (reported 6). Core family house: before 22024 × 0.045 + 2202 = 3193, now 991 (991.08).

**Corrected baseline (Proposed, no finding resolved).** Dead Zone, level 1 worker, 159.6 paid days: rent share 21.6% (was 69.2%); with one person's grain 174.1% (221.7%); shortfall 74.1% (121.7%); residual -236.47 BVU (-388.47). Level 2 116.1% (147.8%), level 3 69.6% (88.7%), level 4 43.5%, level 5 29.0%. Household of four, one earner: food plus rent 631.5% (679.1%). Materials sensitivity on the family house rent: +49.3% (103), +100.0% (138), +198.6% (206); the percentages are larger because the base no longer contains the upkeep term, and the material quantity assumptions remain unchanged; the glass unit valuation was subsequently corrected (RF-07). The previous figures remain reproducible with `charge_residence_upkeep=True` in `property_valuation.rent` for audit comparison only. RF-59 and RF-60 stay unresolved: the household basis (a five-person house against one person's grain) and the economic findings are unchanged.

## 13. Building materials basis (RF-57 and RF-98, author direction 2026-12-09)
**Governing procedure.** DESIGN-NOTES 7.4 stays a GM pricing aid for crafted **items that have a reference price**; it is not applied to buildings. A building's **replacement value = construction labor value + recorded material quantities × approved unit values**. Where the material list, a quantity or an approved unit value is unavailable, the building is reported at a **labor-only valuation floor** and says so. Missing materials are never treated as zero cost, and no default ratio of labor is substituted. The 50%-of-labor sensitivity (section 4 and 8 tables) is illustrative only. The F22H takeoff valuations stay held and are not activated; Core dollar material prices (RF-07) stay a separate deficiency.
**Execution** (`python3 -I tools/integrity/property_economics.py`): with no material list the Dead Zone family house is a floor of 1525 BVU, Core $22,024, Signal Lost $37,602; a recorded line of 100 units at 2 BVU gives 1725 BVU; a list containing a line with no approved unit value gives the floor and names the missing line. No existing figure in this document changed: rents remain floors.
**Remaining dependency, not part of this procedure:** approved unit values (F22H valuations, RF-07, RF-41) are what turn a floor into a replacement value.

## 14. Core lease accounting (RF-99, Option B, author direction 2026-12-09)
Ordinary Core housing, rent and utilities are already inside the F18A lifestyle expense. An ordinary residential lease is therefore **recorded in the property record (F22A) with no second rent charge**; the reference rent of this document does **not** become an additional lifestyle expense. Owner-occupied housing creates no duplicate expense. An exceptional housing obligation is recorded and charged only when explicit existing authority applies and it is not already included in the lifestyle (F22A), and then once. No lifestyle housing percentage exists, no mortgage or property-financing mechanic is added (F18B has no real-property category, RF-95), and Signal Lost and Dead Zone have no fixed lifestyle, so this rule does not apply to them: a Signal Lost lease is charged its actual rent in dollars and a Dead Zone lease is a negotiated reference in BVU. Worked Core tenant (F18A): income $3,800, Modest lifestyle $2,600, car loan $300; the lease of any ordinary rent (reference $82.58 a month, or a quoted $1,200) leaves the remainder at **$900**, the same as without the lease. Charging the $1,200 on top of the lifestyle would give −$300, which F22A forbids.

## 15. Depreciation and upkeep reconciliation (RF-58, approved D5, 2026-12-09)
**Rule.** In the cost rent, **depreciation (value ÷ service life) funds renovation and replacement; upkeep funds routine maintenance; the 2% owner return is the owner's return.** Service lives assume the required routine maintenance is done (F22C 6c); full maintenance does not shorten a life, and depreciation and upkeep are not double-charged. This settles the question left open in section 8 and in section 12 rule 3: the two terms fund different cost kinds (F22C kinds 5 and 1), so the overlap is not a duplicate and no term is removed. The sensitivity column "rent without depreciation" in section 8 stays as a comparison only.

**Reconciled examples (formula and values unchanged).** Dead Zone family house: value 1,525 BVU, depreciation 38.1, owner return 30.5, upkeep 0 because the household maintenance allowance (F20A, N-2) funds its routine maintenance once, so the rent is 68.63. Dead Zone barn (life 40): depreciation 57.2 funds renovation or replacement, upkeep 229 funds routine maintenance, owner return 45.8; a roof renovation of the barn is a separate F22C project paid from depreciation or its own labor and parts and does not add to the 229. Core values follow the same split (barn depreciation 825.9, upkeep 3,304). No rent figure changes.

Finding RF-58 is closed by D5.

## 16. Block 2: assigned basic living replaces standardized residential rent and affordability (author direction 2026-12-09)
**Scope change.** In Signal Lost and Dead Zone a character begins with assigned housing, shelter or settlement accommodation that fits their circumstances and background. It needs no purchase, no rent, mortgage or household affordability calculation, and no routine expense tracking; basic shelter necessities are included. **Assigned housing does not confer transferable property ownership.** A character may still buy, build, expand, improve, lease or otherwise acquire property by choice through the existing procedures (F22B, F22D, F22E); that remains an ordinary voluntary campaign activity. Regional currency, barter, crafting, scavenging and trade are unchanged. Signal Lost keeps dollars only; Dead Zone is never priced from dollars. Service disruption, displacement, shortage and property loss matter only when they affect play (F22A 4, F22C).

**Obsolete as standard procedure.** The standardized Dead Zone residential rent reference (the residence rows of sections 4 and 8 and the family-house rent of sections 12 to 15) and the household affordability test of section 8 (rent share, rent plus grain, household of four) are no longer a mandatory or standard mechanic in any era. Their figures stay below as optional reference for a GM who wants an exceptional lease; no character needs them to begin play, and no source requires a lease or rent to be paid for basic housing. Non-residential and optional lease valuation is unchanged. Core housing is covered by the lifestyle (F18A section 0, section 14 here).

**Findings RF-59 and RF-60.** Both required that a Dead Zone household afford a standardized residential rent. That requirement no longer exists, so both findings are closed by this scope change (Block 2); the references that carried them are the ones named above, now marked optional.

## 17. Block 3: valuation and rent are optional detail (author direction 2026-12-09)
Replacement value, cost rent, depreciation schedules, upkeep terms, crew valuation and the financial reserve readings in this document are **optional reference** for a GM pricing an exceptional sale or lease. Standard play needs none of them: starting housing is assigned (sections 14 and 16), property is bought, built, repaired or improved as voluntary projects (F22B, F22D, F22C 6d), and no recurring property expense, depreciation or reserve is tracked. Where the optional detail is used, section 15 keeps depreciation (renovation) and upkeep (routine maintenance) distinct. No value in this document changes.
