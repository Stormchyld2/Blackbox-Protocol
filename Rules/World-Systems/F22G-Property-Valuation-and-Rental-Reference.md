# F22G — Property valuation and rental reference procedures (PROPOSED)

Status: **Proposed (P), not canonical.** The Core wage mapping was approved as a provisional wage reference on 2026-12-09 (DR-12, Option B). The rent procedure was approved provisionally by the author on 2026-12-09 (DR-11, Option B): all values and formulas are preserved, it is not economically validated or balanced, and the findings in section 8 are unresolved. Developed under the author's decision of 2026-12-07 that rejected the universal lease formula (price / 120 months + upkeep) in F22B. It supplies standardized valuation and rental **reference procedures** for review, so that rent and value do not depend on arbitrary GM pricing. Reproduce with `python3 -I tools/integrity/property_valuation.py`. Parameters marked P are assumptions for approval. No dollar is converted to BVU and no BVU to dollars.

## 1. What this covers and what it keeps
Purchase, rental, lease, custody, cooperative ownership, labor agreements and recognized claims all remain (F22B section 2, F22E). **Core** transactions are in dollars. **Signal Lost** uses dollars where a market works, and agreements, custody and emergency allocation where it does not. **Dead Zone** uses claims, custody, barter, labor, cooperative ownership and negotiated leases (leases are allowed). The procedures below give a **reference** the parties can start from or the GM can check a price against; any agreed price, a recorded sale or a settlement ruling takes precedence.

## 2. Inputs, each from a recorded source
- **Labor:** hours from F22D (era-adjusted for mechanization), valued at the mixed crew wage (15% lead, 35% skilled, 50% general labor).
- **Wage by era:** Dead Zone uses the approved BVU scale 2, 3, 5, 8, 12 per 8-hour day. Core and Signal Lost use the F18A net monthly income bands read as a dollar wage (monthly income divided by 21.7 working days; the mapping of levels to bands is P: level 1 bottom of Entry, 2 Entry midpoint, 3 Skilled, 4 Experienced, 5 Senior midpoint). It is a net take-home reference; employer cost is not modelled.
- **Materials:** a separate term, quantity times unit value, from F18 quotes (Core, Signal Lost) or the approved Dead Zone framework (BVU). Unit values for construction materials do not exist yet (construction materials block), so every value below is a **labor-only lower bound**, and a sensitivity column adds materials at 50% of labor (illustration only).
- **Condition:** 1.00, 0.85, 0.65, 0.40, 0.20 (F18 factors).
- **Location and demand:** the approved F18C market states 0.75, 1, 1.25, 1.5, 2.
- **Upkeep:** F22C, 10% of construction labor hours a year, labor only.
- **Capacity:** F22F installed units; **productive capacity** limits what a tenant can bear.
- **Land:** Dead Zone cultivated land has a use value from yield (section 5). Core and Signal Lost land has no procedure here: its value is a recorded quote or comparable sale in the property record.

## 3. Wages used
| Level | Core $ per day | Dead Zone BVU per day | Core blended $ | Dead Zone blended BVU |
|---:|---:|---:|---:|---:|
| 1 | 101.38 | 2 | 110.60 | 2.50 |
| 2 | 119.82 | 3 | 113.37 | 2.65 |
| 3 | 172.81 | 5 | 127.77 | 3.30 |
| 4 | 264.98 | 8 | 160.14 | 4.45 |
| 5 | 414.75 | 12 | 214.87 | 6.10 |

## 4. Valuation and rental reference
**Replacement value** = (mixed-crew labor value + materials) × condition. **Cost rent per year** = (replacement value × (1 / service life + owner return) + annual upkeep) × market state. Service life: timber frame 40 years, masonry or mortar 60, earthen 30, concrete 80 (P). Owner return 2% a year (P). **Reference rent** = the cost rent, limited for a productive facility to **25% of the annual productive value** of its installed capacity (stations × 266 usable days × the level III wage; P). Where that ceiling is below the cost rent, the facility cannot be leased on a commercial basis and the realistic arrangement is custody, cooperative ownership or a labor agreement. A purchase price is the replacement value; a lease or rent is the reference rent. No formula divides price by a fixed number of months.

| Facility | Core labor value $ | Core rent $/yr | Core rent with materials sensitivity | DZ labor value BVU | DZ rent BVU/yr | DZ with materials sensitivity | DZ rent in level III worker-days (share of usable days) |
|---|---:|---:|---:|---:|---:|---:|---|
| family house | 22024 | 3193 | 3689 | 1525 | 221 | 255 | 44.2 (0.17) |
| kitchen or restaurant | 39644 | 5418 | 6144 | 2745 | 375 | 425 | 75.0 (0.28) |
| barn | 33036 | 4791 | 5534 | 2288 | 332 | 383 | 66.4 (0.25) |
| industrial hall | 198218 | 26264 | 29485 | 13725 | 1818 | 2041 | 363.6 (1.37) |
| workshop | 22024 | 3010 | 3413 | 1525 | 208 | 236 | 41.6 (0.16) |

Condition 0.65 lowers the rent by about 11%; the market state 1.5 raises it by 50%. The industrial hall serves 24 worker-stations, so its rent is shared among its workers or a cooperative; one tenant household cannot bear it.

## 5. Dead Zone land use value
A cultivated acre yields about 576 net rations in the F20A mix (60% grain, 20% potatoes, 20% beans). A landlord share of 25% (P) gives a use value of **144 BVU per acre per year** at 1 BVU per ration. This is high next to the wage scale (a field laborer earns 3 BVU a day) because one ration is the unit of both: the wage scale and the ration anchor imply that land is worth far more than labor. This is reported, not resolved; the share is the adjustable parameter.

## 6. Findings
1. Core labor-only rents are far below real-world market rents because land and materials are omitted. For Core and Signal Lost the reference is a **floor**; a quoted or comparable rent governs where one exists.
2. Dead Zone rent for a house is 44.2 level III worker-days a year (0.17 of usable days) before land and materials, within the tenant burden the F22B validation used (45% of usable days for a house).
3. Materials unit values are the main missing input; the materials block supplies them.
4. The 25% ceiling and the service lives are assumptions; the examples show the ceiling does not bind for a three-station workshop and the hall.

## 7. Open decisions
Approve or change the service lives, the owner return, the 25% ceiling, the 25% landlord share, the Core wage mapping, and whether land in Core and Signal Lost needs its own procedure. Validation is on residential, commercial, agricultural and industrial examples above; the author's review is requested before anything is approved.

## 8. Author decision DR-11 and recorded findings (2026-12-09)
**Decision (Option B, provisional).** The rent procedure of section 4 is kept with every value and formula unchanged: reference rent = min(cost rent, 25% of productive value); cost rent = (value × (1 / service life + 2%) + upkeep) × market state; lives 40, 60, 30 and 80 years; upkeep, depreciation, materials assumptions and example inputs as written. No revised rent, affordability threshold, alternative cap or economic mechanic is added. It is **provisionally approved, not economically validated, balanced or publication-ready**. Reproduce the figures below with `python3 -I tools/integrity/rent_reference_review.py`.

**Rent examples and the productive-value cap** (Core in dollars a year, Dead Zone in BVU a year):

| Facility | Era | Cost rent | Productive value | 25% cap | Reference rent | Cap binds | Margin (cap minus cost rent) |
|---|---|---:|---:|---:|---:|---|---|
| family house | Core | 3,193 | not defined | not defined | 3,193 | not evaluated | not applicable |
| family house | Dead Zone | 221 | not defined | not defined | 221 | not evaluated | not applicable |
| kitchen or restaurant | Core | 5,418 | not defined | not defined | 5,418 | not evaluated | not applicable |
| kitchen or restaurant | Dead Zone | 375 | not defined | not defined | 375 | not evaluated | not applicable |
| barn | Core | 4,791 | not defined | not defined | 4,791 | not evaluated | not applicable |
| barn | Dead Zone | 332 | not defined | not defined | 332 | not evaluated | not applicable |
| industrial hall | Core | 26,264 | 1,103,219 | 275,805 | 26,264 | no | 249,541 (10.5 times) |
| industrial hall | Dead Zone | 1,818 | 31,920 | 7,980 | 1,818 | no | 6,162 (4.4 times) |
| workshop | Core | 3,010 | 137,902 | 34,476 | 3,010 | no | 31,466 (11.5 times) |
| workshop | Dead Zone | 208 | 3,990 | 998 | 208 | no | 790 (4.8 times) |

**Why the cap never binds.** Productive value is defined only for facilities with a workshop function (stations × 266 days × the level III wage). That is 3 of the 14 mapped facilities (workshop, office, industrial hall) and 2 of the 5 examples; for the family house, kitchen and barn it is not defined, so no cap is evaluated and the reference rent equals the cost rent. For the three facilities where it is defined the cap is 3.8 to 11.5 times the cost rent (cap to cost rent: workshop / Core 11.5; workshop / Dead Zone 4.8; office / Core 9.0; office / Dead Zone 3.8; industrial hall / Core 10.5; industrial hall / Dead Zone 4.4), and still at least 1.9 times at the highest F18C market state (x2). The cap would bind only if the installed worker-stations were fewer than the reciprocal of that ratio of the current count. The result therefore comes from the definition (a narrow productive value) and from the structure (rent per station is a small fraction of 25% of a full year's level III wage), not from one example input. The cap and its definition are not changed.

**Materials.** F22G adds materials at 50% of labor as a sensitivity only. F22H (Proposed, not approved) takes off the Dead Zone family house at 3300 BVU of materials, or 1800 without building wire, which is 2.16 and 1.18 times the labor value of 1525 BVU. Effect on the Dead Zone family house cost rent (labor-only 221 BVU a year):

| Materials assumption | Materials BVU | Share of labor | Cost rent BVU a year | Change from labor-only |
|---|---:|---:|---:|---:|
| F22G sensitivity (50% of labor) | 762 | 0.50 | 255 | +15.4% |
| F22H materials without wiring | 1800 | 1.18 | 302 | +36.7% |
| F22H materials with wiring | 3300 | 2.16 | 369 | +67.0% |

No F22H ratio is substituted: F22H is Proposed, its take-off exists only for the family house and only in Dead Zone BVU, and Core has no dollar material prices (RF-07), so no Core comparison is possible. Labor-only rents are floors.

**Upkeep and depreciation.** Cost rent adds three terms to the value: straight-line depreciation (value ÷ service life), the 2% owner return, and annual upkeep (F22C, 10% of construction labor hours). The service lives carry no stated assumption about maintenance, and F22C has no end-of-life event for a facility maintained in full, so it is not established whether depreciation and upkeep fund the same deterioration and replacement or separate costs. Terms and sensitivity (the last column shows the rent if the depreciation term overlapped upkeep; it is not a change to the rule):

| Facility | Era | Life (years) | Depreciation | Owner return | Upkeep | Depreciation share | Upkeep share | Rent without depreciation |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| family house | Core | 40 | 550.6 | 440.5 | 2202 | 17.2% | 69.0% | 2642.5 |
| family house | Dead Zone | 40 | 38.1 | 30.5 | 152 | 17.3% | 68.9% | 182.5 |
| kitchen or restaurant | Core | 60 | 660.7 | 792.9 | 3964 | 12.2% | 73.2% | 4756.9 |
| kitchen or restaurant | Dead Zone | 60 | 45.8 | 54.9 | 274 | 12.2% | 73.1% | 328.9 |
| barn | Core | 40 | 825.9 | 660.7 | 3304 | 17.2% | 69.0% | 3964.7 |
| barn | Dead Zone | 40 | 57.2 | 45.8 | 229 | 17.2% | 69.0% | 274.8 |
| industrial hall | Core | 80 | 2477.7 | 3964.4 | 19822 | 9.4% | 75.5% | 23786.4 |
| industrial hall | Dead Zone | 80 | 171.6 | 274.5 | 1372 | 9.4% | 75.5% | 1646.5 |
| workshop | Core | 60 | 367.1 | 440.5 | 2202 | 12.2% | 73.2% | 2642.5 |
| workshop | Dead Zone | 60 | 25.4 | 30.5 | 152 | 12.2% | 73.1% | 182.5 |

**Affordability (Dead Zone, one level 1 worker, full employment).** Sources: wages 2, 3, 5, 8 and 12 BVU a day (approved), 266 usable paid days a year (F20A), rent of the family house 221 BVU a year (section 4), grain 1.33 BVU per ration at 365 rations per person per year (486.67 BVU). Earnings, rent and grain are all annual figures, so the periods are compatible, and the worker is the same. The household is **not** the same: the rent is for the family house, which houses 5 persons, while the grain is for one person. For one level 1 worker the reported figures reproduce:

| Level | Annual earnings | Rent | Grain for one person | Combined | Residual BVU |
|---:|---:|---:|---:|---:|---:|
| 1 | 532 | 41.5% | 91.5% | 133.0% | -175.67 |
| 2 | 798 | 27.7% | 61.0% | 88.7% | 90.33 |
| 3 | 1,330 | 16.6% | 36.6% | 53.2% | 622.33 |
| 4 | 2,128 | 10.4% | 22.9% | 33.3% | 1420.33 |
| 5 | 3,192 | 6.9% | 15.2% | 22.2% | 2484.33 |

At level 1 the combined burden is 133.0% of earnings, a shortfall of 33.0% before any other expense. For one earner feeding a household of four the grain alone is 365.9% of earnings and with the house rent 407.5%. The failure is documented as it stands; no subsidy, extra income, wage change, alternative food price or other mechanism is assumed. Levels 2 to 5 pass for one person; the table does not claim any household is typical.

**Findings (RF-56 to RF-61, all unresolved for final publication review):** RF-56 the productive-value cap never binds and is defined for 3 of 14 facilities; RF-57 materials are understated and the F22H reconciliation is unresolved; RF-58 possible upkeep and depreciation overlap (up to 17.3% of the rent); RF-59 Dead Zone housing rent is 41.5% of a level 1 worker's full earnings; RF-60 rent plus grain for one person is 133.0% of full level 1 earnings (a different household basis for rent and grain); RF-61 the Core wage mapping repeats the level 1 and 2 inversion (RF-32) in dollars.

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

Levels 1 and 2 share the Entry band: level 1 takes its bottom ($2,200) and level 2 its midpoint ($2,600), a premium of $18.44 a day (18.2%). Every monthly figure matches the stated rule against the F18A band (Skilled 3,000 to 4,500 gives 3,750; Experienced 4,500 to 7,000 gives 5,750; Senior 7,000 to 11,000 gives 9,000). **Rounding:** no source states a convention. The tool rounds to cents with the language default (half to even). No value lies on a half-cent boundary and half-up rounding gives identical results, so the ambiguity changes nothing today. The blended Core wages (110.60, 113.37, 127.77, 160.14, 214.87) and the family house Core rent (3193) are unchanged.

**Occupational income versus competency levels.** F18A section 2 says to use the band row that matches the occupation, experience and place, not the occupation title alone; its bands are net take-home pay for occupations, and Entry includes part-time and gig work. No canonical rule authorizes converting an occupational band into the wage of a competency level I to V, or says that the five levels correspond to five bands. The conversion is F22G's own assumption.

**Signal Lost.** F18C states only that prices, funds, wages and purchases stay in dollars as in F18; F18A section 4 gives Signal Lost no income ladder (prices use F18C market states, dollars only). No source sets Signal Lost wages independently of Core or says the Core bands apply. F22G applies the Core wages to Signal Lost without an adoption rule. No inflation, scarcity or emergency adjustment is added.

**Working days.** The divisor of 21.7 days a month is 260.4 days a year (about a five-day week, 260 ÷ 12 = 21.67). The 266 usable days of F20A are 365 × 6/7 × 85% = 265.93, rounded to 266 (six working days in seven, 15% lost to weather, illness and travel), which is 22.1667 days a month. The difference is 5.6 days a year (2.15%). They are different assumptions made for different purposes (paid days implied by monthly pay, and usable agricultural days), not a reconciled pair. Effects: construction labor cost is hours ÷ 8 × the daily wage and does not use a day count, so replacement values and rents are unaffected. The F22G productive value multiplies the Core level III wage by 266 days, giving $45,967 a year against $45,000 implied by the monthly income (+2.15%); that ceiling never binds (RF-56). Neither divisor is replaced.

**Findings (RF-62 to RF-68, all unresolved for final publication review):** RF-62 occupational income used as a competency-level wage with no conversion authority (blocking for wage-system validation); RF-63 levels 1 and 2 share one band and differ only by the bottom or midpoint rule; RF-64 Signal Lost wages have no independent source or adoption rule (blocking); RF-65 21.7 versus 266 working days; RF-66 the 21.7 divisor has no canonical source and F18A bands include part-time work; RF-67 no rounding convention is stated; RF-68 F18A bands are 2026 US single-adult levels adjusted by a GM local factor that F22G does not apply.
