# F22B lease formula validation (2026-12-07)

Status: **validation findings only; F22B stays Proposed and its lease formula is NOT approved** (author decision: defer approval until construction costs, annual upkeep, property valuation and material availability reconcile). Reproduce with `python3 -I tools/integrity/lease_validation.py`; verified by `tests/canonical-integrity-lease-validation.test.mjs`. Inputs are all Proposed: F22D hours, F22C annual upkeep (10% a year), F22B formula (monthly lease = monthly upkeep + purchase price / 120 months), plus the approved Dead Zone labor wages. No price anchor is created.

## 1. Examples (Dead Zone, BVU, new condition)
Replacement cost is **labor only at the competency V wage of 12 BVU per 8-hour day**, so it is a lower bound and an upper-bound wage mix; materials and land have no BVU value and are excluded.
| Kind | Facility | Hours | Replacement (BVU, labor only) | Monthly upkeep | Monthly lease | Lease if worn (0.65) | Upkeep share | Annual lease / replacement | Level III tenant: labor days a month | Share of 22 usable days |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Residential | Family house | 2,000 | 3,000 | 25.00 | 50.00 | 41.25 | 50% | 20.0% | 10.0 | 45% |
| Commercial | Kitchen or restaurant | 3,600 | 5,400 | 45.00 | 90.00 | 74.25 | 50% | 20.0% | 18.0 | 81% |
| Agricultural | Barn | 3,000 | 4,500 | 37.50 | 75.00 | 61.88 | 50% | 20.0% | 15.0 | 68% |
| Industrial | Industrial hall | 18,000 | 27,000 | 225.00 | 450.00 | 371.25 | 50% | 20.0% | 90.0 | 406% (needs a crew) |
The tenant columns use an illustrative level III worker (approved wage 5 BVU a day) and the Proposed F20A figure of about 22 usable worker-days a month. They are a reader, not a rule.

## 2. Findings
1. **The formula cannot tell the four uses apart.** Lease is a constant 20% of replacement cost a year (10% price recovery over 10 years plus 10% upkeep) for every facility. Demand, income, location and use never enter it, so a barn and a restaurant of equal hours cost the same.
2. **Upkeep is exactly half of every lease** under the annual 10% interval. Under the old monthly interval it would have been about 92%.
3. **Residential is heavy.** A level III worker pays about 10 labor days a month, 45% of their usable days, for a family house. The lease of a restaurant (81%) or barn (68%) exceeds what one worker can pay and needs revenue from a team. This suggests the 120-month divisor, or the use of level V wages for the whole replacement cost, overstates rent; neither is changed here.
4. **Replacement cost is a lower bound.** Materials (about 3,450 reference softwood packages of framing alone for one house) and land have no BVU value, so true prices are higher and the share of the tenant's time is understated.
5. **Core and Signal Lost cannot be validated.** There is no approved dollar wage, no building-material quote and no land price, so the formula cannot be computed in dollars. This is a registered gap, not a pass.
6. **No income side.** The F22A demand table gives revenue only after prices and costs are agreed, so a commercial or industrial lease cannot be tested against operating margin.
7. **Agricultural** examples exclude land: F20A holding acres have no valuation or rent.

## 3. Options for the author (none chosen)
A. Keep the formula and accept that rent depends only on build cost (simple, but residential is heavy and uses are indistinguishable).
B. Cap rent by the tenant's income or revenue, adding a use-dependent ceiling (needs an income model).
C. Change the divisor (for example 240 months) after material and land valuation exists.
D. Drop leases in Dead Zone in favor of custody and labor-paid agreements (already the normal route in F22B).

## 4. Status
F22B lease formula: **not approved, open**. It is reconsidered after material BVU valuation, land valuation and the ration BVU anchor are decided.

Update 2026-12-07 (21:57Z): the author rejected this lease formula. This validation is retained as the record of why; the replacement is F22G.

**Superseded basis (RF-86, 2026-12-09):** the usable-day shares above (for example 45% for a house) divide labor days by the 266 usable days, which include the 40% household share. Against the 159.6 productive days they are 1.67 times larger (75% for a house). The lease formula itself was rejected (DR-22); nothing here is a rule.
