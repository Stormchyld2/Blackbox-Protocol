# RF-106 pricing-class correction proposal (2026-12-10)
**Status:** SUPERSEDED. Approved and implemented 2026-12-10 as P1 to P4; see RF106-DECISION-RECORD-2026-12-10.md. Original proposal text follows. Written at the author's direction (2026-12-10). The water, materials and general settlement factors stay **inactive**. The food factor rule (F18, Group 4) stays operational unchanged. No catalogue classification, price or retailer inventory is altered by this document.

## 1. The problem (confirmed)
Each of the 804 priced Dead Zone items in `data/dead-zone/settlement-pricing.proposed.json` carries one `category` (food 53, water 10, materials 28, general 713). No canonical document defines these categories. The existing tools already work around them: `agri_reconcile.py` excludes seeds, cheesecloth and fishing gear from the food list by name keyword.

## 2. Proposed definitions (ordered; first match wins; one class per item, one factor per purchase)
A settlement's price level is a statement about **what the buyer is buying from local supply**, not what the item is for. The pricing class is therefore decided by the item's form as sold, never by its purpose.
1. **water**: drinkable water sold by volume (US quart). Nothing else: containers, filters, filter media, pumps and wheels are not water.
2. **food**: items people eat or drink, including salt, vinegar and edible oil, plus farm produce sold with them: planting stock (seed, seed potatoes), animal feed and hay.
3. **materials**: unworked or bulk stock of **wood, metal or fuel** sold by weight, length, board or lot for making, repair or burning (timber, planks, lumber, scrap and stock metal, bare wire, charcoal, firewood), and bulk mineral filter media sold by weight (sand, gravel, charcoal media).
4. **general**: everything else, including finished or fabricated articles (barrels, buckets, crates, handles, pegs, fasteners, nails), containers, tools, equipment, filters, gear, cordage, cloth and fibre, caulk and pitch.
**Multipurpose items:** apply the four tests in order to the item as sold. A water barrel is a container (general). Fishing line is gear (general). Seed is planting stock (food). A fuel can is a container (general); a small lot of fuel is fuel (materials). No item takes two factors, and a bundle containing items of different classes is priced item by item then rounded once (D4 rule).

## 3. Field or separate field
**Recommendation: a separate `pricingClass` field**, leaving `category` unchanged. Reason: `category` is also read by other tools (food-energy reconciliation) and by the live food rule, so editing it in place silently changes live Group 4 behaviour and other analyses. A new field makes the correction explicit, reviewable and reversible, and lets F18 name the field. Alternative: correct `category` in place (one field, simpler data, but changes seven items' live food pricing at once and affects the other tools).

## 4. Corrections (result of applying section 2)
Current to proposed class counts: food 53 to 61, water 10 to 1, materials 28 to 22, general 713 to 720. 42 items change: 26 local items below and 16 legacy Core products (EQ-089 seed packet set, EQ-124 livestock feed and EQ-141 salt or spice supply become food, 15 products; EQ-145 fuel small lot becomes materials, 1 product; all are GM-quoted).
| Item | Name | Current | Proposed | Quote mode |
|---|---|---|---|---|
| DZ-LOCAL-020 | Ceramic filter elements | water | general | conditional_reference |
| DZ-LOCAL-024 | Charcoal filter media | water | materials | conditional_reference |
| DZ-LOCAL-025 | Cheesecloth | food | general | conditional_reference |
| DZ-LOCAL-049 | Fasteners | materials | general | defined_lot_gm_quote |
| DZ-LOCAL-051 | Filters | water | general | defined_lot_gm_quote |
| DZ-LOCAL-054 | Fishing hooks | food | general | conditional_reference |
| DZ-LOCAL-055 | Fishing line | food | general | conditional_reference |
| DZ-LOCAL-056 | Fishing nets | food | general | conditional_reference |
| DZ-LOCAL-057 | Floats | food | general | conditional_reference |
| DZ-LOCAL-067 | Gravel filter media | water | materials | conditional_reference |
| DZ-LOCAL-070 | Hand-forged fasteners | materials | general | defined_lot_gm_quote |
| DZ-LOCAL-129 | Sand filter media | water | materials | conditional_reference |
| DZ-LOCAL-136 | Seed sacks | food | general | conditional_reference |
| DZ-LOCAL-137 | Seed trays | food | general | conditional_reference |
| DZ-LOCAL-158 | Water barrels | water | general | conditional_reference |
| DZ-LOCAL-159 | Water containers | water | general | defined_lot_gm_quote |
| DZ-LOCAL-160 | Water storage vessels | water | general | defined_lot_gm_quote |
| DZ-LOCAL-161 | Waterwheel paddles | water | general | conditional_reference |
| DZ-LOCAL-165 | Wooden barrels | materials | general | conditional_reference |
| DZ-LOCAL-166 | Wooden buckets | materials | general | conditional_reference |
| DZ-LOCAL-167 | Wooden crates | materials | general | conditional_reference |
| DZ-LOCAL-168 | Wooden handles | materials | general | conditional_reference |
| DZ-LOCAL-169 | Wooden paddles | materials | general | conditional_reference |
| DZ-LOCAL-170 | Wooden pegs | materials | general | conditional_reference |
| DZ-LOCAL-172 | Wooden plugs | materials | general | conditional_reference |
| DZ-LOCAL-173 | Wooden ribs | materials | general | conditional_reference |

Left as is on purpose (flagged, no change proposed): fish oil (food: it carries an approved-method energy value; if it is lamp oil the author should say so), animal feed and hay (food as farm produce), firewood, charcoal and smoking wood (materials as fuel), rope, chain, cloth, pitch, straw and compost (general: not wood, metal or fuel).

## 5. Mechanical consequences if approved
- **Food (live rule):** seven items (cheesecloth, fishing hooks, line, nets, floats, seed sacks, seed trays) leave the food class and use their catalogue price; fifteen legacy products (seed packet set, livestock feed, salt or spice supply) join it. GM-quoted items take no factor (their quote is already the merchant's price).
- **Water:** the water factor would apply to exactly one record (DZ-LOCAL-027 clean water, 2 base points per US quart).
- **Materials and general:** their factors would then apply only to items that have a stated reference price (`conditional_reference`): materials 26 now, general 54 now (before correction). The 631 legacy general items and every lot are GM quotes and take no factor.
- No BVU anchor, wage, price or inventory changes.

## 6. Dependency on the K=4 anchor
Non-food items have **base points only**; food items have a documented BVU price. A water, materials or general factor needs a catalogue BVU price to multiply. The only recorded conversion is K=4 (BVU = base points / 4; the D13 reference archetype anchors, DR-04 reading), which is provisional. Activating the three factors therefore also needs the author to accept K=4 as the catalogue conversion for those items (or to supply BVU prices). This stays a separate decision from the classification.

## 7. Decisions needed from the author
- P1: approve the four definitions and the multipurpose rule (section 2).
- P2: approve a separate `pricingClass` field (recommended) or in-place correction of `category`.
- P3: approve or amend the 42 corrections (section 4), including the flagged fish oil.
- P4: separately, accept K=4 for non-food catalogue BVU prices, or supply prices, before any of the three factors is activated.
Until P1 to P4 are decided the three factors remain inactive.
