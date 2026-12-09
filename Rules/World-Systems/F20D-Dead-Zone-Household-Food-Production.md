# F20D Dead Zone Household Food Production Procedure (DR-26B)

Status: **Proposed (P), not canonical; provisional documentation only (DR-26B, 2026-12-09).** The design direction is approved: household food production (B2) is the preferred supplemental subsistence mechanism; B1 in-kind compensation is deferred. The steps below only compose existing approved mechanics (F20 ration, F20A crop rates, sizing, labor and shortage ledger, F18 catalogue price, the approved wage scale). **The procedure is not executable for tenants** until the tenant payment rule (RF-79) is approved, and it is not complete for any household until the open questions in section 8 are answered. No yield, consumption rate, acreage multiplier, wage, price, share, rent or kit value is changed, and no land, plot, work or food entitlement is created. Dead Zone only. Figures come from `tools/integrity/household_production.py`.

## 1. What households the procedure must cover
Households farming their own land; households cultivating a rented plot; households combining farming with paid work; landless households; and households facing seasonal shortage or interruption. **Access to a plot is permitted but not automatic or guaranteed:** it comes through the setting's existing landholding, rental, barter or settlement arrangements (F22E, F22B, F22G). No settlement is assumed to have plots, and no free land is granted.

## 2. The procedure (one year; use the F20 daily ration for shorter periods)
1. **Food requirement.** persons x 1 ration x days (F20; F20A 5). A household of four needs 1,460 rations a year.
2. **Stored food and purchases.** Subtract the household store (the F20A 5b store, which carries with a 10% loss), then the rations bought: wage income divided by the catalogue price per ration (grain 1.3333 BVU is the F20A 5d reference, not a standard), and any other confirmed source that is recorded. A level 1 earner paid for all 266 usable days earns 532 BVU, which buys 399 rations.
3. **Deficit.** need minus store minus purchases, never below zero.
4. **Planned rations.** The deficit. Where the F20A 20% planning margin is used it is stated (RF-85).
5. **Tenant obligation (not authorized, RF-79).** An owner or custodian owes none. For a tenant the harvest needed is larger by the obligation; section 5 shows the two readings that exist.
6. **Cultivated acreage.** F20A sizing (`acres_for`): the planned rations, split by the F20A diet shares, divided by each crop's net usable rations per acre (seed retention, processing and storage loss already deducted). Held acres are cultivated x 1.5 where fallow is part of the holding.
7. **Labor.** F20A field-days by quarter against the workers who farm; the household owes about 60 worker-days a year to repairs and trips; spare days remain. A paid earner's paid days are not available for field work.
8. **Year ledger.** F20A 5b: food is eaten from what exists; unmet rations are a **shortage, never a debt**; a poor year is every crop at 0.60.
9. **Shortage and insufficient land or labor.** Whatever the plan cannot cover stays unmet. Character consequences are the F20 food counters (deprived at 4, severely deprived at 7, critical at 21 counted days in Standard; Advanced adds the missing fraction), unchanged. How scarce food is shared among members has no rule (RF-82).

## 3. Verified acreage and the 1.84-acre case
Level 1 wage food: 532 BVU buys 399 rations; deficit 1061. The reported **1.84 acres** is reproduced when the 60/20/20 mix is read as shares of **acres** (575.7 net rations an acre, the basis of F22G section 5 and DR-13). F20A's own sizing reads the same weights as shares of **rations**, which gives **1.88 acres** (562.9 net rations an acre, 2.3% lower; the 25% share would be 140.7 rations, not 143.9). This procedure uses the F20A sizing and does not change the F22G figure (RF-80). 1.84 is a verification case, not a household allocation.

## 4. Worked examples (four persons; all rations)
| Example | Cultivated acres (held if fallow included) | Need met by | Spare days | Peak quarter fits |
|---|---:|---|---:|---|
| A. Owner, F20A 20% margin | 3.11 (4.67) | production 1752 | 224 | True |
| A. Owner, no margin | 2.59 (3.89) | production 1460 | 230 | True |
| B. Tenant, 25% of the harvest taken, margin (reading 1, not authorized) | 4.15 (6.23) | production 2336, tenant gives 584, keeps 1752 | 212 | True |
| B. Tenant, fixed 144 a cultivated acre, margin (reading 2, not authorized) | 4.18 (6.27) | production 2354, tenant gives 602 | 212 | True |
| C. Mixed, one level 1 earner paid 266 days, one farmer | 1.88 (2.83) | wages buy 399, farm 1061 | 78 | True |
| C. Mixed, half employment | 2.24 (3.36) | wages buy 200, farm 1260 | 74 | True |
| C. Mixed, no paid work | 2.59 (3.89) | farm 1460 | 70 | True |
| C. Mixed as a tenant, full employment, reading 1 | 2.51 (3.77) | wages 399, farm 1415, tenant gives 354 | 71 | True |
| D. Landless, one level 1 wage, no land | 0 | wages buy 399; **unmet 1061** a year | n/a | n/a |
| E. No wage and no land | 0 | nothing; **unmet 1460** a year | n/a | n/a |

**Three-year ledgers (N normal, P poor).** A (owner, margin): N: 1752 made, 0 unmet, store 263, P: 1051 made, 146 unmet, store 0, N: 1752 made, 0 unmet, store 263. B reading 1: same as A; B reading 2: N: 1752 made, 0 unmet, store 263, P: 810 made, 387 unmet, store 0, N: 1752 made, 0 unmet, store 263. C (full employment, owner): N: 1061 made, 0 unmet, store 0, P: 637 made, 424 unmet, store 0, N: 1061 made, 0 unmet, store 0.

**D and E consequences (existing rules only).** D buys 0.273 of a ration a person a day. Spread evenly, Standard mode counts every day, so the household reaches deprived on day 4, severely deprived on day 7 and critical on day 21; Advanced reaches them on days 6, 10 and 29. E, with nothing eaten, reaches the same thresholds on days 4, 7 and 21 in both modes. No emergency aid, free food or guaranteed employment is invented, and neither example succeeds.

## 5. Tenant payment: what the sources say and do not say (RF-79)
F22G section 5 defines the Dead Zone land **use value** as 25% of the net rations a cultivated acre yields in a normal year, valued at 1 BVU a ration (144 BVU). That is a **land valuation in BVU**. No source says a tenant pays it as a share of the harvest actually taken, as a fixed amount of rations or BVU a year, or in cash; when it falls due; or who bears a poor year. The two readings differ in a bad year (rations an acre, ration-share basis):

| Year | Net an acre | Reading 1: 25% of the harvest | Tenant keeps | Reading 2: fixed 144 | Tenant keeps |
|---|---:|---:|---:|---:|---:|
| Normal | 562.9 | 140.7 | 422.2 | 144.0 | 418.9 |
| Poor (0.60) | 337.7 | 84.4 | 253.3 | 144.0 (42.6% of the harvest) | 193.7 |
| Failure (0.20) | 112.6 | 28.1 | 84.4 | 112.6 (the fixed 144 would be 127.9% of the harvest) | 0.0 |

**Smallest rule proposed for approval (not adopted):** a tenant delivers 25% of the net rations actually harvested on the cultivated acres, in kind, at harvest. It uses the existing 25% and no new number, needs no cash, and shares the bad-year risk. Whether fallow acres are charged, and whether the obligation falls on cultivated or held acres, is not decided (RF-72); this proposal charges cultivated acres only.

## 6. Economic integration
Unchanged and verified by the tests: the 1 BVU ration anchor; wages of 2, 3, 5, 8 and 12 BVU; crop yields and the F22G land value (144); the 25% share; construction labor costs; DR-11 rents; equipment and kit values. **New calculations or data fields the procedure needs:** a household record (persons, who farms, store, cultivated acres, tenancy terms); a settlement record of plots available for tenancy (none by default, RF-81); the price paid for bought food (RF-84); paid-work availability (RF-76).

## 7. Findings and status
RF-70 stays **blocking** (farm return against wage unreconciled); RF-76 stays **blocking** (paid-work availability undefined; every wage example assumes up to 266 paid days). RF-75 (tenant sizing) is now computed but depends on RF-79; RF-77 (access) is refined by RF-81; RF-72 (cultivated against held) applies to tenancy; RF-22 and RF-28 stand. New: RF-79 tenant payment procedure (blocking), RF-80 acreage basis, RF-81 plot availability record, RF-82 sharing scarce food among members (blocking), RF-83 household labor availability, RF-84 price of bought food, RF-85 planning margin on a deficit. No finding is closed because a design direction was approved. Passing tests shows structure; it does not show landless, tenant or mixed households are playable.

## 8. Decisions needed to make the procedure executable
1. **Tenant payment** (RF-79): approve the smallest rule in section 5, or another.
2. **Acreage basis** (RF-80): confirm F20A ration-share sizing as the procedure basis.
3. **Plot availability** (RF-81): approve that a settlement records the plots it makes available, with none the default.
4. **Sharing scarce food** (RF-82): approve a default and who decides.
5. **Household labor** (RF-83): who counts as a worker and how paid and field days overlap.
6. **Price of bought food** (RF-84).
7. **Planning margin** (RF-85).
8. **Paid-work availability** (RF-76), on which every wage example depends.
