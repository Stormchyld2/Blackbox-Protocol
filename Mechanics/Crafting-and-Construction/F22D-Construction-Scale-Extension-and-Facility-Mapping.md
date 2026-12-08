# F22D — Construction scale extension and facility mapping (PROPOSED, D7)

Status: **Proposed (P) for section 6. Scales 8 to 10, supervising leads, mandatory stages from scale 8, the 14 facility mappings, 2.0 hours per square foot and the complexity factors were approved by the author on 2026-12-07 as adjustable defaults; section 6 (crew valuation, era mechanization, infrastructure) is not canonical.** Developed under the author's decision of 2026-12-07 ("approved to develop, not automatically approved as final mechanics"). DESIGN-NOTES 7.4 is not edited. Reproduce every number with `python3 -I tools/integrity/construction_ladder.py`. Every typical area and complexity factor is an ASSUMPTION for approval; facilities are illustrative sizes, not canon.

## 1. Extension of the approved ladder
The approved ladder ends at scale 7 (1,200 labor hours, 6 workers, competency V). Large facilities are not forced into it. Proposed additions, each about 2.5 times the previous:
| Scale | Labor hours | Max workers | Competency | Example |
|---:|---:|---:|---|---|
| 8 | 3,000 | 8 | V | family house, barn, workshop, office |
| 9 | 8,000 | 12 | V, plus a supervising lead | clinic, school, kitchen or restaurant, hall, warehouse |
| 10 | 20,000 | 20 | V, plus a supervising lead | multi-unit residence, industrial hall |
Scales 8 to 10 follow the existing rules unchanged: elapsed minimum = hours / crew (up to the maximum) plus curing; one D100 per declared stage; the competency gate and one level short under supervision at -10. A supervising lead (for scale 9 and above) holds competency V in the lead discipline or DZ-P-001 Reconstruction engineering practice (P). Stages are required at scale 8 and above (F21 already allows them from scale 5): site and foundation, structure, enclosure, services, finish. No percentages are fixed.

## 2. Hours per facility
Labor hours = typical floor area x hours per square foot x complexity factor.
- Hours per square foot: **2.0 for low-mechanization hand building (ASSUMPTION within the 2 to 2.5 range reported for hand-built houses; Open Source Ecology, a secondary source)**. The mechanized figure is **0.82** (SOURCE: US Bureau of Labor Statistics 1969, 1,337 on-site man-hours for a 1,622 sq ft new house). The mechanized figure is shown for comparison only, because Dead Zone is low-mechanization.
- Complexity factor (ASSUMPTION): 0.75 simple shells (hut, storage, barn, warehouse), 1.00 ordinary enclosed buildings, 1.25 buildings with equipment or services (workshop, school), 1.50 service-loaded buildings (kitchen, clinic, industrial hall).

| Facility | Typical area (sq ft) | Factor | Labor hours | Mechanized comparison | Scale | Crew max | Minimum days at full crew | Annual upkeep hours (F22C) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Shelter hut | 150 | 0.75 | 225 | 92 | 6 | 4 | 7.0 | 22 |
| Small dwelling | 400 | 1.00 | 800 | 328 | 7 | 6 | 16.7 | 80 |
| Family house | 1,000 | 1.00 | 2,000 | 820 | 8 | 8 | 31.2 | 200 |
| Granary or storage | 600 | 0.75 | 900 | 369 | 7 | 6 | 18.8 | 90 |
| Barn | 2,000 | 0.75 | 3,000 | 1,230 | 8 | 8 | 46.9 | 300 |
| Workshop | 800 | 1.25 | 2,000 | 820 | 8 | 8 | 31.2 | 200 |
| Office | 800 | 1.00 | 1,600 | 656 | 8 | 8 | 25.0 | 160 |
| Kitchen or restaurant | 1,200 | 1.50 | 3,600 | 1,476 | 9 | 12 | 37.5 | 360 |
| Clinic | 1,500 | 1.50 | 4,500 | 1,845 | 9 | 12 | 46.9 | 450 |
| School | 1,500 | 1.25 | 3,750 | 1,538 | 9 | 12 | 39.1 | 375 |
| Warehouse | 3,000 | 0.75 | 4,500 | 1,845 | 9 | 12 | 46.9 | 450 |
| Community hall or headquarters | 2,500 | 1.00 | 5,000 | 2,050 | 9 | 12 | 52.1 | 500 |
| Multi-unit residence (8 units) | 4,800 | 1.00 | 9,600 | 3,936 | 10 | 20 | 60.0 | 960 |
| Industrial hall | 6,000 | 1.50 | 18,000 | 7,380 | 10 | 20 | 112.5 | 1,800 |

Eleven of the fourteen exceed the approved 1,200-hour ceiling. Infrastructure without floor area has its own labor basis in section 6.4.

## 3. Competencies, materials and equipment (existing records only)
- **Competencies:** Carpentry G-041, Masonry G-042, Plumbing fundamentals G-043, Roofing G-044, Insulation and weatherproofing G-046, Building maintenance G-047 (the natural lead for F22C routine maintenance), Site measurement G-050, Earthen construction DZ-G-050, Dry stone construction DZ-G-051, Reconstruction engineering practice DZ-P-001. The governing skill is Construction (INT). Ownership of tools confers no competency.
- **Materials already catalogued:** softwood MAT-001, hardwood MAT-002, plywood MAT-003, wood screw MAT-012, nail MAT-016, hinge MAT-018, mild steel stock MAT-006, prepared paint MAT-035, prepared clay MAT-046, sand MAT-047, gravel MAT-048, prepared mortar material MAT-049, stone stock MAT-050, process water MAT-077. No quantities are proposed here; they belong to the construction materials reconciliation block.
- **Gaps (not invented here):** roofing material, insulation, glazing, pipe and wire, sanitary fittings, a cement or lime binder (sand and gravel exist, a binder for concrete does not), structural steel sections (only mild steel stock and sheet exist) and ventilation have no material record. See the facility rows in the tool output.
- **Equipment already catalogued:** 25 ft tape measure TL-0014, 48-inch box level TL-0015, 12-inch combination square TL-0016, 18-inch hand saw TL-0022, nonstructural masonry hand tool set CT-014 (Proposed), plus hammer, shovel, wheelbarrow, ladder, axe and chisel entries in the market tools file. **Absent:** scaffolding, hoist, formwork, crowbar, mattock, trowel, plane. The 13 specialist crafting tools remain Proposed and are not used here.

## 4. Consequences for the author
1. In Dead Zone the labor-only cost of a family house at the required level wage is up to 3,000 BVU (2,000 hours at the competency V wage of 12 BVU per 8-hour day; an upper bound because crews can be mixed), against starting funds of 100 BVU. Ownership by purchase or building from funds is out of reach for starting characters; custody, shared construction and agreements are the realistic routes. This is a consequence, not a price anchor.
2. Under the proposed annual upkeep (F22C) a family house needs 200 hours a year, about five work-weeks for one person.
3. Service capacity is function-specific, not one unit per facility: see [F22F](../../Rules/World-Systems/F22F-Facility-Service-Capacity.md) (Proposed).

## 5. Open decisions
Approved: scales, the 2.0 hours per square foot, complexity factors, typical areas, supervising leads. Still open: the section 6 crew mix, era factors, site factors, curing days and infrastructure rates; the service-unit rule is replaced by the function-specific capacities of block D.

## 6. Crew valuation, era mechanization and infrastructure (PROPOSED, added 2026-12-07)
The author approved scales 8, 9 and 10, supervising leads at 9 and 10, mandatory declared stages from scale 8, the 14 facility mappings, 2.0 hours per square foot (low mechanization) and the complexity factors as **adjustable defaults**. This section adds the pieces the author required. Reproduce with `python3 -I tools/integrity/construction_crew.py`. Crew shares, era factors, site factors, curing days and infrastructure rates are ASSUMPTIONs (the Core factor is the BLS 1969 ratio, 0.82 / 2.0).

### 6.1 Five things kept apart
**Labor hours** (work content), **elapsed time** (labor hours divided by crew, at 8 hours per worker-day, plus curing and waiting that more workers cannot shorten), **crew availability** (the ladder maximum is a ceiling, not a promise), **equipment and materials** (needed before a stage starts; a missing one blocks the stage, it does not add hours), and **site conditions and complexity** (multiply labor hours: easy 0.90, ordinary 1.00, difficult 1.25, severe 1.50, on top of the facility complexity factor). Curing defaults: timber frame 0 days, masonry or mortar 7, earthen 14, concrete 28.

### 6.2 Mixed-competency crew value (Dead Zone BVU)
Valuing every hour at the specialist wage overstates cost. Standard crew mix by labor hours: **15% lead at the required level, 35% skilled one level below, 50% general labor at level 2**. With wages 2, 3, 5, 8, 12 BVU per 8-hour day the blended wage per worker-day is level 1: 2.50, level 2: 2.65, level 3: 3.30, level 4: 4.45, level 5: 6.10 BVU. A family house (2,000 hours) is 1525 BVU at this mix against 3000 BVU if every hour were paid at level 5. Starting funds (100 BVU) still cannot buy it, so custody, shared construction and agreements remain the realistic routes. The mix is an **adjustable default** (author decision DR-06, 2026-12-08), not a mandatory distribution. A crew with a different composition uses its own shares with the same approved wage table: wage per worker-day = lead share × wage of the required level + skilled share × wage one level below (never below level 1) + general-labor share × wage of level 2; value = labor hours ÷ 8 × that wage. Shares must be exactly lead, skilled and labor, none negative, totalling 100%.

Worked example, family house (2,000 hours, 250 worker-days, required level 5; wages 12, 8 and 3 BVU for lead, skilled and general labor): the default 15/35/50 gives 1.8 + 2.8 + 1.5 = 6.10 BVU a day and **1,525 BVU**. A non-default 30/30/40 gives 3.6 + 2.4 + 1.2 = 7.20 BVU a day and **1,800 BVU**. Boundaries: 100% lead gives 12.00 a day and 3,000 BVU (the all-specialist upper bound); 50% skilled and 50% general labor with no lead gives 5.50 a day and 1,375 BVU. A composition with no lead at the required level is computed but its legality is **undefined**: whether the requirement for a lead at the required level (and the supervising lead at scales 9 and 10) permits it is not stated, and no rule is invented here.

**Recorded finding RF-32 (unresolved; not a decision that the table is wrong).** In the approved wage table general labor (level 2, 3 BVU a day) is paid more than the lead and skilled roles at required level 1 (lead 2, skilled 2), and more than the skilled role at required level 2 (lead 3, skilled 2). Blended wages for levels 1 and 2 (2.50 and 2.65) include this effect. No economic explanation is assumed and it is not assumed to be intentional. No wage floor, new wage or balancing change is made. The final comprehensive audit must determine whether the inversion is intentional, economically justified, or caused by inconsistent source tables.

### 6.3 Era mechanization
Hours in section 2 are the low-mechanization (Dead Zone) base. Multiply by the era factor: **Core 0.41** (powered tools, delivered materials, machine excavation (BLS 1969 mechanized house 0.82 h/sq ft)), **Signal Lost 0.70** (some powered tools and salvaged machinery, fuel and parts uncertain (ASSUMPTION)), **Dead Zone 1.00** (hand tools and draft animals; the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **era-adjusted** hours. A Dead Zone community that regains machinery earns the Signal Lost factor for projects that use it, which is a campaign fact the table does not decide.

| Facility | Scale (base) | Core hours | Signal Lost hours | Dead Zone hours | DZ mixed-crew BVU | DZ all-specialist BVU | DZ elapsed days at max crew |
|---|---:|---|---|---|---:|---:|---:|
| shelter hut | 6 | 92 (s5) | 158 (s6) | 225 (s6) | 125 | 225 | 7.0 |
| small dwelling | 7 | 328 (s6) | 560 (s7) | 800 (s7) | 610 | 1200 | 16.7 |
| family house | 8 | 820 (s7) | 1400 (s8) | 2000 (s8) | 1525 | 3000 | 31.2 |
| granary or storage | 7 | 369 (s6) | 630 (s7) | 900 (s7) | 686 | 1350 | 18.8 |
| barn | 8 | 1230 (s8) | 2100 (s8) | 3000 (s8) | 2288 | 4500 | 46.9 |
| workshop | 8 | 820 (s7) | 1400 (s8) | 2000 (s8) | 1525 | 3000 | 38.2 |
| office | 8 | 656 (s7) | 1120 (s7) | 1600 (s8) | 1220 | 2400 | 25.0 |
| kitchen or restaurant | 9 | 1476 (s8) | 2520 (s8) | 3600 (s9) | 2745 | 5400 | 44.5 |
| clinic | 9 | 1845 (s8) | 3150 (s9) | 4500 (s9) | 3431 | 6750 | 53.9 |
| school | 9 | 1538 (s8) | 2625 (s8) | 3750 (s9) | 2859 | 5625 | 46.1 |
| warehouse | 9 | 1845 (s8) | 3150 (s9) | 4500 (s9) | 3431 | 6750 | 46.9 |
| community hall or headquarters | 9 | 2050 (s8) | 3500 (s9) | 5000 (s9) | 3812 | 7500 | 59.1 |
| multi-unit residence | 10 | 3936 (s9) | 6720 (s9) | 9600 (s10) | 7320 | 14400 | 67.0 |
| industrial hall | 10 | 7380 (s9) | 12600 (s10) | 18000 (s10) | 13725 | 27000 | 140.5 |

### 6.3a Era and site factors: author decision DR-07 and worked comparison
**Decision (DR-07, 2026-12-08, Option B).** The era multipliers (Core 0.41, Signal Lost 0.70, Dead Zone 1.00), the site factors (easy 0.90, ordinary 1.00, difficult 1.25, severe 1.50), the curing durations (0, 7, 14, 28 days) and the stacking calculation (facility complexity already in the base hours, then era, then site, each multiplying, no cap) are **adjustable defaults**. They are not universally validated construction productivity rates. Approved with five unresolved findings (RF-33 to RF-37); not fully validated or publication-ready. No cap, revised multiplier or new mechanic is added.

**Labor hours and elapsed time stay separate.** Final labor hours = baseline hours × era factor × site factor (rounded once to a whole hour). Curing is calendar waiting. It is added to elapsed time only and is **never** added to labor hours, never paid as labor and never enters the BVU crew value of DR-06. Elapsed time is given below only at the facility's ladder maximum crew (8 workers for both projects), the one crew size the existing rules state; crew availability is a ceiling, not a promise, and no other crew size is assumed.

Same baseline project, 2,000 hours (family house, timber frame, curing 0 days; and workshop, masonry or mortar, curing 7 days):

| Era (factor) | Site (factor) | Final labor hours | Labor days at 8 workers | Elapsed, family house | Elapsed, workshop |
|---|---|---:|---:|---:|---:|
| Core (0.41) | easy (0.90) | 738 | 11.5 | 11.5 | 18.5 |
| Core (0.41) | ordinary (1.00) | 820 | 12.8 | 12.8 | 19.8 |
| Core (0.41) | severe (1.50) | 1,230 | 19.2 | 19.2 | 26.2 |
| Signal Lost (0.70) | easy (0.90) | 1,260 | 19.7 | 19.7 | 26.7 |
| Signal Lost (0.70) | ordinary (1.00) | 1,400 | 21.9 | 21.9 | 28.9 |
| Signal Lost (0.70) | severe (1.50) | 2,100 | 32.8 | 32.8 | 39.8 |
| Dead Zone (1.00) | easy (0.90) | 1,800 | 28.1 | 28.1 | 35.1 |
| Dead Zone (1.00) | ordinary (1.00) | 2,000 | 31.2 | 31.2 | 38.2 |
| Dead Zone (1.00) | severe (1.50) | 3,000 | 46.9 | 46.9 | 53.9 |

Stacking is shown without any cap: on a 1,000-hour baseline the lowest combination (Core, easy) gives 369 hours and the highest (Dead Zone, severe) gives 1,500, a spread of about 4.07 times. The difficult factor 1.25 is applied the same way. Elapsed-time figures for the Dead Zone ordinary rows equal the section 6.3 table (31.2 and 38.2 days).

**Findings (all unresolved for final publication review; no evidence, explanation or justification is invented):** RF-33 limited evidentiary basis for Core 0.41 (one 1969 house figure, 0.82 h per sq ft against 2.0, not validated against broader data); RF-34 no source for Signal Lost 0.70; RF-35 no source for the site factors; RF-36 no source for the curing durations; RF-37 uncapped stacking of modifiers. The final comprehensive audit must evaluate the evidentiary basis, cross-era consistency, stacking behavior and practical gameplay consequences.

### 6.4 Infrastructure without floor area
Infrastructure is measured in its own unit with low-mechanization hours per unit (ASSUMPTION), then adjusted by era and site like any facility. Examples use a stated quantity.

| Item | Unit | Hours per unit | Example quantity | Example hours (DZ) | Example hours (Core) | Lead competency | Level | Mixed-crew BVU (DZ) |
|---|---|---:|---:|---:|---:|---|---:|---:|
| hand-dug well, lined | foot of depth | 10 | 40 | 400 | 164 | G-043 or DZ-G-051 | 3 | 165 |
| water distribution, trenched | foot of line | 0.60 | 500 | 300 | 123 | G-043 | 3 | 124 |
| latrine pit and shelter | each | 24 | 1 | 24 | 10 | G-041 | 2 | 8 |
| septic or sanitation system | each | 80 | 1 | 80 | 33 | G-043 | 4 | 44 |
| small power installation | kW installed | 40 | 3 | 120 | 49 | G-043 | 4 | 67 |
| power wiring run | foot of run | 0.10 | 300 | 30 | 12 | G-043 | 3 | 12 |
| gravel track or road | foot of length at 10 ft width | 0.60 | 500 | 300 | 123 | G-050 | 2 | 99 |
| post-and-rail fence | foot of length | 0.30 | 1000 | 300 | 123 | G-041 | 1 | 94 |

Pipe, building wire and sanitary fittings are still material gaps (see the construction materials reconciliation); until the materials block adds them, those items are labor-only. Power installations above a few kW and large water systems are not mapped.

### 6.5 DESIGN-NOTES 7.4 reconciliation
After verification, DESIGN-NOTES 7.4 carries a pointer that the 1,200-hour ceiling is the **approved ladder**, and that scales 8 to 10 and the crew, era and infrastructure procedures here extend it as author-approved defaults. The approved rows and the rule text are unchanged.
