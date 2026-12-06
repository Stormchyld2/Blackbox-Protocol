# D4 — Dead Zone BVU economy: reconciliation and paper procedure (2026-12-06)

**Status.** Creator-approved decisions D4 and the D13 supplement (2026-12-06). Implementation and verification are **pending**. This file is the audit-side record and a draft procedure. It is not yet an owner rule document and does not override F18, F18A or GM-10 until the creator approves the merge of its procedure into them.

## 1. Approved decisions (verbatim substance)

1. **BVU** is the canonical Dead Zone accounting unit. One standard adult daily food ration = **1 BVU**.
2. Canonical BVU reference prices will be assigned to all applicable goods and services. **Not yet assigned** (see section 5).
3. Local market multipliers: Surplus ×0.75, Normal ×1.00, Limited Supply ×1.25, Shortage ×1.50, Critical Shortage ×2.00. Unavailable items cannot be purchased.
4. Merchants buy at 75% of the adjusted market and condition value.
5. Condition valuation: New 100%, Good 85%, Fair 65%, Poor 40%, Damaged but Repairable 20%, Beyond Repair salvage only.
6. Map to the existing equipment condition mechanics; no competing condition system.
7. Quarter-BVU increments: keep full precision until the final transaction, round halves upward, minimum positive transaction 0.25 BVU.
8. The GM keeps authority to override exceptional circumstances.
9. Reconcile with the latest authoritative Dead Zone catalogues and existing market mechanics; prevent duplicate or compounded scarcity.
10. Verify starting purchasing power, equipment affordability, agricultural economics, crafting profitability, merchant transactions and exploits.
11. Paper procedures, tables and worked examples, no software.

Prohibitions: no automatic dollar-to-BVU conversion; companion software is untouched. Historical catalogue applicability is a separate pending decision.

### D13 supplement (creator, 2026-12-06)

12. The five market states replace conflicting scarcity ranges for Dead Zone; scarcity is never counted twice. Transport, tax and fees may remain as separate charges.
13. Rounding happens **once, at the final transaction**; bundles are priced at full precision and rounded as one bundle; there is **no minimum** transaction, so worthless goods may be worth 0.00 BVU.
14. Dollar prices must not be the basis of BVU prices. Prices come from about 30 anchor items, a stated methodology, salvage value derived from materials and components, and merchant capacity defaults, delivered for single creator review (not yet produced).
15. Regional-arbitrage and low-value-rounding safeguards are part of the system (section 6).

## 2. Draft paper procedure (decisions 3–8 only)

1. Find the item's BVU reference price in the reference table (section 5). **The table is not yet assigned, so this procedure is incomplete and cannot yet be run on paper.** Under the 2026-12-06 completeness principle the GM may not stand in for the missing table.
2. Pick the settlement's market state for the item. Unavailable: stop, no sale.
3. **Buying:** exact price = reference × market multiplier × quantity.
4. **Selling to a merchant:** exact offer = 0.75 × reference × market multiplier × condition factor × quantity.
5. Keep every figure at full precision. Round **once**, on the final transaction total: to the nearest 0.25 BVU, halves upward; any positive total is at least 0.25 BVU.
6. The GM may adjust parameters or override a result for exceptional circumstances, applies the same adjustment to comparable situations, and tells the players when it changes a player-facing mechanic. Overrides never replace a missing price, table or step.

Condition mapping to existing mechanics (decision 6): F17 and the catalogue already hold two separate fields: commercial condition (new/used/salvaged) and functional condition (usable/degraded/unusable); the Dead Zone catalogue carries `condition` values new (625), salvaged (3), live_asset (3). The five valuation grades are a **price descriptor only** and add no penalty or mechanic. Proposed alignment, for creator confirmation: New = new; Good and Fair = used and usable; Poor = used and degraded (existing −10); Damaged but Repairable = unusable pending an F21 repair; Beyond Repair = salvaged materials only. The split of used items between Good and Fair is not set by any existing rule and is a GM call until the creator rules.

## 3. Worked examples (computed by `tools/integrity/bvu.py`, pinned by test)

| Case | Exact | Result |
|---|---|---|
| 12 daily rations, Normal | 12 | 12.00 |
| 12 rations, Shortage | 18 | 18.00 |
| 12 rations, Critical Shortage | 24 | 24.00 |
| 12 rations, Surplus | 9 | 9.00 |
| Illustrative 3 BVU item, Fair, sold in Limited Supply (3 × 1.25 × 0.65 × 0.75) | 1.828125 | 1.75 |
| Halfway 0.375 | 0.375 | 0.50 |
| Halfway 0.125 | 0.125 | 0.25 |
| Positive 0.05 (worthless) | 0.05 | 0.00 |
| Zero | 0 | 0.00 |

The 3 BVU item is illustrative only, not a catalogue price.

## 4. Reconciliation: conflicts with existing canon (rulings from D4 and D13)

| # | Existing canon | Ruling | Remaining action |
|---|---|---|---|
| R1 | F18/F18A line 51 and GM-10: scarcity ×2–5 and ×5–20 | **Resolved by D13:** the five market states replace those ranges for Dead Zone. The ranges remain Signal Lost only until D5 supplies the Signal Lost market mechanics. | Edit F18, F18A and GM-10 when the procedure is merged into the owner files |
| R2 | `settlement-pricing.proposed.json` per-settlement factors (85–115) and the F18A campaign-wide local factor | **Resolved by D13:** no double-counting; market states replace the conflicting factors for Dead Zone. Transport, tax and fees stay as separate charges. | Classify the proposed JSON as superseded for Dead Zone pricing |
| R3 | F18 integer smallest-unit quotes | **Resolved:** Dead Zone BVU rounds once at the final transaction in 0.25 BVU steps | Note in F18 |
| R4 | F20/GM-09 ration unit | **Resolved by D13:** 1 BVU = one standard adult daily food ration. Water is not priced by this decision. | Water price belongs in the anchor table |
| R5 | `basePoints` abstract values | **Resolved by D13:** dollar prices and basePoints are not the basis. | Anchor table and methodology |
| R6 | Commercial vs functional condition | Valuation grades are a price descriptor only (section 2); no new mechanic | Creator may adjust the Good/Fair mapping |
| R7 | F18 resale/barter (2026-12-03) | Overlaps D4 decision 4 (75%); compare before merging into F18 | Merge step |

## 5. Not done, and why

- **Anchor table, methodology, salvage rules and merchant capacity defaults (decision 14).** These are new numeric canon for single creator review. They are the next deliverable and the only thing that unblocks reference prices. Not produced here, so no reference prices exist and none are assigned.
- **Purchasing power, equipment affordability, agricultural economics, crafting profitability:** blocked until the anchor table and D1 starting wealth (100 BVU Dead Zone) are applied to the catalogue.
- Starting funds for Signal Lost and Dead Zone: set by D1 (2026-12-06); scenario S3b can be re-run after D1 is merged.

## 6. Safeguards and remaining observations (arithmetic checked by test; no number changed)

1. **Free round trips on tiny items (resolved by D13 arithmetic).** With no minimum transaction, goods whose price rounds to 0.00 are free to buy and worth nothing to sell. A same-market round trip never returns more than was paid, and loses about 25% on ordinary items.
2. **Splitting (resolved by D13 arithmetic).** Ten items each worth 0.05 BVU are priced as one bundle (0.50 BVU), not 0.25 each. Selling them one at a time yields 0.00.
3. **Cross-market arbitrage (design observation, safeguard required).** Buying in a Surplus market and selling in a Critical Shortage market returns a 100% margin on a New item (cost 7.50, receipt 15.00 for reference price 10) with no cost but travel. Required safeguards: merchant capacity defaults (a merchant buys only a limited quantity per visit, to be set in the D13 anchor deliverable), transport, tax and fees kept as separate charges, no double-counted scarcity, and GM authority to adjust for exceptional circumstances. The arithmetic is unchanged; the margin is bounded by capacity and costs once those defaults are approved.

## 7. Questions for the creator

1. Review the anchor table, methodology, salvage rules and merchant capacity defaults when delivered (the next deliverable).
2. Confirm or adjust the Good/Fair condition mapping (section 2).
