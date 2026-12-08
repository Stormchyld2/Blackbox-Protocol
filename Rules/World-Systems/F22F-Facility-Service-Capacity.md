# F22F — Facility service capacity (PROPOSED)

Status: **Proposed (P), not canonical.** Developed under the author's decision of 2026-12-07 rejecting a universal one-service-unit-per-facility rule. The approved service units (DESIGN-NOTES 8.4) and the F22 rule capacity = min(installed, staffing-supported, input-supported) are kept unchanged; this document adds the function-specific units and defaults the approved text lacks. Reproduce with `python3 -I tools/integrity/facility_capacity.py`. Densities and staffing ratios are ASSUMPTIONs for approval; facilities are illustrative.

## 1. Rule
Each facility has one or more **functions**. Each function has an **installed capacity** (what the building and fixed equipment can provide) and an **operational capacity** (what it actually delivers this interval):

**operational = min(installed × condition × operating time, staffing-supported, input-supported); 0 if a needed utility is absent.**

- *Condition* follows F22C: usable 1.0, degraded 0.5 (half capacity), unusable 0.
- *Operating time* is the share of the interval the facility is open or powered (1.0 by default).
- *Staffing-supported* is the units the present staff can run: staff present divided by the staff per 10 units, times 10, and only staff who hold the competency count.
- *Input-supported* is the units the consumables on hand can supply (food, fuel, medical supplies, feed, materials).
- A new room, bed or machine adds installed capacity only; it does not raise delivery by itself (F22A).

## 2. Simple default, optional detail
**Simple:** record one main function, take installed units from the table (area divided by area per unit), and each interval ask only whether it is staffed, supplied and in working condition. A residence is just persons housed. **Detail:** split functions, track staff and inputs per unit, and apply operating time. Use the detail only when a service is under pressure.

## 3. Function units
| Function | Unit | Floor area per installed unit (sq ft) | Staff per 10 units | Competency | Consumable |
|---|---|---:|---:|---|---|
| medical | patient under care (approved) | 150 | 3.29999999999999982236431605997495353221893310546875 | medical competency | medical supplies |
| workshop | worker-station (approved) | 200 | 10 | trade competency of the shop | materials and fuel or power |
| storage | storage unit = 50 sq ft usable floor, about 250 cubic ft stacked (P) | 62.5 | 0.5 | none | none |
| food | food unit = one day's food for 10 people (approved) | 100 | 2.5 | food preparation | food stock, fuel, water |
| water | water unit = one day's water for 10 people (approved) | 0 | 1 | plumbing or well competency | power or labor to lift |
| power | power unit = 1 kW installed for 8 operating hours (P) | 0 | 2 | electrical competency | fuel, sun or flow |
| livestock | animal housed (P) | 50 | 0.5 | stock handling | feed and water (F20A) |
| residential | person housed (P) | 200 | 0 | none | none |
| transport | vehicle bay or loading position (P) | 1000 | 2 | driving or handling | fuel or draft feed |
| education | 5 students (approved) | 150 | 3.29999999999999982236431605997495353221893310546875 | teaching | materials |

Water and power have no floor-area basis: they come from infrastructure (a lined hand-dug well gives 5 water units, a small power installation 3 power units per kW). Approved units are marked; the others are proposed.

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
| warehouse | 3000 | storage 38; transport 1 |
| community hall or headquarters | 2500 | residential 2; education 5 |
| multi-unit residence | 4800 | residential 24 |
| industrial hall | 6000 | workshop 24; transport 1 |

A built function has at least one unit. Shares of floor area devoted to each function are assumptions (the tool lists them).

## 5. Worked checks
- Clinic (the F22A example): installed 10, staff-supported 6, input-supported 4 → operational **4**. Degraded with full staff and supplies → **5**. No power or water where needed → **0**.
- Kitchen of 12 food units open half the interval → **6**.
- Workshop with 3 stations and two qualified workers → **2** (one station idle).
- Family house: 5 persons housed, no further bookkeeping.

## 6. Open decisions
Approve or change the floor-area densities, staffing ratios, unit definitions marked proposed (storage, power, livestock housing, residential, transport), the well and power defaults, and the minimum of one unit. Conversion of storage units to F17 stock volume and of livestock housing to F20A animals is by item volume and animal count and is not set here. The 8.4 text is not edited; its units stand.
