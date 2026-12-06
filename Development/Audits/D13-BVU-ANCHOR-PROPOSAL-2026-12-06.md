# D13 — Dead Zone BVU anchor table, methodology, salvage and merchant capacity (proposal, 2026-12-06)

**Status: PROPOSED for single creator review. Not approved canon.** Every number below is derived by `tools/integrity/bvu_anchors.py` and pinned by `tests/canonical-integrity-bvu-anchors.test.mjs`. Built on the approved D4/D13 decisions recorded in `D4-DEAD-ZONE-BVU-ECONOMY-2026-12-06.md`. **Dollar prices are not used anywhere** and no software changes.

## 1. Methodology

1. **One anchor, one scale constant.** The creator's anchor is: 1 BVU = one standard adult daily food ration. F20 keeps rations abstract and adopts no real-world quantities, so this proposal does not define a ration in pounds. It prices relative to the Dead Zone catalogue's own in-canon relative-value ladder (`basePoints`, "abstract effort and value bands, not currency"), which already ranks 109 shared items and 173 local items from 1 to 2,500.
2. **Scale constant K = 4 (proposed).** Reference BVU = catalogue points ÷ K, rounded once to the quarter-BVU (halves up). K = 4 makes the cheapest staple units (hard bread, cornmeal, grain) cost 1 BVU, so a character's daily food costs about one staple unit. K is the single adjustable parameter; section 4 shows the effect of 3, 5 and 6.
3. **Same ladder for everything.** Local goods, shared equipment and (later) services use the same points, so relative values stay consistent with the data the catalogue already carries. Market state (D4) and condition (D4) then apply on top; no other price modifier exists.
4. **No dollar basis.** Core retail prices are never consulted.
5. **Services and labor** are not priced here (no points exist for them); they need the same ladder extended by the creator or a labor-day rule (open item).

## 2. Anchor table (31 anchors, K = 4)

| Item | Sale unit | Catalogue points | Reference BVU |
|---|---|---:|---:|
| Hard bread | each | 4 | 1.00 |
| Cornmeal | lb | 4 | 1.00 |
| Flour | lb | 5 | 1.25 |
| Dried beans | lb | 5 | 1.25 |
| Eggs | dozen | 8 | 2.00 |
| Goat milk | US qt | 5 | 1.25 |
| Clean water | US qt | 2 | 0.50 |
| Firewood | lb | 1 | 0.25 |
| Charcoal | lb | 4 | 1.00 |
| Copper wire | ft | 4 | 1.00 |
| Bandages | each | 2 | 0.50 |
| Batteries | lot of 4 | 20 | 5.00 |
| Candles (pack) | each | 8 | 2.00 |
| Work gloves | each | 12 | 3.00 |
| Utility knife | each | 12 | 3.00 |
| Water bottle or bladder | each | 20 | 5.00 |
| Claw hammer | each | 20 | 5.00 |
| Shovel | each | 20 | 5.00 |
| Machete | each | 20 | 5.00 |
| First aid kit | each | 32 | 8.00 |
| Multitool | each | 32 | 8.00 |
| Wool blanket | each | 32 | 8.00 |
| LED flashlight | each | 40 | 10.00 |
| Backpack 40 L | each | 50 | 12.50 |
| GMRS handheld radio pair | pair | 64 | 16.00 |
| Bow | each | 80 | 20.00 |
| Protective vest | each | 250 | 62.50 |
| Handgun | each | 250 | 62.50 |
| Long gun (hunting) | each | 400 | 100.00 |
| Riding horse and tack | each | 500 | 125.00 |
| Farm tractor | each | 2500 | 625.00 |

Reading it: a day of food ≈ 1 BVU; a hand tool 5; a first aid kit 8; a handgun 62.50; a hunting long gun 100; a farm tractor 625. The 100 BVU starting funds (D1) buy tools and supplies freely but cannot buy a long gun, horse or vehicle at start.

## 3. Salvage (proposed rule)

A **Beyond repair** item is salvage only (D4). Proposed value: for each material or component the catalogue or a recipe lists for the item, its reference BVU from this ladder (materials such as firewood, charcoal, copper wire, fasteners) times the Poor-condition factor **0.40**; where no components are listed, the item's weight in pounds times the lowest materials rate in the ladder (firewood, 0.25 BVU per pound) as generic scrap. A merchant then pays 75% of that value under the ordinary D4 rule, rounded once at the final transaction. No new numeric constant is introduced: 0.40 and 0.25 are existing values from D4 and the ladder. Items with no weight or components are worth 0.00.

## 4. Sensitivity of K (arithmetic only)

| K | Dead Zone kits priced | Cheapest kit (BVU) | Costliest kit (BVU) | Handgun (BVU) | Staple unit (BVU) |
|---|---:|---:|---:|---:|---:|
| 3 | 64 | 42.67 | 112.67 | 83.25 | 1.25 |
| 4 | 64 | 32.00 | 84.50 | 62.50 | 1.00 |
| 5 | 64 | 25.60 | 67.60 | 50.00 | 0.75 |
| 6 | 64 | 21.33 | 56.33 | 41.75 | 0.75 |

At K = 4 every priceable Dead Zone occupation kit costs less than the 100 BVU starting funds (kits are not deducted under D1; this checks that starting funds are never trivial or unreachable). At K = 3 the costliest kit would exceed them. Coverage gap: **57 of 121 Dead Zone kits contain items with no Dead Zone points** (archetypes missing from the Dead Zone product set); they cannot be priced until equipment and catalogue reconciliation completes.

## 5. Merchant capacity and weekly refresh (proposed defaults)

A merchant buys at most a fixed value of goods per weekly refresh and then declines further purchases until the next refresh (no price decay, no extra bookkeeping beyond one running total per merchant). Proposed capacities in BVU of offers paid per week: **independent operator 40; specialist 80; chain branch 120**. Dead Zone supplier records already name the operating form. A merchant also will not buy goods it would not stock; refusal is allowed without a roll.

**Arbitrage bound.** Buying at Surplus (×0.75) and selling to a Critical Shortage merchant (×2.00 × 0.75 = ×1.50) doubles the money on each trade. With a 40 BVU independent-operator capacity the most one trader can extract from that merchant is **20.00 BVU per week**, and only after paying for travel, tax and fees as separate charges. This is the intended brake; no multiplier changes.

## 6. Decisions requested

1. Approve or change **K** (proposed 4).
2. Approve, change or reject the salvage rule (section 3).
3. Approve or change the capacities 40 / 80 / 120 BVU per week.
4. Decide how services and labor are priced (extend the ladder, or a labor-day rule).
5. After approval I apply the table to the Dead Zone catalogue and re-run scenario S3c.
