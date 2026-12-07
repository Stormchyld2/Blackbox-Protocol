# D13 — Dead Zone BVU anchor table, methodology, salvage and merchant capacity (2026-12-06; creator rulings applied)

**Status after creator direction (2026-12-06 13:15 ET).** **K = 4 is approved as the baseline reference scale.** That approves a reference scale, not a proof that every price is balanced: individual prices stay open to the labor-day, agriculture and facilities validation. The merchant capacities 40 / 80 / 120 are approved as defaults for adjustable weekly purchasing expenditure capacity. The earlier weight-based salvage rule is **rejected** and replaced by the component-based procedure in section 3 (the numeric mapping of check degree to recovered grade in section 3 is **proposed (P)**: it uses only existing D4 grades). Every number is derived by `tools/integrity/bvu_anchors.py` and `tools/integrity/bvu_salvage.py` and pinned by tests. **Dollar prices are not used anywhere**; no software changes. **Scope: Dead Zone only.** Signal Lost keeps its era-specific dollar economy (F18, D1); nothing in this record is a shared market constant, and shared market procedures (D5) must stay currency-neutral so BVU never appears in Signal Lost.

## 1. Methodology

1. **One anchor, one scale constant.** The creator's anchor is: 1 BVU is the **reference value of a standard adult daily food ration**. A staple sale unit (a loaf of hard bread, a pound of cornmeal) is **not** thereby a nutritionally complete ration: the 1 BVU price of those units is a price anchor only. F20 keeps rations abstract (one abstract ration unit of food and one of water per character per eligible day) and adopts no real-world quantities, so this record defines no ration in pounds, tracks no calories or nutrition, and F20 daily demand is unchanged. A character who buys a staple unit for 1 BVU has bought food the GM treats as covering the abstract daily food ration only where the fiction says that unit is enough. It prices relative to the Dead Zone catalogue's own in-canon relative-value ladder (`basePoints`, "abstract effort and value bands, not currency"), which already ranks 109 shared items and 173 local items from 1 to 2,500.
2. **Scale constant K = 4 (approved baseline).** Reference BVU = catalogue points ÷ K, rounded once to the quarter-BVU (halves up). K = 4 makes the cheapest staple units (hard bread, cornmeal, grain) cost 1 BVU, so a character's daily food costs about one staple unit. K is the single adjustable parameter; section 4 shows the effect of 3, 5 and 6.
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

Reading it: a day of food ≈ 1 BVU; a hand tool 5; a first aid kit 8; a handgun 62.50; a hunting long gun 100; a farm tractor 625. Under normal market conditions (Normal, ×1.00) the 100 BVU starting funds can buy a hunting long gun (100.00), but it consumes the entire allowance; at Limited Supply (×1.25) or worse it cannot be bought, and at Surplus (×0.75) it costs 75.00. A riding horse and tack (125.00) is affordable at start only at Surplus (93.75), again using nearly everything; a farm tractor (625.00) is never affordable at start. Tools and supplies are affordable freely.

## 3. Salvage: component-based procedure (replaces the rejected weight-based fallback; framework amended 2026-12-07)

**Status.** Creator-approved framework with amendments (2026-12-07). The degree table below is the recovery framework; its specific shares and one-step damage are proposed (P) numbers for playtesting. Dead Zone only; Signal Lost never uses it.

**Rule.** Salvage never converts weight into value. Value exists only for **identified recoverable components**: each recovered unit must be an item or material that has its own reference BVU in the ladder (a catalogue entry). Unidentified scrap has no value. Unrecoverable material is worth 0.00. A merchant pays the ordinary D4 rate (75% of reference × market × grade), rounded once at the final transaction.

**Where the component list comes from.** In order: the item's catalogue component record (none exist yet); the inputs of the item's crafting recipe in `CRAFTING-RECIPES-CORE.json` (an item can yield at most its recipe inputs); components the dismantler actually identifies by an Investigation-type inspection, each of which must be a catalogue entry. The list is fixed **before** the dismantling check and records, for each line, its units and, for a functioning component, its **verified actual condition**. The check cannot add a line, add a unit, or invent a component; where no record exists the GM does not invent one: the item is worth only its own condition value, or nothing if beyond repair. Materials in the crafting material list (MAT ids) have no BVU yet; assigning reference BVUs to them and writing per-item component records are dependencies of the crafting and catalogue reconciliation (section 7).

**Recovery classes.** Reusable functioning component; ferrous; nonferrous; electronic parts; wood; textile and leather; mixed or unseparated lot (no value until separated); hazardous or contaminated (value only with the competency, tools and a safe process the canon names; otherwise 0.00; a disposal charge exists only where the setting or settlement record states one, and no default charge is canon); unrecoverable (0.00). **Fragile** classes (functioning components and electronic parts) can be damaged by extraction; **robust** classes (metals, wood, textile) cannot.

**Simplified paper procedure (use by default).**
1. List the recorded contents: component, units, class and, where relevant, verified condition.
2. The dismantler makes one check with the relevant competency and the tools the item needs. No tools or no competency: nothing is attempted and nothing is recovered.
3. The degree of the check decides three things, extraction, quantity and damage:

| Degree | Extraction | Units recovered | Fragile components |
|---|---|---|---|
| Critical failure | fails | none | destroyed |
| Failure | fails | half of each robust line, rounded down | destroyed |
| Standard success | succeeds | every recorded unit | each loses one condition step (New, Good, Fair, Poor, Damaged but Repairable; below Damaged it is destroyed) |
| Strong success | succeeds | every recorded unit | undamaged: keep their verified condition |
| Exceptional or critical success | succeeds | every recorded unit (never more than recorded) | undamaged: keep their verified condition |

4. A component recovered without damage **keeps its verified actual condition**; the check never sets a condition. A line whose record states no verified condition is valued at Poor. Robust material keeps its recorded condition (Poor if none), because extraction cannot damage it.
5. Value each recovered line: reference BVU per unit × units recovered × the condition factor of its final condition. Add them at full precision.
6. **Cap:** the total never exceeds the whole item's own reference BVU at New condition, which is what the intact item would sell for at best. This prevents artificial value creation without suppressing legitimate recovery: a functioning component of a damaged or beyond-repair item is worth its own verified condition, not the wreck's condition.
7. Offer the result to a merchant (section 5): merchant pays 75% × market multiplier, rounded once.

**Anti-exploit controls.** One dismantling per item: the record is marked dismantled, contents not recovered are lost, and a second attempt on the same item is refused. A recovered component is its own item and can be dismantled only into its own recorded contents. An item is dismantled or sold, never both, and a component and the item that contained it are never both counted. No unrecorded line, unit or material counts; a MAT material without a reference BVU is worth 0.00; unidentified or unrecoverable scrap is 0.00.

**Detailed optional procedure.** Separate checks per class (fragile components need a careful dismantle; robust classes survive rough work); time per class from the F11 work-time procedure; a processing step (cleaning, sorting, testing) per class before sale; merchant demand per class declared by the GM; repair-versus-salvage is a choice declared before work starts and cannot be reversed afterwards. The simplified cap and the degree table still apply.

**Exploit tests** (`tests/canonical-integrity-bvu-salvage.test.mjs`): inflated component lists are capped at the item; dismantling then selling parts never beats selling the intact item; a second dismantling is refused; unidentified, mixed and unsafe hazardous lots are 0.00; failed careful dismantles destroy fragile parts; a New functioning component recovered undamaged stays New and is not suppressed when the item is beyond repair.

## 4. Sensitivity of K (arithmetic only)

| K | Dead Zone kits priced | Cheapest kit (BVU) | Costliest kit (BVU) | Handgun (BVU) | Staple unit (BVU) |
|---|---:|---:|---:|---:|---:|
| 3 | 64 | 42.67 | 112.67 | 83.25 | 1.25 |
| 4 | 64 | 32.00 | 84.50 | 62.50 | 1.00 |
| 5 | 64 | 25.60 | 67.60 | 50.00 | 0.75 |
| 6 | 64 | 21.33 | 56.33 | 41.75 | 0.75 |

At K = 4 every priceable Dead Zone occupation kit costs less than the 100 BVU starting funds (kits are not deducted under D1; this checks that starting funds are never trivial or unreachable). At K = 3 the costliest kit would exceed them. Coverage gap: **57 of 121 Dead Zone kits contain items with no Dead Zone points** (archetypes missing from the Dead Zone product set); they cannot be priced until equipment and catalogue reconciliation completes.

## 5. Merchant purchasing capacity (approved defaults; administration rules)

Capacity is a **weekly purchasing expenditure capacity**, not stock, storage or wealth: the most BVU a merchant will pay out for goods in one weekly refresh. **Independent operator 40; specialist 80; chain branch 120.** Defaults are adjustable by the GM to the operating scale, settlement condition, historical availability, demand, restocking, infrastructure and resources recorded for that merchant.

Administration (normal play uses only the first two lines):
1. **One running total per active merchant**, counted in BVU actually paid after rounding. When the total reaches capacity the merchant buys nothing more until the next refresh; a final offer is cut to the quarter-BVU remaining.
2. **Refresh is the in-fiction seven-day boundary** (the F17 restock cycle), never a re-visit, re-roll or wall-clock event. Travel and waiting spend real days, fuel, fees, cargo risk and spoilage, and the arbitrage rules treat them as costs.
3. **Capacity belongs to the proprietor**, not the counter, stall, inventory record or name over the door: a merchant cannot be subdivided to multiply capacity. A chain with several branches has one capacity per branch as the supplier records already name them.
4. **A merchant may refuse any goods** it would not stock, without a roll, and may decline goods whose demand is satisfied (the GM declares satisfied demand per item type; repeated sales to satisfied demand pay nothing further).
5. Legitimate trade and arbitrage stay open: the bound in this section limits one trader per merchant per week, not the practice.

Optional detail: per-class demand, perishable demand, and separate buying and selling capacities.

**Arbitrage bound.** Buying at Surplus (×0.75) and selling to a Critical Shortage merchant (×2.00 × 0.75 = ×1.50) doubles the money on each trade. With a 40 BVU independent-operator capacity the most one trader can extract from that merchant is **20.00 BVU per week**, and only after paying for travel, tax and fees as separate charges. This is the intended brake; no multiplier changes.

## 6. Creator rulings applied (2026-12-06)

1. K = 4: **approved** as the baseline reference scale.
2. Salvage: the weight-based fallback is **rejected**; section 3 is the replacement. On 2026-12-07 the creator approved the recovery framework with amendments (verified condition retained, no automatic degradation, cap amended), applied in section 3.
3. Capacities 40 / 80 / 120: **approved** as adjustable weekly purchasing expenditure capacity with the administration in section 5.
4. Services and labor: labor-day model approved in principle (2 / 3 / 5 / 8 / 12 BVU per day, labor only); applied in the next block (`D13-LABOR-DAY-MODEL`).
5. Unspent Dead Zone starting BVU: approved as an accounting representation of tradeable wealth; applied to F18.

## 7. Dependencies still open (reported, none a creator question)

- The 57 unpriceable kits are resolved provisionally in `D13-DZ-KIT-RESOLUTION-2026-12-06.md` (S3c now FLAG, all 121 kits priced); confirmation of nine functional equivalents and ingesting the nine archetypes into the Dead Zone product set remain.
- Reference BVUs for crafting material ids (MAT-001..085) and a component record per catalogue item.
- Labor-day reconciliation with F11, services and agriculture.
- No stock quantity is derived from prices anywhere.
