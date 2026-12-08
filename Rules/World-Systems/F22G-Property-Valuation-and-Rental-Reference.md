# F22G — Property valuation and rental reference procedures (PROPOSED)

Status: **Proposed (P), not canonical.** Developed under the author's decision of 2026-12-07 that rejected the universal lease formula (price / 120 months + upkeep) in F22B. It supplies standardized valuation and rental **reference procedures** for review, so that rent and value do not depend on arbitrary GM pricing. Reproduce with `python3 -I tools/integrity/property_valuation.py`. Parameters marked P are assumptions for approval. No dollar is converted to BVU and no BVU to dollars.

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
