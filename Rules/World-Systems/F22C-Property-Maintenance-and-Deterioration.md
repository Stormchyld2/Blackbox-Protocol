# F22C — Property maintenance, deterioration, damage and renovation (PROPOSED)

Status: **Proposed (P), not canonical.** Written under the author's decision of 2026-12-07 to replace the monthly 10% construction-labor upkeep interval with a proposed annual interval of 10%. DESIGN-NOTES 8.4 is not edited; this document is a proposed amendment awaiting approval. Until it is approved, 8.4 remains the approved text. It adds no second economy and no new prices.

## 1. Five kinds of cost, kept apart
| Kind | What it is | How it is recorded | Counts toward the annual requirement |
|---|---|---|---|
| Routine maintenance | Scheduled upkeep labor on medium and larger facilities | F21 maintenance project, labor hours from the F11 ledger | Yes |
| Consumables | Stock used in ordinary operation (fuel, lubricant, filters, paint, fasteners) | F20 inputs consumed from F17 stock | No |
| Deterioration | Capacity lost when routine maintenance is not done | Condition step on the facility record | Not a cost; the result of unmet maintenance |
| Damage repair | Repair after a recorded event (storm, fire, break-in, fault) | F21 project, hours declared by the GM from the damage as a share of the facility's construction hours | No |
| Major renovation | Replacing or enlarging a major part, or restoring a worn facility | F21 project; hours declared before work and at most those of an equivalent new facility | No; completion starts a new maintenance year |

## 2. Routine maintenance interval (replaces the monthly interval)
- Annual requirement = **10% of the facility's construction labor hours per maintenance year (P).** A maintenance year begins at handover and restarts on each major renovation.
- Small properties and residences: no routine requirement beyond access and condition (unchanged).
- **Seasonal distribution** is allowed: the owner may schedule the hours in any pattern across the year, for example four equal seasons. The seasonal hours must sum to the annual requirement. Distribution never multiplies it: a facility never owes 10% each season or each month.
- Hours come from labor capacity (40 hours per full-time worker per week, approved) and are never counted twice.

## 3. Deterioration (replaces one step per month)
At the end of each maintenance year compare hours done with the requirement: if less than half was done, installed capacity falls one step (usable, degraded at half capacity, unusable) (P); otherwise no step. Hours of damage repair and renovation do not count. The approved three condition steps and capacities are unchanged. A step can be reversed by a renovation (section 5) or by completing the missed requirement within the next year (P).

## 4. Consumables and damage
Consumables are ordinary F20 stock use and are priced only where a catalogue price exists; construction materials are not yet catalogued (see the construction materials reconciliation). Damage repair labor is declared by the GM as a fraction of the facility's construction hours, scaled by the damage; it is never charged against, or credited to, the routine requirement.

## 5. Major renovation
An F21 project that replaces a major component, raises installed capacity or restores a worn facility. Labor and materials are declared before work and may not exceed those of building an equivalent new facility. On completion the facility returns to usable and a new maintenance year starts.

## 6. Eras
Core and Signal Lost: costs in dollars at F18 quotes; Dead Zone: labor-days at the approved BVU wages or goods. No value is converted between systems. Review intervals are unchanged (weekly in Signal Lost, monthly in Dead Zone); the annual requirement is simply tracked across them.

## 7. Open decisions
Approve the annual interval and the half-done threshold; confirm that the 10% is of construction labor hours only (not materials); confirm that deterioration is assessed yearly. Construction hours per facility are not defined until the D7 mapping (separate block) is approved.
