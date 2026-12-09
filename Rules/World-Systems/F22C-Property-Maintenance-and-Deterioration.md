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
An ordinary residence of a single household (no more than the family-house mapping of F22D) needs no separate F22C ledger **while an eligible single household occupies it as its home** (the household of F20A; RF-101, author direction 2026-12-09). Its routine upkeep is met by the household maintenance allowance already used in F20A (60 worker-days a year for building, tool and fence repair), counted once. If the household cannot commit those days, treat the shortfall against R with sections 3 and 4. In the Core era ordinary housing remains inside lifestyle (F18A) and nothing is charged twice. Multi-unit and shared residences use sections 2 to 4. **Vacant residence (RF-101, PROPOSED).** The exemption exists only because a household supplies the allowance, so it applies only for the period an eligible single household occupies the residence. For any period it is unoccupied, sections 2 to 4 apply and the **owner or controlling organization** funds the requirement R: R (10% of the construction hours, section 2) is due pro rata, R × actual unoccupied days ÷ days in the maintenance year (author-confirmed 2026-12-09: no minimum threshold, grace period or rounding to whole hours, so a single empty day owes R ÷ 365; occupancy may change any number of times in a year and the unoccupied days are added; days covered by qualifying occupancy owe nothing; overdue hours are carried as backlog under section 4 and stay with the facility when a household returns). Actual maintenance labor is recorded as F21 hours from the F11 ledger of whoever does it (the owner, a hired crew, or the organization's workers; hired labor is paid at the era wage). Hours are credited, backlog carried and condition steps taken exactly as in sections 3 and 4; there is no new deterioration schedule, and **no household allowance is charged to an absent household**. Abandonment and title are unchanged (F22E: one full maintenance year without contact, occupation or maintenance gives grounds for a claim, never automatic loss). Family house R: Core 82 hours, Signal Lost 140, Dead Zone 200. Examples: a Core house vacant from day 183 owes 41.11 hours; a Signal Lost house empty for one day owes 0.38 hour; a Dead Zone house empty for the first 120 days owes 65.75 hours (40 hours done is 60.8%, so 25.75 hours carry as backlog); a Dead Zone house with 70 unoccupied days over three changes owes 38.36 hours. Reproduce with `python3 -I tools/integrity/property_economics.py`. **Leased residence (N-2, 2026-12-09, PROPOSED).** The exemption does not create a rental market or a maintenance fee. Where such a residence is leased (an exceptional arrangement), the owner or lessor is responsible for its routine maintenance unless the lease records that the tenant supplies the maintenance labor; any such labor is counted once against the same 60-worker-day allowance and is never added to the rent. F22G section 12 applies the same rule to the reference rent, which therefore carries no separate upkeep term for these residences.

## 6. Consumables and damage
Consumables are ordinary F20 stock use and are priced only where a catalogue price exists. Event damage repair labor is declared as a fraction of the facility's construction hours scaled by the damage; it never counts toward R and never reduces backlog.

## 6a. Building repair by condition step (RF-100, PROPOSED; author direction 2026-12-09)
The approved repair rule of DESIGN-NOTES 7.4 (a quarter of the making labor to restore degraded to usable, half to restore unusable to usable) is extended from items to buildings, using the **canonical condition steps** of section 3 and no hit points or damage points.
1. **The event record states the condition** (section 6b). A recorded damage event (storm, fire, break-in, fault, attack) resolves into one of the four conditions: usable, degraded, unusable or destroyed. It can never improve condition.
2. **Repair labor.** Degraded to usable: **25%** of the building's construction hours. Unusable to usable: **50%**. The hours are the era-adjusted construction hours of F22D. Damage on an already degraded building that the event states as unusable is repaired at the single 50% figure, never 25% plus 50%.
3. **The repair is a project of its own size.** Place the repair hours on the F22D ladder: the scale gives the crew maximum (F22D 6.3), the competency level and the elapsed time (hours ÷ (crew × 8), plus curing only where the repair uses a curing material). Example, family house: Core degraded 205 hours (scale 6, crew 4, level IV, 6.4 days) and unusable 410 hours (scale 7, crew 6, level V, 8.5 days); Signal Lost 350 hours (10.9 days) and 700 hours (14.6 days); Dead Zone 500 hours (scale 7, crew 6, 10.4 days) and 1,000 hours (20.8 days).
4. **Parts.** Repair materials are the recorded needed parts and quantities valued at approved unit values. They are **not** 25% or 50% of the whole building's material takeoff. A part without an approved unit value is reported unvalued, never as zero.
5. **Destroyed.** A building the event records as destroyed cannot be repaired; it is rebuilt by the existing construction procedure at its full F22D hours (family house: Core 820 hours, 17.1 days; Signal Lost 1,400 hours, 21.9 days; Dead Zone 2,000 hours, 31.2 days). No recoverable materials are awarded automatically (section 6b, salvage).
6. **Not maintenance.** Repair hours never count toward R and never reduce backlog; backlog stays with the building (section 4). A repair restores only the condition the event removed; condition lost by deterioration is restored only by a major renovation (section 4, RF-30 hours still undefined).

## 6b. Damage event record and classification (RF-100, PROPOSED; author decision 2026-12-09: recorded event outcomes, no event table)
**No table.** No damage source (fire, flood, storm, explosion, attack, fault) carries a fixed condition-step loss, and no event destroys a building automatically. Each event is resolved from its own record. There are no structural hit points, damage dice or engineering simulation.
**The event record** states: (a) the **damage source**, (b) the **layers** of the building that are damaged or lost, using the F22D stages (site and foundation, structure, enclosure, services, finish), (c) the **resulting condition**, (d) the **supporting evidence or adjudication** (an inspection, a witnessed outcome, a ruling by the recognized authority). The resulting condition must follow from the layers; a record whose stated condition does not match its layers is rejected. A record with no supporting evidence is **unclassified**: it changes nothing and no repair project can be opened until the evidence is recorded.
**Criteria** (objective, from the layers still unrepaired across all events):
| Condition | Test | Effect |
|---|---|---|
| Usable | no damage, or only the finish layer | capacity unchanged; no repair project; cosmetic work is ordinary upkeep |
| Degraded | enclosure or services damaged or lost; foundation and structure sound | half capacity (section 3) |
| Unusable | the foundation or the structure is damaged but still stands | capacity 0 |
| Destroyed | the foundation or the structure is **lost**, so restoring it means rebuilding the structure rather than repairing it | reconstruction required, repair impossible |
**Repeated damage.** Open damage accumulates: later events add layers (a layer already lost stays lost). The condition after each event is the classification of all unrepaired damage, so more enclosure or services damage to a degraded building leaves it degraded, structure damage makes it unusable, and a structure lost makes it destroyed; the same holds from unusable. The building's condition is the worse of this classification and its condition from deterioration (section 3), and an event can never improve it.
**Repair and reconstruction** follow section 6a: degraded 25%, unusable 50% (one figure, never added), the repair project placed on the ladder by its own hours (scale, crew, competency, elapsed time), parts at recorded quantities; a destroyed building is reconstructed at the full F22D hours by the existing construction procedure. A repair clears the open damage and restores the building to its deterioration condition, and never touches backlog. Reconstruction does not reset backlog (section 4, no erasure).
**Salvage.** No automatic salvage yield exists: a destroyed building does not generate a percentage of recoverable materials, free materials or a dismantling allowance. Recovery is permitted only through the applicable existing salvage rules, with the actual recovered items, quantities and conditions recorded by a salvage action; a percentage is refused.
Reproduce with `python3 -I tools/integrity/property_economics.py` (sixteen scenarios: cosmetic, degraded, unusable and destroyed outcomes, repeated damage, missing evidence, reconstruction, salvage, parts, crew and competency, backlog, and four occupancy cases).

## 7. Eras
Core and Signal Lost cost in dollars at F18 quotes; Dead Zone in labor-days at the approved wages or goods. Nothing converts between systems. Review intervals are unchanged (weekly in Signal Lost, monthly in Dead Zone); the annual assessment is tracked across them.
