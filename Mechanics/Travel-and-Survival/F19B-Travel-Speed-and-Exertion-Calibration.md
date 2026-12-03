# F19B — Travel Speed and Exertion Calibration

Fictional tabletop reference. Companion to F19 (travel and environment), F19A (mounts), F13 (stamina), F17 (load bands) and GM-08. **Status: approved by Jason 2026-11-30 (Block 2 ruling 5, as drafted); numbers still need playtest. Originally Proposed.** F19 and GM-08 left the strategic speed and the stamina cost of travel uncalibrated. This file supplies one foot speed **v** per segment, a pace table, a terrain table and a day's journey, so F19A's mounted multiples have something to multiply. It adds no die and no new pool: exertion is the existing stamina track (S = floor((CON+WIL)/2), quiet-rest recovery max(1, floor(Smax/4)) per eligible hour, F13).

**Marking.** *(P)* is a new number or judgment call. Section 6 lists them. Fictional gameplay figures, not training or medical advice.

## 1. Foot speed v

The GM sets v for a segment in three steps and then uses F19's formula (duration = distance / speed, rounded upward once to integer seconds for exact accounting, plus stops; Standard may declare approximate travel blocks).

1. **Base speed** is **4 km/h** *(P)* for an ordinary healthy traveler on a good road at a steady pace.
2. **Terrain** multiplies it (table 1).
3. **Burden** multiplies it again if the F17 load band says so: burdened ×0.75, heavily burdened ×0.5 (F19, unchanged). Apply the load band once.

| Table 1 — Terrain | Multiplier *(P)* | Examples |
|---|---:|---|
| Road or clear pavement | ×1 | Intact roads, rail beds, corridors |
| Trail or rough road | ×0.75 | Footpaths, cracked or debris-strewn roads |
| Open rough ground | ×0.5 | Fields, scrub, rubble, snow to the ankle |
| Difficult | ×0.25 | Dense woods, steep slopes, deep mud, wading, snow to the knee |
| Blocked | Zero | The GM says what clears it. Zero is blocked, not infinite (F19) |

Weather and darkness do not add a second multiplier. If conditions are bad enough to slow a party further, the GM moves the segment down one terrain row, once.

## 2. Pace and exertion

The party picks a pace per segment. Exertion is paid per hour of travel in stamina units, by every traveler.

| Table 2 — Pace | Speed | Stamina per hour *(P)* | Limit |
|---|---:|---:|---|
| **Easy** | ×0.75 | 1 | None |
| **Steady** | ×1 | 2 | None |
| **Hard** | ×1.25 | 5 | Not more than 4 hours in a day without rest |
| **Forced** | ×1.5 | 10 | Not more than 2 hours in a day |

Rest. An eligible quiet hour restores max(1, floor(Smax/4)) stamina under F13, subject to recovery eligibility and protected shortage loss. For Smax 50 this is 12 stamina, equivalent to six unburdened Steady travel hours or 2.4 Hard hours at the stated costs; this comparison does not waive pace limits. At zero stamina strenuous activity stops (F19); no HP is lost. A traveler who is **burdened** pays double, and **heavily burdened** triple, matching F19A's animal rule *(P)*. Bad weather or heat that F20 says doubles water demand also doubles exertion cost *(P)*, once.

Exertion is also not hunger: daily food and water (F20, §7.3) are charged on their own interval and never as a travel expense for the same units.

## 3. A day's journey

A **travel day** is **8 hours of movement** *(P)*, with the rest of the day for stops, camp and sleep. At Steady pace on a road one traveler covers **4 × 8 = 32 km** and spends **16 stamina**. Over rough ground the same day is 16 km; through difficult terrain, 8 km.

| Segment | v (km/h) | Steady day (8 h) | Stamina for the day |
|---|---:|---:|---:|
| Road | 4 | 32 km | 16 |
| Trail | 3 | 24 km | 16 |
| Open rough | 2 | 16 km | 16 |
| Difficult | 1 | 8 km | 16 |
| Road, burdened | 3 | 24 km | 32 |
| Road, heavily burdened | 2 | 16 km | 48 |

A traveler with S = 50 finishes a Steady road day with 34 and refills overnight (adequate sleep restores the remainder, F13). A heavily burdened traveler with S = 50 spends 48 and arrives nearly empty: that is the rule working as meant, loads matter.

**Standard planning example (approximate whole-hour blocks, not exact segment rounding).** Four travelers, all burdened, cross 20 km of trail and then 6 km of open rough ground at Steady pace. Trail v = 4 × 0.75 × 0.75 = 2.25 km/h, so 20 / 2.25 ≈ 8.89 h, planned as a declared 9 h block. Exact F19 accounting gives 32,000 seconds (8 h 53 min 20 s); do not round the actual clock to whole hours. Rough ground v = 4 × 0.5 × 0.75 = 1.5 km/h, 6 / 1.5 = 4 h. Total approximately 13 h in these declared planning blocks, so two travel days (8 and 5 h), plus stops. Stamina for each traveler is 2 per hour, doubled for the burden: 32 on day one (8 h) and 20 on day two (5 h). A traveler with S = 50 ends day one with 18 and refills overnight; the burden made the day cost twice as much, which is the signal to drop gear if the schedule is tight.

## 4. Other modes (speeds as multiples of v, or fixed)

| Mode | Speed *(P)* | Exertion | Notes |
|---|---|---|---|
| Mounted | F19A multiples of v | Animal pays (F19A); rider costs 1 per hour at a trot | The rider is on the load |
| Bicycle | 15 km/h on road, 7 on trail, 3 over open rough ground; cannot do difficult terrain | 2 stamina per hour at Steady | Load as foot bands, speed only |
| Motor vehicle | 60 km/h on intact road, 30 on trail or damaged road, 10 on open rough ground | None for the driver beyond F19 fatigue notes | Fuel is F20 resource accounting; chases and vehicles are F12B |
| Boat, rowed | 4 km/h on calm water | 3 per hour | Current adds or subtracts the GM's declared amount |
| Boat, engine | 15 km/h on calm water | None | Fuel as above |

Vehicle speeds are **travel speeds**, not combat movement (F12B owns that). A road that is blocked, burned out or collapsed uses the terrain row the GM declares, so a car on a ruined road is slower than a person on a clear one.

## 5. Using it

1. Declare the route, terrain per leg and pace. No roll for the walk itself.
2. Compute v, then duration, then stamina per traveler. Record actual time and resources spent on completed travel, including the portion of an interrupted leg; do not charge future travel (F19).
3. Roll only when a hazard or deadline makes the outcome uncertain (GM-08 step 5). A Survival or Navigation check uses R03 as usual; a lost party loses time, not HP.
4. At the end of the day, apply F13 and F20 rest and ration rules once.

Standard play uses the preprinted day table in section 3 and does no live multiplication (DESIGN-NOTES 7.2a); Advanced may compute v segment by segment.

Quick table for the GM: foot Steady road 4 km/h, 32 km/day. Trail 24. Rough 16. Difficult 8. Add 2 stamina per hour per traveler; double if burdened.

## 6. Judgment-call register

1. Base foot speed 4 km/h and an 8-hour travel day.
2. Terrain multipliers 1, 0.75, 0.5, 0.25.
3. Pace multipliers 0.75, 1, 1.25, 1.5 and stamina per hour 1, 2, 5, 10; limits of 4 and 2 hours on Hard and Forced.
4. Burden doubles or triples exertion, matching F19A; heat or cold that doubles water demand doubles exertion once.
5. Bicycle, motor vehicle and boat speeds and the rower's stamina cost.
6. The rule that bad weather moves the segment one terrain row down, once, instead of adding a multiplier.

## 7. Acceptance

`tests/block2-calibration-reference.test.mjs` checks the speed, duration and stamina arithmetic in the example and table, and that a Steady road day costs less than the average S. Not playtested. F36 must test whether the stamina costs make hard travel a real choice without making ordinary travel a bookkeeping chore, and whether 32 km per day is the right feel for the setting.

## Fractional-hour exertion accounting — owner-approved 2026-11-30
Stamina remains integer. For continuous strategic travel accumulate actual movement duration times the applicable stamina/hour rate, including existing burden and weather modifiers before rounding. At each meaningful checkpoint charge only ceil(cumulative exact expenditure) minus expenditure already charged for that activity. Finalize once at the end of the continuous activity; route segmentation or checkpoint interruption alone does not restart rounding. A genuine end of travel and subsequent new activity begins a new accounting interval. Do not count stops as movement; ordinary incidental movement does not invoke strategic exertion. Stop strenuous activity at zero stamina; never convert excess into HP damage. Recovery remains F13, including protected shortage loss. Whole-hour tables unchanged. Four consecutive 15-minute Steady segments cost 2 total, not 4. At 15/30/45/60 minutes cumulative unburdened costs are Steady 1/1/2/2, Hard 2/3/4/5, Forced 3/5/8/10. Standard uses declared meaningful travel blocks; precise tracking may retain cumulative rate-seconds and prior charge on the existing route record. No new pool. F36 playtest required.
