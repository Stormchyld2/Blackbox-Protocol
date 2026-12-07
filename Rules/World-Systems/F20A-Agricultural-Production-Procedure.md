# F20A — Agricultural production procedure (PROPOSED, revision 2)

Status: **Proposed (P), not canonical. The numbers are NOT approved.** Revision 2 (2026-12-07) replaces the first abstract draft, which the creator rejected as a baseline (a two-worker household of four consumed 364 of 365 labor days). Parameters now come from cited historical labor and yield data for human-powered farming where available, and from stated assumptions otherwise; each is tagged in [F20A-REVISION-FOR-APPROVAL-2026-12-07.md](../../Development/Audits/F20A-REVISION-FOR-APPROVAL-2026-12-07.md). F20 owns food units and stock accounting, F17 physical stock, F21 and F22 production projects and facilities, F18 sales. No real-world farming instructions are given.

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
A household needs 1 ration per person per day. A cultivated area is chosen to cover need times a margin. Production above need is the **marketable surplus**, in rations; this procedure sets **no price** (the ration's Dead Zone BVU anchor does not exist and must not be derived from dollars). Each household also owes about 60 worker-days a year to building, tool and fence repair and trade trips. Labor left after field work and those obligations is spare for crafting, construction, livestock and trade.

## 6. Livestock
Livestock are a supplement, not the staple. A dairy animal needs 2 fields of forage and about 68 worker-days a year, and gives about 780 rations a year, which is less than the 1,094 rations the same forage would give as grain: livestock are valuable for protein, traction, fertilizer and hides, not as a calorie source.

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

## 10. Open decisions for the creator
Approve or change each parameter tagged ASSUMPTION in the revision report; the ration definition (2,000 kcal); the 1.5 holding factor; the condition multipliers; the 40% household share; and the ration BVU anchor.
