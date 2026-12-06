# D4 — Dead Zone BVU economy: reconciliation and paper procedure (2026-12-06)

**Status.** Creator-approved decisions (2026-12-06). Implementation and verification are **pending**. This file is the audit-side record and a draft procedure. It is not yet an owner rule document and does not override F18, F18A or GM-10 until the creator approves the merge of its procedure into them.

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
| Positive 0.05 | 0.05 | 0.25 |
| Zero | 0 | 0.00 |

The 3 BVU item is illustrative only, not a catalogue price.

## 4. Reconciliation: conflicts with existing canon

| # | Existing canon | Conflict with D4 | Needed ruling |
|---|---|---|---|
| R1 | F18 and F18A line 51 (SL and DZ): scarcity plentiful ×1, short ×2–5, scarce ×5–20; GM-10 repeats this and says Dead Zone uses barter and local accounting | D4 sets Dead Zone multipliers to ×0.75–×2.00. The two ranges cannot both apply. Proposed reading: D4 governs Dead Zone, and the ×2–5 / ×5–20 ranges remain Signal Lost only. | Confirm that reading. |
| R2 | `settlement-pricing.proposed.json`: quote = ceil(basePoints × settlement category factor/100 × localScale); factors 85–115 per settlement; the F18A "single campaign-wide local factor" | These are a second, per-settlement price modifier. If the settlement factor and the D4 market state both apply, scarcity is counted twice. | Choose: D4 market states replace settlement factors, or factors only set which state applies. Until then the two must not both be applied. |
| R3 | F18 quotes in integer smallest units, rounding at quote stage | D4 rounds once at the final transaction, in 0.25 BVU steps | Confirm D4 supersedes for Dead Zone BVU. |
| R4 | F20 and GM-09: 1 ration unit per character per day; a retail package is not a ration | Consistent with 1 BVU = one daily food ration. Water is a separate ration line, and D4 says nothing about its price. | Confirm whether 1 BVU covers food only (decision 1 says food). |
| R5 | `basePoints` (6 to 2,500 across 631 products): "abstract effort/value bands, not currency, no USD exchange rate" | The product points cannot be read as BVU. No automatic conversion is allowed, so these values are not prices. | Creator supplies or approves a BVU pricing method (section 5). |
| R6 | Commercial vs functional condition (MARKETPLACE-OPERATIONS) | D4's five valuation grades need the mapping in section 2 | Confirm mapping and the Good/Fair split. |
| R7 | F18 resale/barter section (owner-approved 2026-12-03) | Overlaps D4 decision 4 (75%) | Read the 2026-12-03 text against D4 before merging it into the owner file. |

## 5. Not done, and why

- **Reference prices.** The creator gave no method for the ~631 products, 176 local items and services. Inventing prices is new numeric canon, so none are assigned. Next step: the creator supplies anchor prices (food rations, water, a few tools and weapons) or approves a derivation method, then the full table can be produced and checked.
- **Purchasing power, equipment affordability, agricultural economics, crafting profitability:** BLOCKED until prices exist. Starting funds for SL and DZ are also undefined (scenario S3b).
- **Merchant transaction and exploit checks:** the arithmetic can be checked now, without prices (section 6).

## 6. Exploit findings from the approved arithmetic (no number changed)

1. **Free round trips on tiny items.** Anything whose exact buy price is at or below about 0.375 BVU costs 0.25, and the merchant also pays 0.25, so the character loses nothing on a buy-and-sell loop. Larger items always lose at least about 25%. Effect is small, but it gives a free repeat transaction.
2. **Splitting.** Ten items each worth 0.05 BVU sell for 0.25 each, 2.50 BVU in total, if sold one at a time, but 0.50 BVU as one transaction. Needs a ruling on whether the transaction is the single sale or the whole lot, with a "total per visit" rule most likely.
3. **Cross-market arbitrage.** Buying in a Surplus market (×0.75) and selling to a merchant in a Critical Shortage market (×2.00 × 0.75) returns a 100% margin on a New item (7.50 paid, 15.00 received for a reference price of 10). Travel cost and risk are the only limit. This follows from the approved multipliers, so I am flagging it as a design observation for playtesting, not changing any number.

## 7. Questions for the creator

1. R1 and R2: D4 replaces the scarcity ranges and settlement factors for Dead Zone?
2. Section 5: anchor prices or a derivation method?
3. Section 2: confirm the condition mapping and say how Good and Fair are chosen.
4. Section 6: should the minimum transaction apply per item or per sale, and is cross-market arbitrage intended?
