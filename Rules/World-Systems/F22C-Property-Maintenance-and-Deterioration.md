# F22C — Property maintenance, deterioration, damage and renovation

Status: **Annual interval approved by the author (2026-12-07); backlog and recovery procedure PROPOSED (P).**
Approved by the author: annual routine maintenance equal to 10% of construction labor hours for applicable facilities; labor only, never a share of material value or purchase price; seasonal distribution and annual assessment; routine maintenance, consumables, deterioration, event damage and major renovation kept distinct; the three deterioration thresholds in section 3; simplified handling for ordinary small residences.
Proposed and awaiting approval: the backlog and recovery procedure (section 4), the one-step-a-year cap, and the household-maintenance rule for residences (section 5). The conflicting monthly text in DESIGN-NOTES 8.4 is reconciled in a separate verified step. No second economy and no new prices.

## 1. Five kinds of cost, kept apart
| Kind | What it is | How it is recorded | Counts toward the annual requirement |
|---|---|---|---|
| Routine maintenance | Scheduled upkeep labor on applicable facilities | F21 maintenance project, labor hours from the F11 ledger | Yes |
| Consumables | Stock used in ordinary operation (fuel, lubricant, filters, paint, fasteners) | F20 inputs consumed from F17 stock | No |
| Deterioration | Condition lost when routine maintenance is not done | Condition step on the facility record | Not a cost; the result of unmet maintenance |
| Event damage | Repair after a recorded event (storm, fire, break-in, fault) | F21 project, hours declared from the damage as a share of the facility's construction hours | No |
| Major renovation | Replacing or enlarging a major part, or restoring lost condition | F21 project; hours declared before work and at most those of an equivalent new facility | No; restarts the maintenance year but never clears backlog |

## 2. Routine maintenance (approved)
- Annual requirement R = **10% of the facility's construction labor hours per maintenance year.** It is labor only. It is fixed by the construction hours and does not grow with backlog.
- **Seasonal distribution** is allowed: the owner may schedule the hours in any pattern across the year, for example four equal seasons. The seasonal hours must sum to R. Distribution never multiplies the requirement.
- **Annual assessment:** at the end of each maintenance year compare the hours done with R.
- Hours come from labor capacity (40 hours per full-time worker per week) and are never counted twice.

## 3. Deterioration thresholds (approved)
| Completed this year | Result |
|---|---|
| 100% or more | No maintenance-related deterioration |
| 50% to under 100% | The outstanding hours are carried forward (section 4) |
| Under 50% | One condition deterioration step |
Condition steps are the approved usable, degraded (half capacity) and unusable. Repeated unresolved deficits must produce deterioration: partial maintenance cannot continue indefinitely without consequence (section 4).

## 4. Backlog and recovery (PROPOSED)
The facility record carries one number, **backlog**: outstanding routine hours not yet done.
1. **Credit once.** Hours worked meet this year's requirement first. Hours beyond R pay the backlog. An hour is credited to exactly one purpose and never to damage repair or renovation as well.
2. **Assess.** Completed 100% or more: no step. 50% to under 100%: add the shortfall (R minus hours credited to this year) to the backlog. Under 50%: one deterioration step, and that year's shortfall is settled by the step, not also carried.
3. **Backlog limit.** When the carried backlog reaches one full requirement R, one deterioration step occurs and R hours of backlog are settled by it. The remainder carries.
4. **One step a year.** At most one step is taken at an assessment (P cap); backlog still at or above R is assessed again next year.
5. **Recovery.** Working more than R in a year reduces backlog by the surplus. A lost condition step is restored only by a major renovation, whose hours do not count as routine maintenance.
6. **No erasure.** Backlog belongs to the facility, not the holder or the year. A major renovation restarts the maintenance year but leaves backlog unchanged; a transfer, lease, claim or change of custodian carries it over; re-recording the facility does not reset it.
Worked results for R = 100 hours: steady 60 gives steps in years 3 and 5 (backlog 40, 80, 20, 60, 0); steady 50 gives a step every second year; steady 45 gives a step every year; 60, 60, 160, 100 gives no step and leaves 20 outstanding. Reproduce with `python3 -I tools/integrity/property_model.py`.

## 5. Small residences (simplified; PROPOSED)
An ordinary residence of a single household (no more than the family-house mapping of F22D) needs no separate F22C ledger. Its routine upkeep is met by the household maintenance allowance already used in F20A (60 worker-days a year for building, tool and fence repair), counted once. If the household cannot commit those days, treat the shortfall against R with sections 3 and 4. In the Core era ordinary housing remains inside lifestyle (F18A) and nothing is charged twice. Multi-unit and shared residences use sections 2 to 4.

## 6. Consumables and damage
Consumables are ordinary F20 stock use and are priced only where a catalogue price exists. Event damage repair labor is declared as a fraction of the facility's construction hours scaled by the damage; it never counts toward R and never reduces backlog.

## 7. Eras
Core and Signal Lost cost in dollars at F18 quotes; Dead Zone in labor-days at the approved wages or goods. Nothing converts between systems. Review intervals are unchanged (weekly in Signal Lost, monthly in Dead Zone); the annual assessment is tracked across them.
