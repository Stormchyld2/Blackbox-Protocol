# F22F — Facility service capacity (PROPOSED)

Status: **Proposed (P), not canonical.** The framework was approved by the author on 2026-12-09 (DR-10, Option B) with documented findings (section 7); it is a framework, not a certified complete or playable facility system. All values stay Proposed and adjustable; they are not validated figures. Developed under the author's decision of 2026-12-07 rejecting a universal one-service-unit-per-facility rule. The approved service units (DESIGN-NOTES 8.4) and the F22 rule capacity = min(installed, staffing-supported, input-supported) are kept unchanged; this document adds the function-specific units and defaults the approved text lacks. Reproduce with `python3 -I tools/integrity/facility_capacity.py`. Densities and staffing ratios are ASSUMPTIONs for approval; facilities are illustrative.

## 1. Rule
Each facility has one or more **functions**. Each function has an **installed capacity** (what the building and fixed equipment can provide) and an **operational capacity** (what it actually delivers this interval):

**operational = min(installed × condition × operating time, staffing-supported, input-supported); 0 if a needed utility is absent.**

- *Condition* follows F22C: usable 1.0, degraded 0.5 (half capacity), unusable 0 (F22C 4c). The F22G 0.20 condition factor for unusable property is a valuation factor, not capacity.
- *Operating time* is the share of the interval the facility is open or powered (1.0 by default).
- *Staffing-supported* is the units the present staff can run: staff present divided by the staff per 10 units, times 10, and only staff who hold the competency count.
- *Input-supported* is the units the consumables on hand can supply (food, fuel, medical supplies, feed, materials).
- A new room, bed or machine adds installed capacity only; it does not raise delivery by itself (F22A).

## 2. Simple default, optional detail
**Simple:** record one main function, take installed units from the table (area divided by area per unit), and each interval ask only whether it is staffed, supplied and in working condition. A residence is just persons housed. **Detail:** split functions, track staff and inputs per unit, and apply operating time. Use the detail only when a service is under pressure.

## 3. Function units
| Function | Unit | Floor area per installed unit (sq ft) | Staff per 10 units | Competency | Consumable |
|---|---|---:|---:|---|---|
| medical | patient under care (approved) | 150 | 3.3 | medical competency | medical supplies |
| workshop | worker-station (approved) | 200 | 10 | trade competency of the shop | materials and fuel or power |
| storage | storage unit = 50 sq ft usable floor, about 250 cubic ft stacked (P) | 62.5 | 0.5 | none | none |
| food | food unit = one day's food for 10 people (approved) | 100 | 2.5 | food preparation | food stock, fuel, water |
| water | water unit = one day's water for 10 people (approved) | 0 | 1 | plumbing or well competency: G-043 Plumbing fundamentals, or DZ-G-051 for a lined hand-dug well (F22D 6.4) | power or labor to lift |
| power | power unit = 1 kW installed for 8 operating hours (P) | 0 | 2 | electrical competency: G-071 Electrical fundamentals, SL-G-011 in Signal Lost temporary installations, DZ-G-047 in the Dead Zone (F22D 6.4b, decision D1) | fuel, sun or flow |
| livestock | animal housed (P) | 50 | 0.5 | stock handling | feed and water (F20A) |
| residential | person housed (P) | 200 | 0 | none | none |
| transport | vehicle bay or loading position (P) | 1000 | 2 | driving or handling | fuel or draft feed |
| education | 5 students (approved) | 150 | 3.3 | teaching | materials |

Water and power have no floor-area basis: they come from infrastructure (a lined hand-dug well gives 5 water units, a small power installation 3 power units for the 3 kW example of F22D section 6.4, since one power unit is 1 kW installed). Approved units are marked; the others are proposed.

## 4. Installed units for the 14 mapped facilities
| Facility | Area (sq ft) | Installed units by function |
|---|---:|---|
| shelter hut | 150 | residential 1 |
| small dwelling | 400 | residential 2 |
| family house | 1000 | residential 5 |
| granary or storage | 600 | storage 7 |
| barn | 2000 | livestock 28; storage 6 |
| workshop | 800 | workshop 3 |
| office | 800 | workshop 2 |
| kitchen or restaurant | 1200 | food 12 |
| clinic | 1500 | medical 10 |
| school | 1500 | education 10 |
| warehouse | 3000 | storage 32; transport 1 |
| community hall or headquarters | 2500 | residential 2; education 5 |
| multi-unit residence | 4800 | residential 24 |
| industrial hall | 6000 | workshop 24; transport 1 |

A built function has at least one unit. Shares of floor area devoted to each function are assumptions (the tool lists them). **Explicit minimum-one-unit exception (D4, approved 2026-12-09):** this one-unit minimum is an exception to the floor-area density in section 3. Where a function's share of the floor area is smaller than one unit, the function still has one unit, and the implied floor area of that unit may exceed its share (or, for the shelter hut, the whole facility). The exception overrides the density for that function only; every other function keeps its density.

## 5. Worked checks
- Clinic (the F22A example): installed 10, staff-supported 6, input-supported 4 → operational **4**. Degraded with full staff and supplies → **5**. No power or water where needed → **0**.
- Kitchen of 12 food units open half the interval → **6**.
- Workshop with 3 stations and two qualified workers → **2** (one station idle).
- Family house: 5 persons housed, no further bookkeeping.

## 6. Open decisions
Approve or change the floor-area densities, staffing ratios, unit definitions marked proposed (storage, power, livestock housing, residential, transport), the well and power defaults, and the minimum of one unit. Conversion of storage units to F17 stock volume and of livestock housing to F20A animals is by item volume and animal count and is not set here. The 8.4 text is not edited; its units stand.

## 7. Author decision DR-10 and recorded findings (2026-12-09)
**Decision (Option B).** The capacity framework, the formula above and every numerical value are kept, as Proposed adjustable defaults. Two editorial corrections were made without changing any value: the staffing ratio for medical and education now reads 3.3 (it printed a binary floating-point expansion), and the water and power sentence in section 3 now says 3 power units for the 3 kW example, since one power unit is 1 kW installed (the earlier "per kW" wording contradicted the unit definition). No capacity figure, production rate, staffing requirement or function was added.

**Floor area implied by the installed units** (units times the area per unit in section 3, against the facility area; nothing is normalized):

| Facility | Area (sq ft) | Implied area used (sq ft) | Percent of area | Over-allocated |
|---|---:|---:|---:|---|
| shelter hut | 150 | 200.0 | 133.3% | **yes** |
| small dwelling | 400 | 400.0 | 100.0% | no |
| family house | 1,000 | 1,000.0 | 100.0% | no |
| granary or storage | 600 | 437.5 | 72.9% | no |
| barn | 2,000 | 1,775.0 | 88.8% | no |
| workshop | 800 | 600.0 | 75.0% | no |
| office | 800 | 400.0 | 50.0% | no |
| kitchen or restaurant | 1,200 | 1,200.0 | 100.0% | no |
| clinic | 1,500 | 1,500.0 | 100.0% | no |
| school | 1,500 | 1,500.0 | 100.0% | no |
| warehouse | 3,000 | 3,000.0 | 100.0% | no |
| community hall or headquarters | 2,500 | 1,150.0 | 46.0% | no |
| multi-unit residence | 4,800 | 4,800.0 | 100.0% | no |
| industrial hall | 6,000 | 5,800.0 | 96.7% | no |

The warehouse (before the D4 correction of section 10: storage 38 units at 62.5 sq ft plus 1 transport bay at 1,000 sq ft, 3,375 sq ft, 112.5%) and the shelter hut (1 residential unit at 200 sq ft in 150 sq ft) imply more floor area than exists. They result from the rule in section 4 that a built function has at least one unit, which overrides the density. No source describes a shared-use arrangement that lets units overlap floor area, so these are contradictory allocations, not permitted sharing. Six other facilities use exactly 100% of their area and leave none for circulation; they are not contradictory.

**Demand.** The settlement service rating in DESIGN-NOTES 8.4 divides delivered by demand, but no rule sets demand for most functions. Only the approved unit definitions can fix it, and only for water and food (population divided by 10 per day):

| Function | Demand status | Basis |
|---|---|---|
| water | derivable in principle | 8.4: one unit meets one day's need of 10 people, so demand is population / 10 units a day |
| food | derivable in principle | 8.4: one unit meets one day's need of 10 people for food distribution, so demand is population / 10 units a day |
| medical | undefined | 8.4 defines the unit (one patient under care) but no rule says how many patients need care |
| education | undefined | 8.4 defines the unit (5 students) but no rule says how many students there are to teach |
| workshop | undefined | 8.4 defines the unit (one worker-station) but no rule says how many stations are demanded |
| storage | undefined | no demand definition; F17 stock volume conversion is not set (F22F section 6) |
| power | undefined | no demand definition for kW or power units |
| livestock | undefined | no demand definition; animal count is a campaign fact (F20A) |
| residential | undefined | persons housed has no demand definition against population |
| transport | undefined | no demand definition |
| sanitation | derivable in principle, but no function exists | 8.4 names sanitation in the same one-unit-per-10-people definition; F22F has no sanitation function |

Where demand is undefined, the operational capacity above can still be computed (it does not use demand), but the service rating, shortage and consumption comparisons cannot, and no demand figure is invented here.

**Needed utility.** The formula sets operational capacity to 0 when a needed utility is absent, but no source says which utilities exist (power, water, others), which functions need which, or how a utility differs from the consumables in section 3 (the clinic example says only "no power or water where needed"). The calculation therefore cannot be run without a decision this document does not make.

**Sanitation.** DESIGN-NOTES 8.4 approves a sanitation service unit (one day's need of 10 people), the F22 settlement record lists sanitation, and F22D 6.4 has a latrine pit and a septic system as infrastructure items with labor rates. F22F has no sanitation function, no facility has sanitation units, and no rule states which facilities require sanitation to operate. F20 treats sanitation only as a declared condition and feasibility limit.

**Findings.** RF-49 no sanitation function (blocking where sanitation is needed for operation); RF-50 floor-area over-allocation, warehouse 112.5% and shelter hut 133.3% (blocking); RF-51 the well output of 5 water units has no stated basis and does not vary with depth (Proposed default); RF-52 the power output of 3 units has no stated basis (Proposed default); RF-53 needed utility undefined (blocking); RF-54 demand undefined for most functions (blocking); RF-55 competencies are generic phrases rather than competency identifiers (nonblocking). All are unresolved for final publication review; the subsystem is not declared complete or playable.

## 8. Author decisions D3 and D4 (2026-12-09)
Values stay Proposed. No capacity, density, staffing or demand number is added. Reproduce with `python3 -I tools/integrity/facility_capacity.py` (key `d3`).

**Sanitation is a declared condition (D3).** A facility and the settlement record each state whether sanitation is **served** (a latrine pit and shelter, a septic or sanitation system of F22D 6.4, or an era-equivalent, serves them) or **not served**. No sanitation function or installed units are required. Where the GM or the players do record sanitation units (one unit meets one day's need of 10 people, DESIGN-NOTES 8.4), the sanitation service can be rated like the other services; where none are recorded it stays a declared condition. A medical or food function needs sanitation served (see the need table).

**Closed utility list (D3).** Utilities are exactly **water, sanitation and power**. No other utility category exists. A **utility** is a continuing supply delivered by installed infrastructure (a well or water line, a sanitation system, a power installation, or an era-equivalent service such as the Core lifestyle supply of F18A). A **consumable** is stock that is used up (food, fuel, medical supplies, feed, materials, hauled water in containers) and is counted in the input-supported term of section 1. Water delivered by a well or line is a utility; water carried and stored is a consumable.

**Utility need table (D3, Proposed).** A function needs a utility when this table says so or when the facility record declares it. The zero-capacity rule in section 1 applies only to a utility a function needs and that is absent (Signal Lost utilities can fail by a recorded event, F22B 4; Dead Zone facilities have no utility unless the record declares one).

| Function | Water | Sanitation | Power |
|---|---|---|---|
| medical | needed | needed | declared |
| food | needed | needed | declared |
| education, workshop, water, residential | declared | declared | declared |
| storage, power, livestock, transport | declared | declared | declared |

Every cell marked declared is a need only when the facility record states it. Residential has no default need: housing shelters persons even where services are short (shortages are handled by F20 conditions, not by zero capacity).

**Demand for the six rated services only (D3).** DESIGN-NOTES 8.4 rates six services, and demand exists only for them: water, sanitation and food, population divided by 10 service units a day; healthcare, the patients under care as recorded; education, the students enrolled divided by 5, as recorded; workshops, the worker-stations in use, as recorded. Storage, power, livestock, residential and transport have **capacity only**: they have no demand, no service rating and no shortage figure, and none is invented. This replaces the "undefined" statuses in section 7 for these functions, and the demand findings there are settled by it.

Worked check (all eras): a settlement of 50 persons needs 5 water units, 5 sanitation units and 5 food units a day; 20 students enrolled need 4 education units; the clinic of section 5 (installed 10, staff-supported 6, input-supported 4) is operational 4 with water and sanitation served and **0** if its water is absent. A facility that declares no utility need is never reduced to 0 by a missing utility.

**D4, approved portion.** The minimum-one-unit exception is stated explicitly in section 4. The warehouse storage figure (38) and the numerical correction are **not** changed; they await the author's approval (the finding RF-50 stays open).

Findings RF-49, RF-53 and RF-54 are closed by D3.

## 9. Block 3: utilities as three states and simple facility operation (author direction 2026-12-09)
**Standard play.** Each utility a facility needs is in one of three states, set once and changed only by events: **Available** (normal operation), **Limited** (restricted service or meaningful shortage: a function that needs it runs at half capacity, the degraded factor of F22C) and **Unavailable** (service failure or loss: a function that needs it stops). The utilities are the closed list of section 8: water, sanitation and power. Fuel is a consumable and communications are equipment and services under their existing rules; their importance is unchanged. Residential use is not tracked: a home needs no utility accounting, and a shortage there is handled by the F20 survival conditions and the story, not by a calculation. Core utilities are Available unless an event disrupts them (inside the F18A lifestyle); Signal Lost utilities are set by recorded events and may fail (F22B 4); Dead Zone utilities are whatever infrastructure actually exists (a well gives water Available, no well means Unavailable), so survival pressure stays.

**Specialized facilities keep their needs.** A clinic or kitchen needs water and sanitation; a workshop or industrial hall needs power where it declares powered equipment; the function formula of section 1 (staffed, supplied, working) runs only when a service is under pressure (section 2).

**Optional detail, not required for play.** Staffing ratios, floor-area densities, installed-unit counts, service demand and ratings, and the warehouse or storage staffing figures are optional detail for a GM who wants a settlement-operations ledger. A storage building needs no staff and no calculation: it holds what fits. Nothing in sections 3 to 8 is a mandatory spreadsheet.

## 10. D4 numerical correction: warehouse storage 38 to 32 (author decision 2026-12-09, RF-50)
The floor-area method is unchanged (units = floor(area x share / area per unit), minimum one unit as the explicit exception of section 4). The one-unit transport bay takes 1,000 sq ft first, so the warehouse storage share is the remaining 2,000 sq ft: 2,000 / 62.5 = **32 storage units** (was 38 from an unadjusted 80% share, 3,000 x 0.80 / 62.5 = 38.4). The warehouse now uses 3,000 of 3,000 sq ft (100%) and no longer over-allocates; storage staff for full operation (optional detail) 1.6. Rent, affordability and construction hours do not depend on storage units. The shelter hut keeps its one unit by the section 4 exception. Finding RF-50 is closed by this correction.
