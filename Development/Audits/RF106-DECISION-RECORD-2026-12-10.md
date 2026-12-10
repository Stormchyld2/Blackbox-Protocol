# RF-106 decision record (2026-12-10): settlement pricing classes
**Status:** Explicit author decisions P1 to P4 (Jason, 2026-12-10), implemented. Settlement data stays Proposed and DR-04's provisional readings are preserved. Supersedes the proposal text in `RF106-CLASSIFICATION-PROPOSAL-2026-12-10.md`.
1. **P1 definitions.** Four ordered pricing classes (water, food, materials, general), first match wins, one class and one factor per item, classified by form as sold, multipurpose items by the same tests. Mandatory clarifications: an economic class, not a nutritional one; planting stock, feed and hay may be food-class without giving human ration units; class decides no eligibility for consumption, nutrition conversion, crafting, equipment use or production; GM-quoted prices are the merchant's price with no further multiplier; mixed purchases are priced line by line and rounded once (D4). Text: F18, Dead Zone settlement price.
2. **P2 separate field.** `pricingClass` was added to every record of `data/dead-zone/settlement-pricing.proposed.json` (804) and to the same record embedded in `data/dead-zone/DEAD-ZONE-CATALOGUE.json`. The functional `category` field is unchanged and keeps its responsibilities (nutrition and agricultural reconciliation read it; retailer inventory, crafting and the commerce records are untouched). F18 names `pricingClass` as the only settlement-pricing classification authority.
3. **P3 corrections.** 42 records changed class (26 local, 16 legacy): food 53 to 61, water 10 to 1, materials 28 to 22, general 713 to 720, total 804, each record one valid class, none lost or duplicated, no price or inventory value changed. Fish oil stays food (edible); a lamp-oil product would be a separate item. Validation: `tools/integrity/pricing_class.py`.
4. **P4 K=4.** Reference BVU price of a non-food catalogue item = base points / 4. Food reference prices (already base points / 4 under DR-04), approved anchors and explicit BVU prices are not overwritten; GM quotes stay GM quotes; wages, limits and capacities untouched.
5. **Activation.** The existing settlement factors for water, materials and general goods are active for items with a reference price under the F18 rule; no new multiplier exists. Merchant-quoted items (including three food lots, two materials lots and three water lots) take no factor. Food factor behaviour for the 53 food-category items otherwise stands, except that seven items moved out of the food class (cheesecloth, fishing hooks, line, nets, floats, seed sacks, seed trays).
6. **Authority.** Class and factor rule: F18. Conversion: F18 (K=4) and the data `policy.referencePrice`. Calculation: `tools/integrity/settlement_price.py`. Rounding: D4 (once, quarter-BVU, halves up).

## Worked examples (computed from the committed data by `tools/integrity/rf106_examples.py`)
Before = the rule before RF-106 (food factor on functional category food, nothing else). Settlement DZ-SET-001 has factors food 115, water 115, materials 85, general 110; DZ-SET-002 has food 85, water 115, materials 115, general 110.

| Case | Settlement | Before (final) | After (exact) | After (final, quarter-BVU) | Factor applications |
|---|---|---|---|---|---|
| Clean water, 4 US qt | DZ-SET-001 | 2 | 2.300 | 2.25 | 1 |
| Edible food (carrots), 3 lb | DZ-SET-002 | 2 | 1.9125 | 2 | 1 |
| Planting stock (bean seed), 2 oz | DZ-SET-001 | 3 | 2.8750 | 3 | 1 |
| Fishing gear (fishing hooks), 5 | DZ-SET-001 | 3 | 2.75 | 2.75 | 1 |
| Raw materials (scrap iron), 10 lb | DZ-SET-001 | 10 | 8.50 | 8.5 | 1 |
| Finished wooden container (wooden buckets), 2 | DZ-SET-001 | 4 | 4.4 | 4.5 | 1 |
| GM-quoted lot (fasteners, merchant quotes 3 BVU) | DZ-SET-001 | 3 | 3 | 3 | 0 |
| GM-quoted legacy product (signal mirror, merchant quotes 4 BVU) | DZ-SET-001 | 4 | 4 | 4 | 0 |
| Mixed-class purchase (water 2 qt, carrots 1 lb, scrap iron 3 lb, wooden bucket 1) | DZ-SET-001 | 6.75 | 6.7625 | 6.75 | 4 |
| Explicit BVU price (EQ-146 veterinary field kit, 5.62 BVU; not a pricing record) | DZ-SET-001 | 5.5 | 5.62 | 5.5 | 0 |
