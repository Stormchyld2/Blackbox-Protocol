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
4. **Production from completed work.** The cultivated area is split by the F20A diet shares; required field-days by quarter are the F20A figures; production is the net yield of the area the completed work supports: the fraction min(completed field-days / required, one worker-quarter capacity of 39.8 days a field worker / peak quarter requirement). Inadequate labor therefore reduces the worked area; it never yields unlimited production (the labor-supported-area rule, approved 2026-12-09, section 13).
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
The affordability analyses (DR-04, DR-26, DR-13) let a level 1 earner be paid for 266 days. F20A leaves a working member 159.6 productive days after the 40% household share. At that limit a level 1 earner is paid 319.2 BVU, buying 239.4 rations, and the 266-day figures overstate by 1.67 times. The DR-13 comparison of a farm worker's year with a wage worker's 266 paid days is the same inconsistency: with the same 159.6 days the farm return is **24.2 times** the wage, not 14.5. This was recorded as a blocking finding when found; the affordability calculations were corrected in section 14 (2026-12-09). Section 11 verifies the meaning of 159.6 and the shared budget; section 12 reassesses RF-70.

## 8. Economic integration
Verified unchanged by the tests: the 1 BVU ration anchor, wages of 2, 3, 5, 8 and 12 BVU, crop yields, the F22G land value (144), the 25% share, construction labor costs, DR-11 rents, equipment and kit values. New data fields the cycle needs: the household record, the settlement plot record, the employment record, and a seller stock record for purchased food (RF-89).

## 9. Findings and remaining dependencies
**Closed by this implementation (procedure implemented, tested and executable for divisible rations):** RF-75, RF-76 (availability record), RF-77, RF-79, RF-80, RF-81, RF-82, RF-84, RF-85. **Retained:** RF-70 (closed 2026-12-09 as an accepted design decision; the disparity is a production comparison, not income), RF-83 (narrowed to RF-87 and RF-90), RF-78, RF-22 and the other affordability findings. **New:** RF-86 shared time budget against 266 paid days (blocking); RF-87 yield from incomplete labor; RF-88 indivisible units and rounding; RF-89 no settlement food stock record; RF-90 competencies not used by any rule for field work; RF-91 only the annual cycle is defined; RF-92 no priority between households competing for a plot. The household-production mechanics are **not** complete: passing tests shows structure, not that landless, tenant or mixed households are playable.

## 10. Approval questions
1. ~~Confirm the labor-supported-area reading in step 4 (RF-87).~~ **Approved 2026-12-09; see section 13.**
2. A rounding rule for indivisible units when splitting food or the tenant share (RF-88).
3. ~~Whether a household's 40% household share is per working member (F20A) or per household~~ **Decided 2026-12-09 (RF-93): per working member, as F20A states; see section 11 (household work basis).**
4. A recorded stock of food for sale in settlements (RF-89).
5. ~~Whether competencies G-011 to G-018 should affect field labor (RF-90)~~ **Decided 2026-12-09: only in GM-adjudicated agricultural tasks; see section 13.**

## 11. Shared annual labor budget (RF-86, verified 2026-12-09)
Proposed procedure and verification only; F20A is unchanged and no value, wage, yield or acreage was altered. Tool: `tools/integrity/labor_budget.py`.

**Meaning of 159.6.** F20A section 1 gives a working member about 266 usable worker-days a year, about 40% (106.4) to household work, and about 160 productive worker-days (159.6) for everything else. 159.6 is what is left for all productive work (field, paid, crafting, construction, livestock, trade). It is not a seasonal limit and not a paid-work allowance. The seasonal limit is separate: 39.8 field-days in each of three growing quarters (119.4 a year at most). F20A does not define paid-work days at all.

**Shared budget rule (already executed by the ten-step cycle).** Each working member has 266 days. Household work (106.4 a member) and the household's 60 maintenance days are charged first; field days, paid days and any other labor draw from the remainder; no member's total exceeds 266 and no day is counted twice. Wage income exists only for paid days actually assigned inside the budget (and the GM's availability record, section 3 and RF-76). Field production is the yield of the area completed field days support.

**Three separate quantities.**
- **A. Food-based acreage.** F20A ration-share sizing (562.9 net rations an acre) is unchanged. For a household of four (1,460 rations) it is 2.59 acres with no purchases, 2.17 acres if one earner is paid 159.6 days (239 rations bought), and 1.88 acres only if the earner is paid 266 days (399 rations bought).
- **B. Agricultural labor.** F20A defines it: field worker-days an acre of 7.0 (grain), 23.8 (potatoes) and 14.8 (beans), 11.30 on the 60/20/20 ration split. That is 21.2 field-days for 1.88 acres and 29.3 for 2.59 acres. Acreage can therefore be converted to field days with no new conversion. Not defined: yield from incomplete labor (RF-87), competency effects (RF-90), and whether household work is charged per worker or per household (RF-93).
- **C. Available household labor.** Each worker's own 266 days, less household work, with the seasonal field limit and condition multipliers (1.25 / 1.00 / 0.60 / 0.20). Nobody is invented.

**The 1.88-acre example is not executable as stated.** Paying the earner 266 days, charging two members' household work (212.8) and 60 maintenance days and 21.3 field days requires 560.1 days against 532 available (28.1 short), even if the other worker carried all the household work. The earlier conditional table (106.4 "remaining employment", 425.6 combined, 159.6 excess) is **not supported**: 106.4 is household work, not remaining paid employment, and 159.6 is productive days after household work, not agricultural labor. Source-based: one worker paid 266 days plus 21.2 field days is 287.2 days, 21.2 over the budget (127.6 over with household work).

**Five scenarios** (four persons, two working members; level 1 wage 2 BVU; grain 1.3333 BVU a ration):
1. One worker paid 266 days: no field time exists, household work (106.4) is left undone, wage 532 BVU. Whole household, both paid: 259.2 paid days (159.6 and 99.6 after 60 maintenance), 518.4 BVU, 388.8 rations, deficit 1,071, no production.
2. Full agricultural commitment, no paid jobs assumed: 2.59 acres, 29.3 field days, production 1,460, surplus 0, 229.9 days unallocated. One worker alone: field work for 1.88 acres is 21.2 days, leaving 138.4 days (78.4 after maintenance).
3. Mixed, non-overlapping: A paid 159.6 days (319.2 BVU, 239.4 rations); B farms 2.17 acres (24.5 field days); production 1,220.6; 75.1 days unallocated; surplus 0. One worker doing both, 1.88 acres: paid 78.4 days, wages 156.7, food 1,176, deficit 284; 2.59 acres: paid 70.3 days, surplus 103.
4. Three workers, five persons (1,825 rations): A and B paid 159.6 days each (638.4 BVU), C farms 2.39 acres (27.0 field days), 72.6 days unallocated.
5. Seasonal limit: six tenant acres, one farmer: 67.8 field days needed against 119.3 a year, peak quarter 4.87 days an acre against 39.8, so one farmer can work at most 8.17 acres by season (8.81 by annual budget). Production 3,377, tenant obligation 844.

**Answers.** 1.88 acres is a correct food requirement only under the unsupported assumption of 266 paid days; with 159.6 paid days it is 2.17 acres and with 1.88 acres the household is short 162 rations. It is feasible for one worker as farmer, is not feasible with 266 paid days, and is feasible alongside paid work only at 159.6 paid days or fewer. Multiple workers make it feasible provided each keeps their own budget. Executing the cycle needs no missing mechanic beyond RF-76 (GM availability record, implemented), RF-87, RF-90 and RF-93. The acreage, wages and yields were not changed.

**Household work basis (RF-93, approved 2026-12-09).** The 40% household-work share is applied **per working member** to that member's own 266 days (106.4 days), as F20A states. A household's capacity is the sum of independent member budgets (two members: 532 available, 212.8 household work, 319.2 productive; three: 798, 319.2, 478.8). The 40% is never applied a second time to a household total, and a day charged to household work cannot also be field or paid time. Preserved: 266 and 159.6 under the stated assumptions. No value changed; RF-86 stays blocking until the shared labor model is executable end to end.

## 12. RF-70 reassessment against the corrected time basis (2026-12-09)
Comparable measures (level 1 wage 2 BVU a day, grain 1.3333 BVU a ration, 25% landlord share, ration-share mix, 11.30 field days an acre): net rations per field day 49.8 (24.9 times the wage for the same day); tenant keeps 37.3 (18.7 times); landlord receives 12.4 (6.2 times). Same-budget year (159.6 days): owner farm net 5,943 against a 319.2 BVU wage budget is 18.6 times; tenant 4,457 is 14.0 times. The earlier 14.5 times compared net output of 159.6 field days with 266 paid days (different periods); equal-days comparison is **24.2 to 24.9 times**. So correcting the time basis materially changes the ratio and **does not remove the disparity**; the cause is still unresolved because F20A does not allocate net product among labor, land, tools, capital and risk, and the price of marketable surplus is undefined. RF-70 was then **accepted 2026-12-09 as an economic design decision (Option A)**: the ratios are a production comparison, not an income comparison (F20A 9a, F20B 1); nothing is rescaled.

## 13. Partial labor and competencies (RF-87 and RF-90, approved 2026-12-09)
Tool: `tools/integrity/partial_labor.py`. No yield, field-day figure, wage, price or capacity value is altered.

**Labor-supported-area rule (RF-87).** Agricultural production is limited to the acreage the completed field labor supports. Supported fraction = the least of 1, completed field-days divided by required field-days (F20A: 11.30 an acre on the 60/20/20 split), and 39.8 field-days a field worker divided by the peak-quarter requirement. Production is the unchanged F20A net yield of the supported acreage (562.9 net rations an acre on the ration-share mix, condition multipliers as declared). Yield per acre is **not** reduced a second time: incomplete labor reduces area, never yield per supported acre.
- **Worked example.** 2.59 acres need 29.3 field-days. With half completed (14.7 days) the supported fraction is 0.500, supported area 1.30 acres, production 730 rations against 1,460; a quarter of the labor supports 0.65 acres (365); no labor, no production. Ten acres, one farmer: 113.0 days required, but the peak-quarter capacity supports only 0.817 (8.17 acres, 4,598 rations); with two farmers all 10 acres are supported (5,629).
- **Rounding.** Supported acres are shown to 0.01 acre and production to 0.1 ration. Nothing is rounded inside the calculation; the cycle's existing rounding-down of food quantities is unchanged.
- **One day, one use.** A day assigned to one plot is not available to another plot, and a day assigned to a paid position is not a field day; a member whose assignments plus household work exceed 266 days is rejected for that member (a member assigned 150 field and 100 paid days is rejected and none of those days counts).
- **Not defined (RF-94).** The rule uses the annual total with the peak-quarter capacity limit; it does not track which quarter the completed days were worked in.

**Competencies (RF-90).** Competencies G-011 to G-018, DZ-G-011 to DZ-G-014 and G-199 apply to GM-adjudicated agricultural tasks only (a specific difficult task, such as treating a blight or diagnosing soil), resolved with the existing competency mechanics and common I to V rubric. They give no automatic yield bonus, labor-speed multiplier, acreage increase or penalty, and the F20A reference production, field-day figures and this procedure stay competency-neutral.

## 14. Affordability on the shared labor budget (RF-86 correction, 2026-12-09)
Tool: `tools/integrity/labor_ledger.py`. No wage, yield, price, acreage productivity, annual labor budget, household-work percentage, land value, landlord share or construction cost was changed. The correction replaces the 266 paid days that earlier affordability tables allowed with the budget F20A already fixes.

**Rule.** For each working member, paid days + field days + other productive days <= **159.6** (266 usable days less 106.4 household work, charged once per member, RF-93). The household's 60 maintenance days are other productive days. No day is counted twice. Paid days exist only as the GM's employment record allows (default zero, section 2); the 159.6 is a ceiling, not a wage entitlement, and never proof that work exists.

**Root cause.** The affordability tools read the 266 usable days as the paid-day maximum, although 106.4 of them go to household work before any paid or field work. The same overstated figure (1.67 times) sat under the DR-04 grid, the F20B results, the F22G affordability table, the household production examples and the F20C worked examples.

**Tables corrected** (each now uses 159.6 paid days at most): DR-04 analysis and `DZ-FOOD-AFFORDABILITY.proposed.json`; F20B sections 3 and 4; F22G affordability table and findings RF-59 and RF-60; household production examples A to E; F20C B1 and B2 figures; F22B lease validation shares and the F22G rent share (0.28 of productive days for the reference house rent). Level 1 earnings are 319.2 BVU (not 532), 239.4 rations a year at grain 1.3333 BVU; one level 1 earner covers 16.4% of a household of four's grain (27.3% at 266 days); a level 1 worker cannot feed even one person from paid work (152.5%); the closing acreage for the verification case is 2.17 (ration share; 2.12 acre share), not 1.88. Not changed, and why: the RF-70 comparison (section 12, a separate finding); a workshop's productive value in F22G (a station staffed by workers, not one worker's household budget).

**Eight scenarios** (four persons, level 1 wage 2 BVU, grain 1.3333 BVU, 25% tenant share in kind; days placed in quarters illustratively; employment records are illustrations, the default is zero):

| Scenario | Persons | Workers | Productive days each | Paid | Field | Other | Allocated | Acres available / cultivated | Supported production | Wage BVU | Food needed | Produced (net of tenant share) | Purchased | Surplus or deficit |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 1 one-worker paid-only household | 4 | 1 | 159.6 | 99.6 | 0.0 | 60.0 | 159.6 | 0.00 / 0.00 | 0.0 | 199.2 | 1460.0 | 0.0 | 149.4 | -1310.6 |
| 2 two-worker paid-only household | 4 | 2 | 159.6 | 259.2 | 0.0 | 60.0 | 319.2 | 0.00 / 0.00 | 0.0 | 518.4 | 1460.0 | 0.0 | 388.8 | -1071.2 |
| 3 farming-only household | 4 | 2 | 159.6 | 0.0 | 29.3 | 60.0 | 89.3 | 2.59 / 2.59 | 1460.0 | 0.0 | 1460.0 | 1460.0 | 0.0 | 0.0 |
| 4 mixed paid employment and farming | 4 | 2 | 159.6 | 159.6 | 24.5 | 60.0 | 244.1 | 2.17 / 2.17 | 1220.6 | 319.2 | 1460.0 | 1220.6 | 239.4 | 0.0 |
| 5 tenant farming household | 4 | 2 | 159.6 | 0.0 | 39.1 | 60.0 | 99.1 | 3.46 / 3.46 | 1946.7 | 0.0 | 1460.0 | 1460.0 | 0.0 | 0.0 |
| 6 household with insufficient available acreage | 4 | 2 | 159.6 | 0.0 | 17.0 | 60.0 | 77.0 | 1.50 / 1.50 | 844.3 | 0.0 | 1460.0 | 844.3 | 0.0 | -615.7 |
| 7 household with insufficient paid employment | 4 | 2 | 159.6 | 60.0 | 0.0 | 60.0 | 120.0 | 0.00 / 0.00 | 0.0 | 120.0 | 1460.0 | 0.0 | 90.0 | -1370.0 |
| 8 household with partially completed agricultural labor | 4 | 2 | 159.6 | 0.0 | 14.7 | 60.0 | 74.7 | 2.59 / 2.59 | 730.0 | 0.0 | 1460.0 | 730.0 | 0.0 | -730.0 |

Reading the rows: 1 and 2 are paid-only (maintenance comes out of the same 159.6, so one worker is paid 99.6 days); 3 farms 2.59 acres (29.3 field-days) and needs no purchase; 4 pays one worker 159.6 days and farms 2.17 acres; 5 needs 3.46 acres so the household keeps 1,460 after delivering 486.7 (supported production is the whole harvest, 1,946.7); 6 has 1.50 acres of the 2.59 needed (deficit 615.7, spare days unallocated, no employment recorded); 7 has 60 recorded paid days (deficit 1,370); 8 completes half the field work, supports 1.30 of 2.59 acres (RF-87) and produces 730. The food-required acreage (2.59 acres for 1,460 rations) and the labor-supported acreage (what completed days support) stay separate quantities; yields were not adjusted to make any household break even. Scenarios 1, 2, 6, 7 and 8 end in deficit, which is the result of the approved values; no scenario assumes unrecorded employment.

**RF-70 effect (accepted 2026-12-09 as a design decision).** Equal-day ratios stay 24.9 times (owner) and 18.7 times (tenant); the correction removes the period mismatch that produced the earlier 14.5 and 10.9 times (159.6 field-days against 266 paid days) but does not remove the disparity, which is accepted as consistent with the subsistence economy; the ratios are a production comparison, not income (F20A 9a).

## 15. Quarterly labor ledger (RF-94, 2026-12-09)
**Ledger.** One row per worker and quarter: the quarter ceiling (39.78, F20A's about 40 field-days; there is no 39.9 convention), paid days, field days, other productive days, the plot the field days serve, field work completed and field work remaining for that quarter. Rules checked by the tool: no quarter exceeds 39.78 days; field days are zero in winter and at most 39.8 in a growing quarter; a worker's annual total is the sum of the quarters plus the residual line and at most 159.6; the **residual line** displays the 0.48 day (159.6 less four quarters of 39.78) that the quarter figure does not reach; it can hold paid or other productive days but no field days, is neither discarded nor added to capacity, and no rounding convention is created; household work is charged once (106.4); a declared annual total must equal the quarter sum; days cannot be assigned to two activities (the sum is the test); unused days do not carry between quarters; production above what the completed labor supports is refused.

**Seasonal requirements established by F20A.** Winter has no field work; spring plants and tends, summer tends and harvests grain, autumn harvests potatoes and beans (F20A 1); about 40 (39.8) field-days a member in each growing quarter; field days by crop (F20A 2) and the plant, tend and harvest shares. These give four **requirement windows**: planting (second quarter), tending (second and third quarters together; F20A states no split between them), grain harvest (third quarter), potato and bean harvest (fourth quarter). For 2.59 acres they are 8.80, 7.67, 5.61 and 7.24 field-days (29.3 in all). Winter has no window.

**Not defined (stated, not invented).** S1 deadlines inside a window and any penalty for missing one; S2 the effect of a missed window on the crop beyond the supported-area rule; S3 crop planting and harvest dates within a quarter; S4 how paid, maintenance and other days spread over quarters; S5 the difference between four quarters of 39.78 (159.12) and 159.6, shown as the 0.48 residual; S7 the seasonal allocation of tending between spring and summer (F20A gives no split, none is introduced); S6 whether unused days carry (the ledger allows no carry). None of these was assigned a value.

## 16. Seasonal labor decisions (D-94A, D-94B, D-94C; 2026-12-09)
**D-94A (approved with qualifications; implemented in `labor_ledger.py`).** Field labor counts in the quarter in which it is performed. Labor completed in a later quarter does not satisfy an earlier requirement. Supported area is the least completion across the **established** windows above (a window needs a requirement F20A fixes; quarters with no requirement never reduce it), limited by the peak-quarter field capacity (RF-87). The RF-87 rule is preserved: supported acres limit production, yield per supported acre is unchanged, and no yield penalty is added for acreage the fraction excludes. No equal quarterly requirement, crop calendar, seasonal multiplier or new labor requirement was created. The ledger records field days by quarter and by activity (planting, tending, harvest). Each ledger row is credited only to a window of its own activity whose quarters include the quarter performed; days beyond a window's requirement or outside its quarters credit nothing. A household that gives only annual field-day totals cannot show timely completion; the ledger is the procedure that supplies the credited days to the ten-step cycle (the cycle's annual-only input is retained as the earlier approximation and is not changed here).

| Case (2.59 acres, 29.3 required field-days) | Supported fraction (D-94A) | Annual rule would give | Late days the annual rule would credit |
|---|---:|---:|---:|
| on time | 1.000 | 1.000 | 0.00 |
| half of every window on time | 0.500 | 0.500 | 0.00 |
| half planted and tended, grain harvest over-done, half of the autumn harvest | 0.500 | 0.698 | 3.00 |
| all work done late (autumn harvest days only) | 0.000 | 1.000 | 22.08 |
| planting done in the fourth quarter instead of the second | 0.000 | 1.000 | 8.80 |

The annual rule never gives less than the window rule. Where they differ, the difference is the late credit, which D-94A removes.

**D-94B (not approved, 2026-12-09).** F20A does not establish an equal spring and summer split of tending, and none, 50/50 or any other percentage, is introduced. The missing seasonal allocation rule stays an unresolved RF-94 dependency (S7). D-94A does not depend on it, because tending is one two-quarter window. The ledger places tending only as far as the quarter ceiling allows (spring first, the rest in summer); that is arithmetic, not a rule. The peak-quarter capacity check (RF-87, `agri_model.labor_by_quarter`) still divides tending equally as an existing tool convention; it is not approved and is part of S7.

**D-94C (not approved as a convention, 2026-12-09).** Kept as established: 159.6 annual productive days, about 40 (39.78, shown 39.8) field-days in a growing quarter, no carry of unused days. 39.9 days a quarter is not canonical and is removed; no rounding convention is created. A quarter holds at most 39.78 days, the 0.48 residual is displayed and reconciled as its own line, and quarterly allocations never exceed a worker's annual 159.6.

**RF-94 stays open and nonblocking** until S1 to S7 are resolved.
