# F20A — Agricultural production procedure (reference parameters approved 2026-12-07; conversion method, shortage handling and livestock structure approved 2026-12-08; biological and food-energy values PROPOSED, revision 5)

Status: **Proposed (P) for the food values in 5a and 5c and for the biological figures in section 6. Approved 2026-12-08: the conversion method (kcal per sale unit divided by 2,000, section 5a), the shortage handling mode clarification (section 5b) and the livestock structure with its documented limits (section 6). The reference parameters (2,000 kcal production ration, 266 usable worker-days, 40% household share, 1.25/1.00/0.60/0.20 condition multipliers, 10% annual carry loss, yields, seed, processing and storage losses, method multipliers, crop mix, 1.5 holding factor, household maintenance and draft-animal assumptions) were approved by the author on 2026-12-07 as adjustable reference defaults. The 20% planning margin is a planning assumption, not a rule. Sections 5a, 5b and 6 (conversions, shortage handling, livestock) are Proposed (P) and await approval.** Revision 2 (2026-12-07) replaces the first abstract draft, which the creator rejected as a baseline (a two-worker household of four consumed 364 of 365 labor days). Parameters now come from cited historical labor and yield data for human-powered farming where available, and from stated assumptions otherwise; each is tagged in [F20A-REVISION-FOR-APPROVAL-2026-12-07.md](../../Development/Audits/F20A-REVISION-FOR-APPROVAL-2026-12-07.md). F20 owns food units and stock accounting, F17 physical stock, F21 and F22 production projects and facilities, F18 sales. No real-world farming instructions are given.

## 1. Units
- **Ration unit** (F20): one person-day of food, defined for this procedure as **2,000 kcal** from a balanced diet (assumption).
- **Field:** one acre (about 4,000 square meters) under one crop for one growing year. **Holding:** cultivated acres times 1.5, to allow fallow and rotation.
- **Worker-day:** 8 active hours. **A worker-day is not a calendar day.** A calendar year has 365 days; a worker has about **266 usable worker-days** (six days in seven, 15% lost to weather, illness and travel), of which about **40% go to household work** (cooking, water, fuel, childcare, repair), leaving about **160 productive worker-days** a year and about **40 field-days in each of the three growing quarters**.
- **Seasons:** four quarters of the campaign year. Winter has no field work; spring plants and tends; summer tends and harvests grain; autumn harvests potatoes and beans and stores.

## 2. Crops (normal year, human-powered, after seed retention and storage loss)
| Crop | Net rations per field | Field worker-days per field | Share of the balanced diet |
|---|---:|---:|---:|
| Grain (wheat-type staple) | 547 | 7.0 | 60% |
| Potatoes (roots) | 756 | 23.8 | 20% |
| Beans (legumes) | 482 | 14.8 | 20% |

Net rations already remove the seed kept for the next planting (10%, 15% and 8%) and storage and handling loss (10%, 15% and 5%); these losses are recorded once. A diet that gets less than 15% of its rations from legumes, animal products or vegetables counts as only 80% of its rations (dietary balance). Labor splits plant 30%, tend 20 to 30%, harvest 40 to 50%.

## 3. Growing conditions
Declared for the region by the world-state indicators (F24), never by a roll: **favorable ×1.25, normal ×1.00, unfavorable ×0.60, failure ×0.20**. A condition can apply to one crop (a root-crop blight is a failure for potatoes only).

## 4. Methods (field labor multiplier)
Human-powered ×1.00 (hand tools, EQ-120). Animal-assisted ×0.65 (a draft animal for each 8 cultivated acres, care 0.25 worker-day per day). Mechanically assisted ×0.33 needs a tractor (EQ-114, Rare in the Dead Zone) and fuel, so it is an exception and is not part of ordinary Dead Zone farming.

## 5. Household, surplus and other work
A household needs 1 ration per person per day. The 2,000 kcal ration is a **production-modelling unit only**: play never requires counting calories. A cultivated area is chosen to cover need times a margin (the 20% margin is a planning assumption). Production above need is the **marketable surplus**, in rations. Each household also owes about 60 worker-days a year to building, tool and fence repair and trade trips. Labor left after field work and those obligations is spare for crafting, construction, livestock and trade.

**Ration anchor (approved):** 1 BVU is the reference value of a standard adult daily food ration. Dead Zone values must not be derived from dollars.

## 5a. Production, ration and sale units (PROPOSED)
Three units are kept apart. **Production rations** are what the field model yields. **Abstract ration units** are what F20 counts in stock. **Sale units** are what a catalogue item sells in (lb, dozen). A sale unit is **not** assumed to be a complete ration: a pound of grain is 0.750 of a ration by energy alone, and a complete daily ration needs a mix (F20A section 2 shares). To convert, use the table (kcal per sale unit divided by 2,000). A ration-equivalent is an energy equivalent only; it ignores protein and variety.

| Item | Catalogue id | Sale unit | Catalogue BVU per unit | Ration-equivalents per unit | Catalogue BVU per ration-equivalent |
|---|---|---|---|---|---|
| Grain | DZ-LOCAL-066 | lb | 1.00 | 0.750 | 1.33 |
| Wheat grain | DZ-LOCAL-162 | lb | 1.00 | 0.750 | 1.33 |
| Cornmeal | DZ-LOCAL-033 | lb | 1.00 | 0.750 | 1.33 |
| Flour | DZ-LOCAL-058 | lb | 1.25 | 0.750 | 1.67 |
| Oats | DZ-LOCAL-099 | lb | 1.00 | 0.750 | 1.33 |
| Potatoes | DZ-LOCAL-109 | lb | 0.75 | 0.175 | 4.29 |
| Dried beans | DZ-LOCAL-037 | lb | 1.25 | 0.775 | 1.61 |
| Dried peas | DZ-LOCAL-043 | lb | 1.25 | 0.775 | 1.61 |
| Eggs | DZ-LOCAL-046 | dozen | 2.00 | 0.420 | 4.76 |

The catalogue values are reported, not changed: potatoes (about 4.3 BVU per ration-equivalent) and eggs cost much more per unit of energy than grain (about 1.3), because the catalogue prices them as foods, not as energy. Foods in the catalogue with no approved energy basis (26 items, for example dried meat, honey, hay) are **not converted** by this table. Proposed energy bases for all 26, with sources, are in section 5c; they stay Proposed until the author accepts them.

## 5b. When production falls short (approved 2026-12-08 as a mode clarification; no new hunger system)
**In every complexity mode** unmet production rations are **recorded shortages**. A shortage is never negative inventory, never debt and never a repayment obligation: the household's store never goes below zero, and the shortage does not carry into the next year's need. No new hunger or deprivation subsystem is authorized. The agricultural production shortfall (rations the holding did not produce or acquire) and a character's accumulated deprivation (the F20 food counter) are **separate measurements**: the first belongs to the household, the second to each person, and neither is derived from the other by a new rule.

Which character-level effects follow is decided by F20 as it stands (DESIGN-NOTES 7.3 and the Standard lookup in 4.2C), with the thresholds, recovery rates and consequences unchanged: food counter deprived at 4, severely deprived at 7, critical at 21.
- **Standard mode:** the approved whole-day and half-ration lookup applies. A day on which a character eats half a ration or more counts as supplied, and four consecutive supplied days remove one counted day. **An evenly distributed agricultural shortage may therefore produce no increase in the deprivation counter** when each day's consumption meets the Standard threshold (for example 0.72 of a ration every day for a year leaves the counter at 0). This does not remove the production deficit and does not create any food: the 409 unmet rations of a poor year are still unmet and still need to be met by the household's choices (buying, trading, foraging, drawing on a store).
- **Advanced and Simulation modes:** the approved fractional counter applies. Each day adds the missing fraction of a ration; each fully supplied day removes 0.25; partial intake removes nothing. The same 0.72-ration year reaches deprived on day 15, severely deprived on day 25 and critical on day 75, and 84 fully supplied days clear a critical counter of 21.

Reference check (`tools/integrity/agri_reconcile.py`, `shortageScenarios`): a poor year leaves 409 of 1,460 rations unmet, an average missing fraction of 0.28 a day. Two poor years in a row leave 409 unmet in each year (no carried debt). A store of 800 rations bridges a poor year and leaves 351.9 after the 10% carry loss; legitimate acquisition of the 409 missing rations leaves no shortage and a closing store of 0. A household with no stock and no production records 1,460 unmet rations and a store of 0, never a negative store. Food is only consumed from what exists: consumed is never more than available or more than need.

## 5c. Proposed energy bases for the other 26 catalogue foods (PROPOSED; author review pending)
The author approved the conversion method on 2026-12-08 (kcal per sale unit divided by 2,000) and asked for the 26 remaining foods to be researched. The proposed values are in `World/Equipment-and-Commerce/DZ-FOOD-ENERGY-BASIS.proposed.json`, generated by `tools/integrity/food_energy_basis.py`. Each record gives the source record (USDA FoodData Central SR Legacy id where retrieved, otherwise the named mirror), kcal per 100 g, the sale unit and its mass, the edible yield, and the preparation state. Values are exact decimals and are not rounded in the data file.

Rules that apply to every row:
- A ration-equivalent is an **energy equivalent only**. It does not say that the food, alone or in any mix, is nutritionally adequate.
- Nothing here changes a food price, a BVU valuation or an era price.
- Where the catalogue item is a **lot of identified contents** (dried food, dried fruit) or covers many kinds (fresh fish, fresh vegetables), the lot converts by the identified ingredient's record. The table gives reference records that bracket the range and invents no average.
- Animal feed and hay are livestock fodder, not human rations: no human value applies.
- Four catalogue interpretations were approved on 2026-12-08 and do not approve the 26 records: dried meat defaults to beef jerky (cured dried beef is a documented alternative variant, not interchangeable); a jar of jam is 16 oz (1 lb, 453.59237 g) of net edible contents, container weight excluded from nutrition and counted in inventory weight where applicable, a catalogue definition and not a USDA packaging specification; a hard bread cracker is 1.7 oz (48.1941893125 g), a standardized reference and not a universal historical weight; the shellfish sale unit is one pound of shucked edible meat, and shellfish sold in the shell needs a separately established edible-yield conversion that is never replaced by the shucked value.

| Group | Foods | Rations per sale unit (approx.) |
|---|---|---|
| Vegetables | carrots, onions 0.09 per lb; cabbage 0.057; tomatoes 0.041; pickled vegetables 0.025; fermented cabbage 0.043 | very low energy |
| Dried fruit | apples 0.55; apricots 0.55; prunes 0.54; sweetened blueberries 0.72 per lb | |
| Preserved fruit | canned fruit in extra heavy syrup 0.20 per lb | |
| Fish and shellfish | cod, dried and salted 0.66 per lb (dried fish and salted fish); smoked fish 0.27; fresh fish 0.19 (lean) to 0.41 (fatty); clam meat 0.20 | |
| Meat and dairy | dried meat 0.93 (beef jerky, default; cured dried beef 0.35 is a separate alternative variant); hard cheese 0.91 per lb; goat milk 0.34 per US quart | |
| Sweet, oil, bread | honey 0.69 per lb; jam 0.63 per 16 oz jar; hard bread 0.095 each (1.7 oz cracker; about 1,800 kcal for the historical 9 to 10 a day); cod liver oil 3.93 per US quart | |
| Seasoning | salt 0; vinegar 0.10 per US quart | |

Open points: shellfish sold in the shell has no conversion yet, whole-fish yield has not been retrieved, and the 26 records themselves need the author's substantive review. The safeguards: all records stay Proposed, RF-12 stays open, no price or BVU changes, and energy equivalence is never nutritional adequacy.

## 5c-i. Approval of the verified energy conversions (author-approved 2026-12-10, C5)
The author approved the energy bases in 5c on condition that each record was verified individually. Each of the 23 conversions was checked for item identity, edible quantity, energy source (USDA FoodData Central SR Legacy, or a second independent mirror where the value was mirror-only), units, package quantity, arithmetic (kilocalories per sale unit = grams x kilocalories per 100 g / 100; ration units = kilocalories / 2,000) and edible versus non-edible treatment, and against the approved interpretations (nine staples, 2,000 kilocalorie basis, jerky default, 16 oz jam jar, 1.7 oz hard bread, shellfish by shucked meat). All passed and are approved in `DZ-FOOD-ENERGY-BASIS.proposed.json` (file name kept; each record carries `status` and `verification`). Salt carries no caloric value. Animal feed and hay give no ration units. A lot of identified contents converts by the identified ingredient's record. Energy equivalence only; prices and BVU valuations are unchanged.

## 5d. Food price policy and comparison (approved 2026-12-08; the comparison table is PROPOSED)
**Policy.** All catalogue food prices and BVU valuations are retained. The approved anchor is unchanged: **1 BVU is the reference value of a standard adult daily food ration.** The anchor is not redefined around the market price of grain. Energy-ration equivalence, nutritional adequacy and market exchange value are three separate concepts. Grain (1.33 BVU per energy-ration equivalent) serves as the **reference subsistence cost comparison**; it is not a nutritionally complete diet and not a mandatory pricing standard for other foods.

A food's exchange value may reflect production cost and labor, local availability and scarcity, processing and preservation, storage life and perishability, transportation and distribution, seasonal availability, dietary variety and nutritional characteristics, and local market demand. These are **permitted explanations, not documented causes**: the catalogue records no price rationale for any food (quote mode conditional reference, local trade channel), so no explanation is assigned to any individual price and none is invented to justify it.

**Observed comparisons (not approved target price bands).**

| Food | BVU per energy-ration equivalent |
|---|---:|
| Grain | 1.33 |
| Potatoes | 4.29 |
| Eggs | 4.76 |

Level 1 labor earns 2 BVU per eight-hour working day, so a level 1 worker's day buys 1.5 grain ration-equivalents, 0.47 potato ration-equivalents or 0.42 egg ration-equivalents.

**Comparison table.** `World/Equipment-and-Commerce/DZ-FOOD-PRICE-COMPARISON.proposed.json` (generated by `tools/integrity/food_price_comparison.py`) lists every converted food and meaningful variant with its catalogue id, preparation state, sale unit, current BVU per sale unit, unrounded energy-ration equivalents, BVU per energy-ration equivalent, the purchasing power of a level 1 worker, sources, assumptions and approval status. Animal feed and hay are excluded as non-human foods. Dried food and shellfish sold in the shell stay **unresolved**, and salt is not applicable (no energy); no value is invented for them. All rows are Proposed.

**Settlement factors and seasons (Group 4 and RF-106, approved 2026-12-10).** A Dead Zone settlement factor for the item's pricing class multiplies the reference BVU price once (F18, Dead Zone settlement price); the catalogue price and the 1 BVU anchor are unchanged, and the percent reading remains provisional under DR-04. Planting stock, animal feed and hay are in the food pricing class but give no human ration units, and salt has no energy value. Seasons change what is available (production and stock quarters of sections 2 and 5), never the price: there is no seasonal price modifier. A shortage reduces availability, not the factor.

**Affordability analysis.** `Development/Audits/DR04-FOOD-AFFORDABILITY-ANALYSIS-2026-12-08.md` evaluates the existing wages and prices in eight scenarios without assuming continuous paid work, unlimited food or unrestricted access. It identifies where wages and prices do not support subsistence, and it is observation only. This section approves the pricing documentation and the analytical procedure. It does **not** establish that the economy is balanced, and it changes no catalogue price, no labor compensation, no agricultural production rate and no anchor. It introduces no calorie tracking, does not normalize prices by energy content and does not promote any Proposed nutritional value. RF-12 stays open.

## 6. Livestock (structure approved 2026-12-08; biological figures PROPOSED)
Livestock are a supplement, not the staple. Reference defaults per animal (from `tools/integrity/agri_reconcile.py`; the forage and hen feed values cite extension sources, the rest are ASSUMPTION):

| Animal | Forage acres | Care worker-days/yr | Water units/yr | Mortality/yr | Weaned young per female/yr | Usable rations/yr |
|---|---|---|---|---|---|---|
| draft animal | 1 | 91 | 2920 | 0.02 | 0.42 | 0 |
| dairy cow | 2 | 68 | 2920 | 0.03 | 0.85 | 691 |
| goat | 0.2 | 23 | 365 | 0.05 | 1.20 | 165 |
| sheep | 0.2 | 11 | 365 | 0.05 | 1.02 | 22 |
| laying hen | 0 | 2 | 36 | 0.20 | 0.00 | 6 |

- **Feed and water:** forage acres come from the holding; hens need bought or grown grain (60 rations a year each). Water is counted in units per year and is a care obligation (F20 water). The daily water per animal is the shared table in F19A section 6a (draft cattle 44, milking cow 100, goat 8, sheep 6, laying hen 0.3 US quarts a day, author-approved 2026-12-10); the annual figure is that value times 365 at reference conditions, exact and unrounded (draft cattle 16,060, milking cow 36,500, goat 2,920, sheep 2,190, laying hen 109.5), and conditions already counted day by day are not applied again. These are standardized gameplay references.
- **Seasons:** output and births follow the quarter shares in the tool (dairy and goats peak in spring and summer, sheep lamb in spring, hens lay mostly in spring and summer). Winter needs stored feed; without it treat the animal as underfed.
- **Underfeeding:** fed at least three quarters (three quarters exactly counts): full output. Below half: output 40%, no births that year, mortality doubled. From one half up to three quarters (one half exactly counts): output 75%. The calculation tool applies exactly this step rule.
- **Losses:** annual mortality above, plus the 10% carry loss for stored products. Usable output is gross output less processing and spoilage.
- **Herd growth:** a goat herd of ten grows to about 24.02 and 37.24 animals in years two and three if fed, which in practice the holding's forage caps.
- **Calories:** only goats are energy-positive against the forage given up; dairy cow, sheep and hens are valued for protein, variety, traction, fertilizer and fibre.
- **Hens: feed-to-output imbalance (documented limitation, approved 2026-12-08).** A hen eats about 60 rations of grain a year (80 lb) and returns about 6 usable rations (209 eggs at 70 kcal, after spoilage and mortality): a net loss of 54 rations, a feed-to-output ratio of about 10 to 1. Keeping hens is not justified by energy. Their value is protein, variety, trade and the sale of eggs, and their feed competes with the household's grain. No figure is changed.
- **Draft animals: forage requirement and carrying capacity (documented limitation, approved 2026-12-08).** Each draft animal needs 1 acre of forage in addition to the cultivated acres it serves (one animal per 8 cultivated acres, section 4). The cultivated acres in the animal-assisted scenarios of section 8 do not include that forage: the cooperative farm (15.56 cultivated acres, 2 animals) needs 2 more acres, so cultivated land is about 0.886 of the land used, and 8 acres served by 1 animal is 0.889 of 9. The 1 acre per head figure holds only on fertile non-irrigated land (USU Extension, for a horse); poorer or drier land carries fewer animals per acre, the procedure gives no figure for it, and winter needs stored hay. This is a limit on the model, not a new number: section 4 is unchanged.
- **Status of the biological figures (approved 2026-12-08):** every mortality, reproduction, weaning, milk, meat, spoilage and care figure above stays **Proposed** pending further validation. None may be rebalanced without approval.

## 7. Eras
Core, Signal Lost and Dead Zone use the same procedure. Seed, tools and containers follow the catalogue codes of the cited items for the era. In the Dead Zone, mechanical farming is exceptional and fuel-dependent.

## 8. Reference scenarios (from `tools/integrity/agri_model.py`)
| Scenario | Fields (cultivated) | Production vs need (rations) | Peak-quarter field-days vs capacity | Spare worker-days |
|---|---:|---|---|---:|
| Individual subsistence farmer | 0.65 | 365 vs 365 | 3 vs 40 | 92 |
| Two workers, household of four (20% margin) | 3.1 | 1,752 vs 1,460 | 15 vs 80 | 224 |
| Cooperative, 5 households, 20 people, animal-assisted | 15.6 | 8,760 vs 7,300 | 49 vs 398 | 999 |
| Commercial settlement farm, 12 workers feeding 30 | 58.4 | 32,850 vs 10,950 (surplus 21,900) | 185 vs 477 | 396 |
| Poor harvest, household of four, all crops unfavorable | 3.1 | 1,051 vs 1,460 (short 409) | n/a | n/a |
| Partial failure, potatoes only | 3.1 | 1,472 vs 1,460 | n/a | n/a |
| Recovery | 3.1 | a poor year leaves 409 rations unmet (shortfall, not debt); one normal year rebuilds a store of 263 after a 10% carry loss; two normal years cover a repeat poor year; a repeat after one normal year is short 146 | n/a | n/a |

## 9. What this shows, and does not show
Crop labor is a small share of a household's time (about 5% to 11% of productive days); the binding limits are **land, seed, tools, weather risk and storage**, not field labor, and a second poor year in a row starves a household that has only one normal year of surplus. That is the intended pressure: survival needs land, a margin and a store, and it is never trivial, but it is not a full-time grind either. The model proves the procedure is executable and internally consistent. It does not prove historical accuracy for any Dead Zone settlement or table balance, which needs playtesting.

## 9a. Output-to-wage comparison and what production means (approved 2026-12-09, RF-70 Option A)
Agricultural production primarily supports **household subsistence**. Access to productive land is controlled by established settlement and GM procedures. Paid employment provides compensation under the existing wage rules. Agricultural output is **not automatically converted into cash income**. Farm labor hired by another household is compensated under the applicable existing wage and employment procedures. The output-to-wage ratio (owner about 24.9 times, tenant about 18.7 times the level 1 daily wage) is a **production comparison, not an income comparison**: it sets the anchor value of physical output per field-day beside a daily wage, and it does not establish equivalent personal income, cash earnings or realized profit. Owning or holding land does not guarantee profit, and production cannot always be sold. Land, seed, tools and other resources limit production. Capital depreciation, operating costs, risk frequency and surplus-sale procedures remain unresolved dependencies, and no value in this document was changed.

## 10. Open decisions for the creator
The reference parameters are approved. Still open: review of the food values in the conversion table (5a), validation of the livestock biological figures (6); the proposed energy bases in 5c for the 26 other foods (author review of each value); whether the catalogue energy-price disparity (potatoes, eggs) should be revisited; and the dating of livestock availability in each era.
