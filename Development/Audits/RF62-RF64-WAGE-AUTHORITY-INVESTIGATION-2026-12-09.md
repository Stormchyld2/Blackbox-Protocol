# RF-62 and RF-64 wage authority investigation (2026-12-09)

Status: **investigation and decision proposals, not canon, not approved** (as written). Authorized by the author on 2026-12-09 (investigation and proposals only). **Outcome:** the author approved Option B for both findings on 2026-12-09 and they were implemented in F22G 9a; RF-62 and RF-64 are closed and 15 blocking findings remain. The text below is the investigation as it stood before that decision. Tool: `python3 -I tools/integrity/wage_authority_review.py` (read-only; also checks that every quoted source statement below still exists).

## 1. The two findings, as recorded

- **RF-62** (F22G 9, DR-12; source authority; Blocking, property chapters, blocks wage-system validation): "occupational take-home income (F18A bands) is used as a competency-level wage with no canonical conversion authority; no rule says the five levels correspond to five bands".
- **RF-64** (F22G 9, DR-12; era applicability; Blocking, Core and Signal Lost property chapters, blocks wage-system validation): "Signal Lost wages have no independent canonical source and no adoption rule: F18C says only that wages stay in dollars, F18A section 4 gives Signal Lost no income ladder, and F22G applies the Core wages".

Related, not in this phase: RF-63 (levels 1 and 2 share the Entry band), RF-65 (21.7 against 266 days), RF-66 (the 21.7 divisor has no source), RF-67 (rounding), RF-68 (F18A local factor).

## 2. Canonical wage-source inventory by era

| Era | Source | What it establishes | Authority class |
|---|---|---|---|
| Core | F18A 1 to 2 | Five lifestyle costs and five **net monthly take-home** income bands, matched to occupation, experience and place, "not the occupation title alone"; Entry includes part-time and gig work | approved calibration, playtest pending |
| Core | F18A 4 | one campaign-wide local factor adjusts the ladder | approved |
| Core | F18 | Core and Signal Lost labor "stays in dollars"; no dollar wage per competency level is given | approved |
| Core and Signal Lost | **F22G 2, 3, 9 (DR-12, Option B, 2026-12-09)** | daily wage = band monthly income / 21.7: 101.38, 119.82, 172.81, 264.98, 414.75 for levels 1 to 5 | **provisional, Proposed**; F22G itself says the level-to-band mapping is its own assumption |
| Core | F23A | hireling price is a ratio (0.5, 1, 2) to the hirer's own daily earning, "not a universal daily wage table" | approved, ratio only |
| Core, Signal Lost | F22B 3, F22C | construction labor "at the occupation wage"; maintenance stays in dollars | proposed; does not define the wage |
| Signal Lost | F18 and F18C scope | prices, funds, wages and purchases stay in dollars; **no wage values** | approved |
| Signal Lost | F18A 4 | no automatic grant, no fixed lifestyle cost; prices use F18C market states | approved |
| Signal Lost | DESIGN-NOTES 7.2 | labor value comes from the F18 employment record; "example local rates as illustrations only"; no replacement $2,500 grant | approved 2026-11-25 |
| Signal Lost | DESIGN-NOTES stages | unpaid workers are an expected condition (utilities and services degrade); no rate, probability or wage consequence stated | approved description |
| Dead Zone | F18, D13 | labor baselines 2, 3, 5, 8, 12 BVU per labor day by the competency level the work requires | approved; never derived from dollars |

**Distinctions.** Approved canon: F18A bands, F18 dollar labor, F18C dollars, Dead Zone baselines. Provisional: the F22G wage formula and its level mapping (DR-12). Examples: F18A section 3 remainders and the property worked tables. Not authority: the tests that pin the DR-12 values (section 6).

## 3. RF-62: reproduced Core conversion (`wage_authority_review.py`)

| Level | Band row used | Monthly net | / 21.7 | Mapped wage |
|---:|---|---:|---:|---:|
| 1 | Entry, bottom | 2,200 | 101.3825 | 101.38 |
| 2 | Entry, midpoint | 2,600 | 119.8157 | 119.82 |
| 3 | Skilled, midpoint | 3,750 | 172.8111 | 172.81 |
| 4 | Experienced, midpoint | 5,750 | 264.9770 | 264.98 |
| 5 | Senior, midpoint | 9,000 | 414.7465 | 414.75 |

1. **Gross, net or other.** F18A states net take-home pay. The wage is therefore a net reference; an employer's cost (tax, benefits, overhead) is not modelled and no source gives a gross-up. Using it for construction labor cost (F22B, F22G) understates an employer's outlay by an unstated amount. Each 10% of employer cost added raises the Core family house labor-only value by 10.0% (22,024 to 24,226); the 10% is an illustration, not a proposal.
2. **Monthly to daily.** Divide by 21.7 (F22G 2; the divisor has no source of its own, RF-66). 21.7 x 12 = 260.4 days a year; it equals a five-day week (260 / 12 = 21.67).
3. **260.4 against 266.** The 266 usable days are F20A's agricultural allowance: 365 x 6/7 x 85% = 265.93. The 21.7 divisor says how many paid days a monthly salary covers; 266 says how many days a Dead Zone worker has available for work. They answer different questions, are used in different places (21.7: the Core and Signal Lost reference wage; 266: F20A, the F22G productive-value ceiling, and the Dead Zone shared budget of 159.6), and are **not a contradiction in purpose**. The only place both meet is the F22G productive-value ceiling, which multiplies a monthly-derived wage by 266: level III annual earnings are 45,000 on 260.4 days and 45,967 on 266 (+2.15%); that ceiling never binds (RF-56).
4. **Imported assumptions.** The 266 and 159.6 figures are Dead Zone agricultural; none is used in the Core wage conversion. The only cross-era import is the F22D crew mix (15% lead, 35% skilled one level lower, 50% level 2) in the blended wage; it is a construction assumption, not a wage assumption.
5. **Mapping of levels to bands.** F18A attaches bands to occupations and experience. Nothing says competency level I to V equals Entry to Senior. The current mapping uses the Entry band twice (level 1 bottom, level 2 midpoint) and never uses Top; levels 2 to 5 take the midpoints of Entry, Skilled, Experienced and Senior. Dead Zone shares no such structure: its level ratios to level 1 are 1.00, 1.50, 2.50, 4.00, 6.00; Core's are 1.00, 1.18, 1.70, 2.61, 4.09.
6. **Affordability examples.** The F22G Dead Zone affordability tables use BVU and the 159.6-day budget (RF-86). The Core rent figures are labor-only lower bounds (family house $266 a month against level 1 net $2,200); they are not affordability claims. Level 1 net $2,200 is 15.4% below the Modest lifestyle ($2,600) and above Poverty ($1,400); this follows from F18A, not from F22G.
7. **Rounding.** The tool rounds half to even; F18C rounds halves up. No value sits on a half-cent boundary, so both give the same table today.

### Competing interpretations, numerically

| Interpretation | L1 | L2 | L3 | L4 | L5 | Core family house, labor only (820 h) | Change |
|---|---:|---:|---:|---:|---:|---:|---:|
| Current (DR-12) | 101.38 | 119.82 | 172.81 | 264.98 | 414.75 | 22,024 | 0.0% |
| Divisor 266 / 12 (22.1667) | 99.25 | 117.29 | 169.17 | 259.40 | 406.02 | 21,560 | -2.1% |
| Divisor 260 / 12 (21.67) | 101.54 | 120.00 | 173.08 | 265.38 | 415.38 | 22,057 | +0.1% |
| One band per level (Entry, Skilled, Experienced, Senior midpoints; Top floor 11,000) | 119.82 | 172.81 | 264.98 | 414.75 | 506.91 | 31,529 | +43.2% |
| Level k takes the floor of band k | 101.38 | 138.25 | 207.37 | 322.58 | 506.91 | 26,451 | +20.1% |
| Employer cost +10% (illustrative) | 111.52 | 131.80 | 190.09 | 291.47 | 456.22 | 24,226 | +10.0% |

## 4. RF-64: Signal Lost inheritance and override analysis

1. **Which Core wage rules apply.** Nothing in F18, F18A, F18C or DESIGN-NOTES names a Signal Lost wage. F18 and F18C say wages stay in dollars; F18A 4 says to use F18C market states for prices; DESIGN-NOTES 7.2 says labor value comes from the F18 employment record and any example rates are illustrations only. F22G applies the Core table to Signal Lost without saying so in an approved source.
2. **Explicit overrides.** None. No Signal Lost rule overrides Core compensation or the F18A bands.
3. **Emergency conditions.** The stage description says workers go unpaid and services degrade; the F18 employment record (GM) already controls availability. No rule links the crisis to a wage rate or payment reliability.
4. **Examples without authorization.** The only Signal Lost wage figures are the Core table values as applied in F22G (a Proposed document). No other source quotes a Signal Lost wage.
5. **Mechanism.** Nominal dollars. F18C market states (x0.75 to x2, crisis x3 or x10) change the price of goods, not wages or earnings.
6. **Conflicts.** None with approved Signal Lost conditions. One consequence: a nominal wage against a price scaled by the market state loses purchasing power at x1.25 or above (level 1 wage-to-price ratio 0.80 at x1.25, 0.50 at x2); the document does not say whether that is intended.

Signal Lost family house (hours x0.70 per DR-07; same wage): 1,400 hours, labor-only $37,602 against Core $22,024. No wage conversion is involved.

## 5. Cross-system impact (direct mathematics only)

| Area | Direct consequence of changing the Core or Signal Lost wage by x % | Notes |
|---|---|---|
| Construction labor, replacement value | proportional (+x %) | per-hour cost = wage / 8; no day count |
| Property rents (F22G, DR-11) | proportional to replacement value and F22C upkeep | family house Core rent 3,193 a year at the current table |
| Productive-value ceiling (RF-56) | proportional; the ceiling never binds | uses 266 days |
| Hireling pay (F23A) | none | a ratio to the hirer's own earning |
| F18A lifestyle remainders and F18B financing | none | they use the F18A monthly figures, not the daily wage |
| Dead Zone (BVU wages, RF-70, RF-86) | none | no dollar-to-BVU conversion exists or is proposed |
| Era transitions | none | nothing converts between eras (F22B 4, F22C) |
| Goods and services (F18, F18C) | none | prices are not derived from wages |

Speculative and not computed: any effect on market prices, employment availability or settlement behavior.

## 6. Verification, and tests that pin assumptions without canonical authority

Reproduced with the tool and with independent arithmetic. Tests that enforce the DR-12 values (they are evidence of DR-12, not of F18A authority for the mapping): `canonical-integrity-wage-mapping-review.test.mjs` (the level-to-band table and 21.7), `canonical-integrity-property-valuation.test.mjs` (wage per day 101.38), `canonical-integrity-rent-reference-review.test.mjs` (rent ceiling with 3750 / 21.7 x 266), `canonical-integrity-wage-food-review.test.mjs`. None was changed. Coverage note: no test checks that F22G and F18C agree on rounding (half to even in the tool, halves up in F18C); no value is affected today. The mutation suite was not touched.

## 7. Decision matrix: RF-62

| Option | Authority | Proposed rule | Numerical effect | Era | Dependencies | Risks | Recommendation |
|---|---|---|---|---|---|---|---|
| **A. Keep the DR-12 formula as a named provisional reference** | DR-12 (approved provisional) | wage = F18A net monthly figure of the mapped band / 21.7; table 101.38 to 414.75 stays P | none | Core, Signal Lost | none | RF-62 stays open until the mapping is approved as more than provisional | fallback |
| **B. Approve the five wage values as the authoritative reference table (recommended)** | missing author decision; F18A cited as calibration | state the five values as an author-approved **reference wage by competency level**, derived from F18A as calibration (level 1 Entry floor, levels 2 to 5 Entry, Skilled, Experienced, Senior midpoints); say the figures are net take-home; state that 21.7 (paid days implied by monthly pay) and 266 (F20A usable days) answer different questions; round to cents, halves up (F18C) | none | Core, Signal Lost | F22B, F22G, F22D labor cost | still not playtested; level 1 and 2 share the Entry band (RF-63) | **recommended: fewest new numbers (zero), closes the missing conversion authority** |
| C. Align the divisor to 266 / 12 | none | replace 21.7 | -2.1% wages and rents | Core, Signal Lost | DR-11 rents, F22G, tests | mixes a pay-period convention with an agricultural allowance; changes approved DR-11 and DR-12 values | not recommended |
| D. One band per level | none | levels 1 to 5 take Entry to Top | +43.2% house labor | Core, Signal Lost | all Core labor, rents | Top band is unbounded; changes every wage | not recommended |
| E. Add an employer-cost factor | none (no source) | gross up by a stated percentage | +x% (10% gives +10.0%) | Core, Signal Lost | all labor | invents a tax and benefit rate | not recommended |

## 8. Decision matrix: RF-64

| Option | Authority | Proposed rule | Numerical effect | Era | Dependencies | Risks | Recommendation |
|---|---|---|---|---|---|---|---|
| A. Leave implicit | F18, F18C ("stay in dollars") | no statement | none | Signal Lost | none | RF-64 stays open: no adoption rule | no |
| **B. Inherit the Core reference wage table in nominal dollars, with the GM's F18 employment record able to set any other wage (recommended)** | F18 and F18C (dollars), DESIGN-NOTES 7.2 (employment record, examples only), RF-62 table if approved | "Signal Lost uses the Core reference wage table in dollars as its default; no automatic scaling, inflation, scarcity or emergency adjustment; where the GM's employment record states a wage, that wage applies" | none | Signal Lost | F22B, F22G (no change to values) | wages do not track F18C prices; purchasing power falls with market state (0.80 at x1.25, 0.50 at x2) unless the GM records different wages; the GM override is unbounded unless the author sets a bound | **recommended: fewest unsupported assumptions** |
| C. Scale wages by the F18C market state | none | wage = Core wage x state factor | level 1: 76.04, 101.38, 126.73, 152.07, 202.76 at x0.75 to x2 | Signal Lost | F18C, F22G | assumes wages track prices; no source says so; creates a wage rule per market | not recommended |
| D. Separate Signal Lost wage framework | none | new table | new numbers | Signal Lost | everything | explicitly forbidden unless the author supplies the numbers | not recommended |

## 9. Proposed wording, **not approved**

RF-62 (Option B): "**Reference wage by competency level (Core and Signal Lost; Proposed).** The daily reference wage for work requiring competency level I to V is $101.38, $119.82, $172.81, $264.98 and $414.75 (net take-home pay for an eight-hour day). They are calibrated to the F18A net monthly income ladder (level I the bottom of Entry, levels II to V the midpoints of Entry, Skilled, Experienced and Senior) divided by 21.7 paid days a month, rounded to cents, halves up. Employer cost, tax and benefits are not modelled. The 21.7-day month describes paid days implied by monthly pay and is separate from the 266 usable days of F20A. The F18A local factor applies once to the table, not per item."

RF-64 (Option B): "**Signal Lost wages.** Wages stay in dollars (F18). Signal Lost uses the reference wage table above as its default. No inflation, scarcity or emergency adjustment is applied automatically. Where the GM's employment record states a wage for a position, that wage applies."

## 10. Questions for the author

1. RF-62: approve Option B (the five values as a Proposed reference table with the wording above), keep Option A, or choose another? Is "net take-home" the intended basis for labor cost?
2. RF-62: confirm 21.7 and 266 stay separate by purpose (no change to either).
3. RF-62: adopt F18C's halves-up rounding for wages (no value changes)?
4. RF-64: approve Option B (inherit nominal Core wages, GM employment record may set others) or another option?
5. RF-64: is a bound on GM wage discretion wanted? If yes, give the number; none exists in canon and none was invented.
6. RF-64: is falling purchasing power in higher-priced Signal Lost markets (0.80 at x1.25, 0.50 at x2) intended, or should the GM be told to record adjusted wages?

**Stop.** Nothing was implemented. RF-62 and RF-64 stay Blocking pending explicit approval.
