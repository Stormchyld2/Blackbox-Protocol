# F22C — Property maintenance, deterioration, damage and renovation

Status: **PROPOSED (P) in part. Annual interval approved (2026-12-07); backlog model (section 4) approved 2026-12-08 (DR-05, Option B) with three gaps recorded in section 4a that stay unresolved for publication readiness; section 5 (household maintenance for residences) remains PROPOSED (P). The subsystem is not complete.**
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

## 4. Backlog and recovery (approved 2026-12-08, DR-05 Option B; gaps in 4a)
The facility record carries one number, **backlog**: outstanding routine hours not yet done.
1. **Credit once.** Hours worked meet this year's requirement first. Hours beyond R pay the backlog. An hour is credited to exactly one purpose and never to damage repair or renovation as well.
2. **Assess.** Completed 100% or more: no step. 50% to under 100%: add the shortfall (R minus hours credited to this year) to the backlog. Under 50%: one deterioration step, and that year's shortfall is settled by the step, not also carried.
3. **Backlog limit.** When the carried backlog reaches one full requirement R, one deterioration step occurs and R hours of backlog are settled by it. The remainder carries.
4. **One step a year.** At most one step is taken at an assessment (P cap); backlog still at or above R is assessed again next year.
5. **Recovery.** Working more than R in a year reduces backlog by the surplus. A lost condition step is restored only by a major renovation, whose hours do not count as routine maintenance.
6. **No erasure.** Backlog belongs to the facility, not the holder or the year. A major renovation restarts the maintenance year but leaves backlog unchanged; a transfer, lease, claim or change of custodian carries it over; re-recording the facility does not reset it.
Worked results for R = 100 hours: steady 60 gives steps in years 3 and 5 (backlog 40, 80, 20, 60, 0); steady 50 gives a step every second year; steady 45 gives a step every year; 60, 60, 160, 100 gives no step and leaves 20 outstanding. Reproduce with `python3 -I tools/integrity/property_model.py`.

## 4a. Recorded gaps (nonblocking for the model approval; unresolved for publication readiness)
The author approved section 4 unchanged, with the 50% threshold preserved. No number, threshold, smoothing rule or assumption is added here. Three procedural gaps are recorded and the property maintenance subsystem is **not complete** while they remain.
1. **50% completion cliff (RF-29).** At 50% completion the shortfall is carried as backlog; below 50% a deterioration step is taken at once. The consequence changes abruptly at the threshold (the worked cases above show a step about every second year at steady 50 and every year at steady 45). This is a potential balancing issue that requires human playtesting before it is judged.
2. **Restoration labor (RF-30).** The hours required to restore one lost condition step are **undefined**. Section 4 says only that a major renovation restores it and that those hours do not count as routine maintenance.
3. **Unusable property (RF-31).** The consequences of the unusable condition are not fully defined: occupancy, functionality beyond capacity 0, whether maintenance obligations continue to accrue, and the route of recovery from unusable.

## 5. Small residences (simplified; PROPOSED)
An ordinary residence of a single household (no more than the family-house mapping of F22D) needs no separate F22C ledger. Its routine upkeep is met by the household maintenance allowance already used in F20A (60 worker-days a year for building, tool and fence repair), counted once. If the household cannot commit those days, treat the shortfall against R with sections 3 and 4. In the Core era ordinary housing remains inside lifestyle (F18A) and nothing is charged twice. Multi-unit and shared residences use sections 2 to 4. **Leased residence (N-2, 2026-12-09, PROPOSED).** The exemption does not create a rental market or a maintenance fee. Where such a residence is leased (an exceptional arrangement), the owner or lessor is responsible for its routine maintenance unless the lease records that the tenant supplies the maintenance labor; any such labor is counted once against the same 60-worker-day allowance and is never added to the rent. F22G section 12 applies the same rule to the reference rent, which therefore carries no separate upkeep term for these residences.

## 6. Consumables and damage
Consumables are ordinary F20 stock use and are priced only where a catalogue price exists. Event damage repair labor is declared as a fraction of the facility's construction hours scaled by the damage; it never counts toward R and never reduces backlog.

## 7. Eras
Core and Signal Lost cost in dollars at F18 quotes; Dead Zone in labor-days at the approved wages or goods. Nothing converts between systems. Review intervals are unchanged (weekly in Signal Lost, monthly in Dead Zone); the annual assessment is tracked across them.
