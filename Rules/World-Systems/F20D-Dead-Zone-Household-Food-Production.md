# F20D Dead Zone Household Food Production Procedure

Status: **Proposed (P), not canonical; rules approved by the author (DR-26C, 2026-12-09), verification and open dependencies below.** The eight household-production rules are approved and implemented here as an ordered yearly cycle. The document stays Proposed because the dependencies in section 9 are unresolved and no human playtest has been run. The cycle composes existing mechanics (F20 ration, F20A crop rates, ration-share sizing, field labor by quarter, household share, maintenance days, the 5b shortage ledger and 10% carry loss, F20 food counters, the F18 catalogue price, the approved wage scale and the 25% landlord share). No yield, ration requirement, acreage multiplier, wage, price, share, rent or kit value is changed. B1 in-kind compensation is deferred. Dead Zone only. Figures come from `tools/integrity/household_cycle.py`.

## 1. Time period and units
The cycle is **one year** (365 eating days; F20A's 266 usable days a working member). Quantities are rations (F20: 1 ration a person a day) and BVU. Calculations keep exact fractions; nothing is rounded for play. Opening resources come only from the previous cycle's carry-forward, so nothing is counted twice (section 4, step 10).

## 2. Records
- **Household record.** Members, which of them are **working members**, each member's ration requirement (default 1 a day), the store, money in BVU, owned acres (a basis of holding under F22E), and any tenancy. A working member is one the household or its controlling player declares able to work under the existing character and condition rules; no age rule, competency modifier or productivity bonus exists here.
- **Settlement plot record (RF-81).** The GM records for each plot: settlement, cultivated acres, access or eligibility conditions, occupancy (which household holds how many acres) and the tenant obligation. **Default available plots: zero** unless the GM or established campaign data records them. One acre has one occupant: a request larger than the free acres is refused, so the same acreage is never allocated twice. Which household obtains a plot is decided by the landlord or the settlement authority under F22E and F18 negotiation; the record only enforces one occupant per acre (RF-92). No settlement-wide land supply is invented, and a tenant never owns or is given the plot.
- **Employment record (RF-76).** The GM records for each work source: employer, positions, wage a worker-day in BVU, days of work, the dates it is available and when it expires, and the workers assigned. **Default paid work: zero.** F26 already says the GM establishes eligibility, duration and compensation for ordinary employment and F23A records a hire as an F18 obligation; the software job-board default does not create Dead Zone jobs. No guaranteed job, automatic daily earnings or employment probability exists.
- **Time budget.** Each working member has 266 usable days. F20A charges 40% of them (106.4 days) to household tasks, leaving **159.6 productive days**, from which the household's 60 maintenance days, field work and paid work are all assigned. A member cannot be assigned more days than the budget: overlapping paid and agricultural time is refused (RF-83).

## 3. Rules approved in DR-26C and where they apply
1. **Tenant payment (RF-79).** A tenant delivers **25% of the net rations actually harvested** on the tenant acres, **in kind**, at harvest. The share is applied only after the net harvest is known; no harvest means no payment; fallow is not charged separately; seed retention and processing and storage loss are already deducted in the net rations and are not deducted again from the payment. The transfer is of the same food from the tenant's lot to the landlord's lot, and the tenant keeps the rest. The 25% is adjustable and provisional; the plot record may carry a different recorded share.
2. **Acreage basis (RF-80).** F20A's ration-share sizing is the single method (section 5).
3. **Plot availability (RF-81)** and **paid-work availability (RF-76):** the records above.
4. **Scarce food (RF-82).** The household or its controlling players declare how food is distributed. With no declaration, **available food is shared equally among members, each capped at their ration requirement**, and what a capped member leaves over is shared among the others. A declaration that exceeds the food available is refused and the equal share applies. The GM adjudicates the shortages that result under the existing F20 counters and condition rules; no new starvation, injury or recovery system exists.
5. **Household labor (RF-83).** Labor comes from the working members' time budgets. Required field-days are the F20A figures by quarter; completed work is the field-days actually assigned. Production is the yield of the area the completed work supports (section 4, step 4).
6. **Purchased food (RF-84).** A household buys at the settlement or retailer catalogue price; the 1 BVU ration anchor stays a production and reference value and is **not** a retail price. A purchase needs a seller's recorded stock (F17 lot) and the currency or barter the seller accepts. If no catalogue price applies, the purchase is **not made** and the missing value is flagged.
7. **Planning margin (RF-85).** The default additional margin is **zero**. The cycle reports the actual surplus or deficit. A household may declare a reserve or planning target; it is a target, not food, and is compared with the physically carried store only.

## 4. The household cycle (in order)
1. **Members and needs.** need = sum of members' ration requirements for the year (a household of four needs 1,460).
2. **Land, stocks and employment.** Land: owned acres plus tenant acres allocated in the plot record. Stocks: the opening store. Employment: positions recorded and open. Anything not recorded is zero.
3. **Assign non-overlapping labor.** Per working member: household tasks, maintenance, field days and paid days within the budget. An assignment that exceeds the budget is rejected for that member.
4. **Production from completed work.** The cultivated area is split by the F20A diet shares; required field-days by quarter are the F20A figures; production is the net yield of the area the completed work supports: the fraction min(completed field-days / required, one worker-quarter capacity of 39.8 days a field worker / peak quarter requirement). Inadequate labor therefore reduces the worked area; it never yields unlimited production (the yield from incomplete labor is an interpretation awaiting approval, RF-87).
5. **Tenant obligations.** Step 1 of section 3 on the tenant acres' harvest only.
6. **Wages and other confirmed resources.** Days worked in a recorded position, inside its days and expiry, at its recorded wage. Days outside earn nothing.
7. **Purchases.** Money (opening money plus wages) buys rations at the applicable price, no more than the seller has.
8. **Allocate food** (rule 4).
9. **Existing consequences.** Each member's allocation spread evenly through the year gives a daily ration; the F20 food counters (Standard: deprived 4, severely deprived 7, critical 21 counted days; Advanced adds the missing fraction) apply unchanged.
10. **Carry forward.** The unallocated food keeps for next year after the 10% carry loss; money left over carries; **unmet food is a shortage, never a debt, and is not added to next year's need**. Production, wages and purchases belong to their own cycle only.

## 5. Acreage basis and the 1.84-acre verification
F20A sizes land by dividing each crop's **share of rations** by that crop's net usable rations per acre: 562.9 net rations an acre for the 60/20/20 diet shares. The 1.84-acre figure used the same weights as **shares of acres** (575.7 net rations, the basis of F22G section 5 and DR-13); that mixed two definitions of the diet weights, and the F20A procedure is the approved sizing, so it governs. Under the verification case's stated assumptions (a household of four, a level 1 earner paid **266 days** at 2 BVU, grain at 1.3333 BVU a ration, no margin, deficit 1061 rations) F20A sizing gives **1.88 acres**; the acre-share reading gives 1.84. The F22G land value of 144 BVU is unchanged (RF-80 is recorded as closed for the procedure; the F22G figure keeps its basis). **That verification case is not feasible under the shared time budget** (RF-86): 266 paid days leave no time for household tasks. It stays as the stated-assumption reproduction.

## 6. Worked results (four persons: two working members, two others; rations a year)
| Case | Description | Production | Tenant gives | Wages BVU / bought | Eaten | Unmet | Store carried |
|---|---|---:|---:|---|---:|---:|---:|
| 1 | Owner, 3.0 acres, 40 field days | 1688.6 | 0.0 | 0.0 / 0.0 | 1460.0 | 0.0 | 205.7 |
| 2 | Tenant, 4.0 acres of a 5-acre plot, 50 field days | 2251.5 | 562.9 | 0.0 / 0.0 | 1460.0 | 0.0 | 205.7 |
| 3 | Mixed: 2.2 owned acres, earner 150 paid days at level 1, grain 1.3333 | 1238.3 | 0.0 | 300.0 / 225.0 | 1460.0 | 0.0 | 3.0 |
| 4 | Landless, earner 150 paid days at level 1 | 0.0 | 0.0 | 300.0 / 225.0 | 225.0 | 1235.0 | 0.0 |
| 5 | Landless, no work, no plot | 0.0 | 0.0 | 0.0 / 0.0 | 0.0 | 1460.0 | 0.0 |
| 6 | Owner, poor year (every crop 0.60) | 1013.2 | 0.0 | 0.0 / 0.0 | 1013.2 | 446.8 | 0.0 |
| 7 | No available plots (allocation refused) | 0.0 | 0.0 | 0.0 / 0.0 | 0.0 | 1460.0 | 0.0 |
| 8 | Job expires on day 100 (150 days assigned) | 0.0 | 0.0 | 145.8 / 109.3 | 109.3 | 1350.7 | 0.0 |
| 9 | Owner 3.0 acres, 10 field days (inadequate labor) | 498.0 | 0.0 | 0.0 / 0.0 | 498.0 | 962.0 | 0.0 |
| 10 | Tenant 4.0 acres, crop failure (every crop 0.20) | 450.3 | 112.6 | 0.0 / 0.0 | 337.7 | 1122.3 | 0.0 |
| 10b | Tenant, no field work (no harvest) | 0.0 | 0.0 | 0.0 / 0.0 | 0.0 | 1460.0 | 0.0 |
| 12 | Overlapping assignment (406 days) rejected for one member | 996.0 | 0.0 | 0.0 / 0.0 | 996.0 | 464.0 | 0.0 |

- **Case 2 against 1:** the tenant works 4.0 acres to keep 1688.6 rations, the owner 3.0 acres for the same; the landlord receives 562.9. Case 10b: no harvest, **no payment**. Case 10: 25% of 450.3 is 112.6; the tenant keeps 337.7 and is 1122.3 short.
- **Case 4 and 5:** the landless household cannot feed itself (225.0 of 1,460 with work, 0 without). At 0.154 of a ration a person a day the counters reach deprived on day 4, severely deprived on day 7 and critical on day 21 in Standard (days 5, 9, 25 in Advanced). With no work and no land the thresholds are days 4, 7 and 21. No aid, free food or guaranteed employment exists, so these households do not succeed.
- **Case 7:** a plot request with no record is refused: `no such plot is recorded (default available plots: zero)`.
- **Case 8:** the position ends on day 100, so only 72.9 of 150 assigned days are paid (145.8 BVU).
- **Case 11, competing households:** a 5-acre plot: the first household takes 4 acres; a second request for 4 acres is refused (1.00 acres free); the second household may take the remaining 1 acre; a third request is refused (0.00 free). The plot is never allocated twice.
- **Case 13, owned and tenant land together (1.0 owned acre, 2.0 tenant acres):** production 1688.6; the share is taken from the tenant acres' harvest only: 25% of 1125.7 is 281.4 rations, not 25% of the whole harvest.
- **Case 14, seller's stock limits a purchase:** the earner's 300 BVU would buy 225 rations, but the seller holds 100, so 100 are bought, 166.7 BVU is carried and 1,360 rations stay unmet.
- **Overlap (case 12):** one member assigned field and paid days beyond the 266-day budget is rejected; that member's work is not counted.
- **Explicit distribution:** with 844.3 rations available, a declared split (365, 365, 100, 0) is honored; the equal default gives 211.1 each.
- **Two cycles:** cycle 2 opens with cycle 1's closing store (205.7) and gets only its own production (1688.6); available 1894.4, store carried 390.9. Nothing is counted twice.
- **Reserve target:** case 1 declares a target of 300; the store carried is 205.7, so the target is not met; a target is never food.

Conservation holds in every case (opening store + production - tenant share + purchases = eaten + unallocated), and no store, unmet or money figure is negative.

## 7. Time-budget finding (RF-86)
The affordability analyses (DR-04, DR-26, DR-13) let a level 1 earner be paid for 266 days. F20A leaves a working member 159.6 productive days after the 40% household share. At that limit a level 1 earner is paid 319.2 BVU, buying 239.4 rations, and the 266-day figures overstate by 1.67 times. The DR-13 comparison of a farm worker's year with a wage worker's 266 paid days is the same inconsistency: with the same 159.6 days the farm return is **24.2 times** the wage, not 14.5. This is recorded as a blocking finding; nothing was changed.

## 8. Economic integration
Verified unchanged by the tests: the 1 BVU ration anchor, wages of 2, 3, 5, 8 and 12 BVU, crop yields, the F22G land value (144), the 25% share, construction labor costs, DR-11 rents, equipment and kit values. New data fields the cycle needs: the household record, the settlement plot record, the employment record, and a seller stock record for purchased food (RF-89).

## 9. Findings and remaining dependencies
**Closed by this implementation (procedure implemented, tested and executable for divisible rations):** RF-75, RF-76 (availability record), RF-77, RF-79, RF-80, RF-81, RF-82, RF-84, RF-85. **Retained:** RF-70 (blocking; the farm-return discrepancy is not resolved and RF-86 changes its basis), RF-83 (narrowed to RF-87 and RF-90), RF-78, RF-22 and the other affordability findings. **New:** RF-86 shared time budget against 266 paid days (blocking); RF-87 yield from incomplete labor; RF-88 indivisible units and rounding; RF-89 no settlement food stock record; RF-90 competencies not used by any rule for field work; RF-91 only the annual cycle is defined; RF-92 no priority between households competing for a plot. The household-production mechanics are **not** complete: passing tests shows structure, not that landless, tenant or mixed households are playable.

## 10. Approval questions
1. Confirm the labor-supported-area reading in step 4 (RF-87).
2. A rounding rule for indivisible units when splitting food or the tenant share (RF-88).
3. Whether a household's 40% household share is per working member (F20A) or per household, since it fixes the paid days a worker can have (RF-86).
4. A recorded stock of food for sale in settlements (RF-89).
5. Whether competencies G-011 to G-018 should affect field labor (RF-90); none is assumed.
