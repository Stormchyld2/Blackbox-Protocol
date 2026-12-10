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
Hours in section 2 are the low-mechanization (Dead Zone) base. Multiply by the era factor: **Core 0.41** (powered tools, delivered materials, machine excavation (BLS 1969 mechanized house 0.82 h/sq ft)), **Signal Lost 0.70** (some powered tools and salvaged machinery, fuel and parts uncertain (ASSUMPTION)), **Dead Zone 1.00** (hand tools and draft animals; the 2.0 h/sq ft low-mechanization base). The ladder scale is read from the **era-adjusted** hours. **The crew maximum is that scale's own** (N-1, author direction 2026-12-09): an era factor that moves a project to a lower scale gives it that scale's smaller crew maximum, one that moves it to a higher scale the larger, and the same crew maximum is used for every scheduling and elapsed-time figure. Hours, the ladder and curing are unchanged. A Dead Zone community that regains machinery earns the Signal Lost factor for projects that use it, which is a campaign fact the table does not decide.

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

**Labor hours and elapsed time stay separate.** Final labor hours = baseline hours × era factor × site factor (rounded once to a whole hour). Curing is calendar waiting. It is added to elapsed time only and is **never** added to labor hours, never paid as labor and never enters the BVU crew value of DR-06. Elapsed time is given below only at the maximum crew of the ladder scale read from the final era-adjusted hours (F22D 6.3, N-1), the one crew size the existing rules state for that scale; crew availability is a ceiling, not a promise, and no other crew size is assumed. Earlier versions of this table used the base scale's crew (8 workers) for every era; the Core rows that changed are listed in 6.3b.

Same baseline project, 2,000 hours (family house, timber frame, curing 0 days; and workshop, masonry or mortar, curing 7 days):

| Era (factor) | Site (factor) | Final labor hours | Crew at scale | Labor days at that crew | Elapsed, family house | Elapsed, workshop |
|---|---|---:|---|---:|---:|---:|
| Core (0.41) | easy (0.90) | 738 | 6 (scale 7) | 15.4 | 15.4 | 22.4 |
| Core (0.41) | ordinary (1.00) | 820 | 6 (scale 7) | 17.1 | 17.1 | 24.1 |
| Core (0.41) | severe (1.50) | 1,230 | 8 (scale 8) | 19.2 | 19.2 | 26.2 |
| Signal Lost (0.70) | easy (0.90) | 1,260 | 8 (scale 8) | 19.7 | 19.7 | 26.7 |
| Signal Lost (0.70) | ordinary (1.00) | 1,400 | 8 (scale 8) | 21.9 | 21.9 | 28.9 |
| Signal Lost (0.70) | severe (1.50) | 2,100 | 8 (scale 8) | 32.8 | 32.8 | 39.8 |
| Dead Zone (1.00) | easy (0.90) | 1,800 | 8 (scale 8) | 28.1 | 28.1 | 35.1 |
| Dead Zone (1.00) | ordinary (1.00) | 2,000 | 8 (scale 8) | 31.2 | 31.2 | 38.2 |
| Dead Zone (1.00) | severe (1.50) | 3,000 | 8 (scale 8) | 46.9 | 46.9 | 53.9 |

Stacking is shown without any cap: on a 1,000-hour baseline the lowest combination (Core, easy) gives 369 hours and the highest (Dead Zone, severe) gives 1,500, a spread of about 4.07 times. The difficult factor 1.25 is applied the same way. Elapsed-time figures for the Dead Zone ordinary rows equal the section 6.3 table (31.2 and 38.2 days).

**Findings (all unresolved for final publication review; no evidence, explanation or justification is invented):** RF-33 limited evidentiary basis for Core 0.41 (one 1969 house figure, 0.82 h per sq ft against 2.0, not validated against broader data); RF-34 no source for Signal Lost 0.70; RF-35 no source for the site factors; RF-36 no source for the curing durations; RF-37 uncapped stacking of modifiers. The final comprehensive audit must evaluate the evidentiary basis, cross-era consistency, stacking behavior and practical gameplay consequences.

### 6.3b N-1: crew maximum follows the era-read scale (author direction 2026-12-09)
**Direction.** F22D 6.3 reads the ladder scale from the era-adjusted hours; the elapsed-time tables had used the crew maximum of the base (Dead Zone) scale instead. They now use the crew maximum of the scale actually read. Hours, the ladder (scales 1 to 10), the worker-day rule (labor hours / (crew x 8)), curing and the era and site factors are unchanged; no crew size or multiplier is added. Reproduce with `python3 -I tools/integrity/construction_crew.py`.

**Core family house.** 2,000 x 0.41 = 820 hours is scale 7 (1,200 hours, 6 workers): 820 / (6 x 8) = **17.1 days**, curing 0. The earlier 12.8 days was 820 / (8 x 8), the crew of scale 8. Signal Lost (1,400 hours, scale 8) and Dead Zone (2,000 hours, scale 8) are unchanged, 21.9 and 31.2 days. All 14 Dead Zone figures are unchanged (the era-read scale is the base scale); 17 of the 28 Core and Signal Lost figures change, listed here (only these):

| Facility | Era | Era hours | Scale | Crew at scale | Previous elapsed days (base-scale crew) | Corrected elapsed days |
|---|---|---:|---:|---:|---:|---:|
| shelter hut | Core | 92 | 5 | 3 | 2.9 | 3.8 |
| small dwelling | Core | 328 | 6 | 4 | 6.8 | 10.2 |
| family house | Core | 820 | 7 | 6 | 12.8 | 17.1 |
| granary or storage | Core | 369 | 6 | 4 | 7.7 | 11.5 |
| workshop | Core | 820 | 7 | 6 | 19.8 | 24.1 |
| office | Core | 656 | 7 | 6 | 10.2 | 13.7 |
| office | Signal Lost | 1120 | 7 | 6 | 17.5 | 23.3 |
| kitchen or restaurant | Core | 1476 | 8 | 8 | 22.4 | 30.1 |
| kitchen or restaurant | Signal Lost | 2520 | 8 | 8 | 33.2 | 46.4 |
| clinic | Core | 1845 | 8 | 8 | 26.2 | 35.8 |
| school | Core | 1538 | 8 | 8 | 23.0 | 31.0 |
| school | Signal Lost | 2625 | 8 | 8 | 34.3 | 48.0 |
| warehouse | Core | 1845 | 8 | 8 | 19.2 | 28.8 |
| community hall or headquarters | Core | 2050 | 8 | 8 | 28.4 | 39.0 |
| multi-unit residence | Core | 3936 | 9 | 12 | 31.6 | 48.0 |
| multi-unit residence | Signal Lost | 6720 | 9 | 12 | 49.0 | 77.0 |
| industrial hall | Core | 7380 | 9 | 12 | 74.1 | 104.9 |

The required competency level of a scale that changes with the era (for example the hut, scale 5 level III in Core and scale 6 level IV in Dead Zone) is not addressed here and is not changed.

### 6.4 Infrastructure without floor area
Infrastructure is measured in its own unit with low-mechanization hours per unit (ASSUMPTION), then adjusted by era and site like any facility. Examples use a stated quantity.

| Item | Unit | Hours per unit | Example quantity | Example hours (DZ) | Example hours (Core) | Lead competency | Level | Mixed-crew BVU (DZ) |
|---|---|---:|---:|---:|---:|---|---:|---:|
| hand-dug well, lined | foot of depth | 10 | 40 | 400 | 164 | G-043 or DZ-G-051 | 3 | 165 |
| water distribution, trenched | foot of line | 0.60 | 500 | 300 | 123 | G-043 | 3 | 124 |
| latrine pit and shelter | each | 24 | 1 | 24 | 10 | G-041 | 2 | 8 |
| septic or sanitation system | each | 80 | 1 | 80 | 33 | G-043 | 4 | 44 |
| small power installation | kW installed | 40 | 3 | 120 | 49 | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | 4 | 67 |
| power wiring run | foot of run | 0.10 | 300 | 30 | 12 | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | 3 | 12 |
| gravel track or road | foot of length at 10 ft width | 0.60 | 500 | 300 | 123 | G-050 | 2 | 99 |
| post-and-rail fence | foot of length | 0.30 | 1000 | 300 | 123 | G-041 | 1 | 94 |

Pipe, building wire and sanitary fittings are still material gaps (see the construction materials reconciliation); until the materials block adds them, those items are labor-only. Power installations above a few kW and large water systems are not mapped.

### 6.4a Infrastructure rates: author decision DR-08, worked examples and findings
**Decision (DR-08, 2026-12-08, Option B; provisional).** All eight rates in 6.4 are retained without modification as **unsourced, adjustable gameplay defaults**. They are not verified engineering or construction standards. No rate, modifier, multiplier or mechanic is added. The infrastructure subsystem is **not** declared reconciled, gameplay-complete or publication-ready.

**Worked examples.** Each uses the existing formula: baseline hours = rate × quantity; era hours = baseline × era factor (Core 0.41, Signal Lost 0.70, Dead Zone 1.00), rounded to a whole hour; site factor ordinary 1.00 except the last column, which applies the severe site factor 1.50 to the Dead Zone figure. **The quantities are example inputs only, not canonical requirements.**

| Item | Unit | Example input quantity | Hours per unit | Baseline hours | Core hours | Signal Lost hours | Dead Zone hours | Dead Zone, severe site |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| hand-dug well, lined | foot of depth | 40 | 10 | 400 | 164 | 280 | 400 | 600 |
| water distribution, trenched | foot of line | 500 | 0.60 | 300 | 123 | 210 | 300 | 450 |
| latrine pit and shelter | each | 1 | 24 | 24 | 10 | 17 | 24 | 36 |
| septic or sanitation system | each | 1 | 80 | 80 | 33 | 56 | 80 | 120 |
| small power installation | kW installed | 3 | 40 | 120 | 49 | 84 | 120 | 180 |
| power wiring run | foot of run | 300 | 0.10 | 30 | 12 | 21 | 30 | 45 |
| gravel track or road | foot of length at 10 ft width | 500 | 0.60 | 300 | 123 | 210 | 300 | 450 |
| post-and-rail fence | foot of length | 1000 | 0.30 | 300 | 123 | 210 | 300 | 450 |

Values in BVU at the DR-06 default crew mix are in the 6.4 table and are unchanged.

**Competency mapping review (mapping not changed).** Reviewed against the substantive review register of 2026-11-26. The candidate ids are listed for the author's reference only; none is substituted and none is a decision.

| Item | Mapped lead competency | Assessment | Registry note | Related ids in the registry |
|---|---|---|---|---|
| hand-dug well, lined | G-043, DZ-G-051 | mismatch in part | G-043 is Plumbing fundamentals (not excavation); DZ-G-051 Dry stone construction fits the lining only | DZ-G-019 |
| water distribution, trenched | G-043 | consistent | G-043 Plumbing fundamentals fits pipe laying | none |
| latrine pit and shelter | G-041 | partial | G-041 Carpentry fits the screen and shelter, not the pit or lining | DZ-G-022 |
| septic or sanitation system | G-043 | consistent in part | G-043 Plumbing fundamentals fits tank connections and field piping; sanitation competencies also exist | DZ-G-021 |
| small power installation | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | remapped (D1) | D1 (2026-12-09) maps electrical work to G-071 Electrical fundamentals, DZ-G-047 Low-power electrical distribution (Dead Zone) and SL-G-011 Temporary power distribution (Signal Lost); G-043 no longer applies | G-071, DZ-G-047, SL-G-011, G-073, G-074 |
| power wiring run | G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power) | remapped (D1) | D1 (2026-12-09) maps electrical work to G-071 Electrical fundamentals, DZ-G-047 Low-power electrical distribution (Dead Zone) and SL-G-011 Temporary power distribution (Signal Lost); G-043 no longer applies | G-071, DZ-G-047, SL-G-011 |
| gravel track or road | G-050 | partial | G-050 is Site measurement (measuring, not grading or surfacing) | DZ-G-053 |
| post-and-rail fence | G-041 | consistent | G-041 Carpentry fits posts, rails and fixing | none |

**Material dependencies (reference only; no quantity, price or record is created or duplicated).**

| Item | Materials already named in existing or Proposed records, and what is undefined |
|---|---|
| hand-dug well, lined | lining stone MAT-050 and mortar MAT-049 exist; binder MAT-100 is Proposed (F22H); quantity per foot undefined |
| water distribution, trenched | pipe MAT-093 and MAT-094 are Proposed (F22H), not approved; quantity per foot of line undefined |
| latrine pit and shelter | timber MAT-001 and nail MAT-016 exist; no lining or fixture requirement stated; MAT-096 toilet fixture is Proposed |
| septic or sanitation system | no tank record; MAT-093 and MAT-094 pipe and MAT-096 fixture are Proposed; no quantities |
| small power installation | building wire MAT-095 is Proposed; power source, battery and control equipment appear only in market catalogues and F22D does not say whether they are part of the installation |
| power wiring run | building wire MAT-095 is Proposed (1 BVU per foot is a Proposed value); quantity per foot of run undefined |
| gravel track or road | gravel MAT-048 exists (trade unit cubic yard in F22H); depth of surfacing undefined, so volume cannot be computed |
| post-and-rail fence | timber MAT-001 (board foot is a Proposed trade unit) and nail MAT-016 exist; posts and rails per foot undefined; no fence wire record |

**Findings (RF-38 to RF-43).** RF-38 the eight labor rates are unsourced. RF-39 the electrical items (small power installation, power wiring run) are mapped to G-043 Plumbing fundamentals and no electrical competency is mapped although electrical competencies exist in the registry; this is blocking for gameplay completeness and publication readiness but does not block the provisional approval of the rate table. RF-40 the well, latrine and gravel track mappings cover only part of the work. RF-41 pipe, building wire and sanitary materials exist only as Proposed F22H records and are not approved. RF-42 no per-unit material quantities are defined for any of the eight items. RF-43 the era and site factors are applied to infrastructure as if it were a facility, though some rates are method-specific (a hand-dug well has no machine-dug alternative in Core).

### 6.4b Competency mapping: author decision D1 (2026-12-09)
**Decision (D1, approved).** Electrical work (small power installation, power wiring run) is led by an existing electrical competency by era: G-071 Electrical fundamentals (any era, the Core and Signal Lost default), SL-G-011 Temporary power distribution (Signal Lost temporary installations) and DZ-G-047 Low-power electrical distribution (Dead Zone). No competency is created. Required levels, hours, rates and mixed-crew values are unchanged.

**Excavation and grading are general labor under the designated lead.** Digging the well shaft, the latrine pit and trenches, and grading a gravel track need no competency of their own; they are done by the general-labor share of the crew (6.2) under the lead competency in the 6.4 table (well: G-043 or DZ-G-051; latrine pit: G-041; gravel track: G-050). The lead competency governs the check for the whole project, and no excavation gate is added.

**Dead Zone maintenance note.** Once built, a Dead Zone well, latrine and track are kept up by the existing maintenance competencies: DZ-G-019 Manual well maintenance (well), DZ-G-022 Composting sanitation (latrine pit) and DZ-G-053 Community road maintenance (gravel track). They are maintenance competencies and do not lead construction.

Findings RF-39 and RF-40 are closed by this decision.

### 6.5 DESIGN-NOTES 7.4 reconciliation
After verification, DESIGN-NOTES 7.4 carries a pointer that the 1,200-hour ceiling is the **approved ladder**, and that scales 8 to 10 and the crew, era and infrastructure procedures here extend it as author-approved defaults. The approved rows and the rule text are unchanged.

### 6.5a Source authority and generic size-class reconciliation (author decision DR-09, 2026-12-09)
**Decision (DR-09, Option B).** F22D is confirmed as the authoritative source for named-facility construction requirements. The generic classes in DESIGN-NOTES 7.4 remain rough defaults for structures without an applicable approved mapping. Approved F22D values and the 7.4 values are both unchanged; no value is replaced, no formula added. Approved with documented unresolved findings (RF-44 to RF-48); not fully reconciled or publication-ready.

**Source check.** The 7.4 pointer (2026-12-07) already says F22D governs a named facility. F21 and F22 state only that F21 governs project requirements, labor and completion and do not mention F22D; the glossary index lists F22D. No source contradicts the precedence below. The generic bullet is copied unchanged in `Development/GAP-REGISTER.md`, where it carries no pointer. Section 6 here is still Proposed; the precedence applies to the approved parts (scales 8 to 10 and the 14 mappings, section 1 and 2).

**Precedence.** 1. The approved F22D named-facility mapping. 2. Applicable approved structure-specific rules (the only one found is the F22D 6.4 infrastructure rates, provisional under DR-08). 3. The generic 7.4 size class when no authoritative mapping exists. A generic value remains appropriate for structures such as the cabin and shed that have no F22D row. **The shed is therefore mapped (RF-46):** generic Small class, 40 base hours, crew 2, with era hours and the ladder scale read from the 6.5b table (Small row) exactly as for any unmapped structure; no F22D row or new value is needed. F22D rows carry no separate identifier, so the row name is used below.

| Structure | F22D row | Generic class | Generic hours | F22D hours (Dead Zone base) | Difference | Percent of generic | Crew generic / F22D | Authority |
|---|---|---|---:|---:|---:|---:|---|---|
| latrine | F22D 6.4 item: latrine pit and shelter | Small | 40 | 24 | −16 | −40.0% | 2 / not stated | F22D 6.4 item (rate provisional under DR-08; example quantity one) |
| workshop | workshop | Medium | 400 | 2,000 | +1,600 | +400.0% | 6 / 8 | approved F22D named-facility mapping |
| clinic | clinic | Large | 2,000 | 4,500 | +2,500 | +125.0% | 12 / 12 | approved F22D named-facility mapping |
| barn | barn | Large | 2,000 | 3,000 | +1,000 | +50.0% | 12 / 8 | approved F22D named-facility mapping |

Percent is (F22D − generic) ÷ generic. The latrine comparison uses the F22D 6.4 rate for one unit (provisional, example quantity of one).

**Not comparable or unmapped.** Section 7.4 names the shed and the defensive wall; F22D has no mapping for either, so the generic default applies by precedence 3.

| Structure | Generic class | Generic hours | Generic crew | Why no comparison |
|---|---|---:|---:|---|
| shed | Small | 40 | 2 | no F22D row or item named shed |
| cabin | Medium | 400 | 6 | no F22D row named cabin (small dwelling and shelter hut are not declared equivalents) |
| water system | Major | 8,000+ | 30 | F22D 6.4 has per-unit items only (well, line, septic); comparison needs a quantity that no source states |
| defensive wall | Major | 8,000+ | 30 | no F22D row or per-length item for a defensive wall (the post-and-rail fence is not one) |

**Era factors.** The generic classes state no era or mechanization level. F22D 6.3 says its hours are the low-mechanization (Dead Zone) base and multiplies them by the era factors (Core 0.41, Signal Lost 0.70, Dead Zone 1.00); F22G uses the era-adjusted F22D hours. No source says whether the generic class hours are era-neutral, a Dead Zone base or something else, and no factor is applied to them here. Applying the F22D factors does not reproduce the generic values in any single era:

| Structure | Generic hours | Core (percent of generic) | Signal Lost | Dead Zone |
|---|---:|---|---|---|
| latrine | 40 | 10 (−75.0%) | 17 (−57.5%) | 24 (−40.0%) |
| workshop | 400 | 820 (+105.0%) | 1,400 (+250.0%) | 2,000 (+400.0%) |
| clinic | 2,000 | 1,845 (−7.8%) | 3,150 (+57.5%) | 4,500 (+125.0%) |
| barn | 2,000 | 1,230 (−38.5%) | 2,100 (+5.0%) | 3,000 (+50.0%) |

**Findings (all unresolved for final publication review; not downgraded because the calculations pass):** RF-44 the generic classes and the approved F22D values disagree for the named facilities above; RF-45 the application of era factors to the generic classes is undefined; RF-46 no F22D mapping for the shed; RF-47 no F22D mapping for the defensive wall, whose generic class is open-ended (8,000+ hours) with a crew of 30 against a ladder maximum of 20; RF-48 F21 and F22 do not point to F22D and a duplicate of the generic bullet in the gap register carries no pointer.

### 6.5b Generic size classes: base, eras and the wall (author decision D2, 2026-12-09)
**Decision (D2, approved with consistency verification).** The generic hours in DESIGN-NOTES 7.4 (Small 40, Medium 400, Large 2,000, Major 8,000+) are the **Dead Zone low-mechanization base**, the same base as every F22D named-facility value. For an unmapped structure the era hours are the base hours times the approved era factor (Core 0.41, Signal Lost 0.70, Dead Zone 1.00; site factors as in 6.3a), rounded to a whole hour. The ladder scale and its crew maximum are then read from the era hours (6.3b). A named facility still follows precedence 1 in 6.5a (its F22D row), so the disagreement in 6.5a between a generic value and a named-facility value is settled by that precedence, not by averaging. No factor, hour or crew value is added.

| Generic class | Dead Zone base hours | Core hours (scale, crew max) | Signal Lost hours (scale, crew max) | Dead Zone hours (scale, crew max) |
|---|---:|---|---|---|
| Small (shed, latrine) | 40 | 16 (3, 2) | 28 (4, 2) | 40 (4, 2) |
| Medium (cabin, workshop) | 400 | 164 (6, 4) | 280 (6, 4) | 400 (6, 4) |
| Large (clinic, barn) | 2,000 | 820 (7, 6) | 1,400 (8, 8) | 2,000 (8, 8) |
| Major (water system, defensive wall) | 8,000 | 3,280 (9, 12) | 5,600 (9, 12) | 8,000 (9, 12) |

**Defensive wall and other open-ended Major projects.** The wall has no F22D row and no per-length rate. Its Dead Zone base hours are **declared once**, before work begins, in the project record (at least 8,000), with the stage plan required at scale 8 and above (section 1). This declaration is the only definition of the hours; every later procedure (era hours, scale, crew, elapsed days, cost in 6.2) refers to the declared figure and does not restate or re-derive it. The era hours then follow the rule above. The crew maximum is the ladder maximum of the scale read, which reaches 20 only at scale 10 (era hours above 8,000 up to 20,000); no crew above 20 exists.

**Consistency verification and reported conflicts (not changed here).**
1. The crew of 20 is consistent with the approved crew model: it is the scale 10 maximum of 6.3b and section 1, and the unmapped Major example (8,000 hours, scale 9) has a crew maximum of 12, not 20.
2. DESIGN-NOTES 7.4 prints crew 6, 12 and 30 for Medium, Large and Major. Against the ladder at the Dead Zone base the crew maxima are 4, 8 and 12. The approved 7.4 text is not edited and this procedure does not use its printed crews; elapsed time follows 6.3b. Which crew governs is reported to the author for decision.
3. The ladder has no scale above 10. A wall whose era hours exceed 20,000 is outside the ladder, and no source says how it is staged or timed. Reported to the author; no rule is added.

Findings RF-44 and RF-45 are closed by this decision. RF-47 remains open for the reported conflicts above.

### 6.5c Ladder governs crews; projects above scale 10 are divided (author decision 2026-12-09, RF-47)
**Decision.** The F22D ladder (section 1 and 6.3b) governs crew size for every structure. Where DESIGN-NOTES 7.4 prints a different crew (6, 12 and 30 for Medium, Large and Major), **the ladder crew applies and the 7.4 figure is superseded**; the 7.4 text is not edited. The standard maximum crew is **20** (scale 10).

**Projects above scale 10.** A project whose era hours exceed 20,000 is **divided into independently executable subprojects**, each at most 20,000 era hours, each with its own declared hours (declared once, 6.5b), its own stage plan, its own crew of at most 20 and its own checks, using the existing procedure of section 7 unchanged. The whole is finished when every subproject is finished; subprojects may run one after another or at the same time with separate crews. No scale above 10, no crew above 20 and no productivity formula is added. Example: a defensive wall of 30,000 Dead Zone base hours is two subprojects of 15,000 hours (scale 10, crew 20, 93.8 days each at full crew).

Findings RF-47 is closed by this decision (the printed crews are superseded and the open-ended case is divided).

## 7. Block 3: ordinary construction at the table (author direction 2026-12-09)
This section is the standard procedure. It changes no value; sections 1 to 6 are the lookups and the optional detail behind it.

1. **What.** Name the structure: one of the 14 facilities of section 2, an infrastructure item of 6.4, or an unmapped structure (a generic class, 6.5b).
2. **Materials.** Gather the structure's recorded materials (F22H and the catalogue records of section 3). Where no quantity is recorded, the GM records the list once before work starts; it is never recomputed.
3. **Competency.** The lead competency at the listed level (section 2, 6.4, 6.4b). One level short is allowed under supervision at -10; ownership of tools confers no competency.
4. **Time.** Read the **hours for the era** from the table in 6.3 and the **days at full crew** from section 2 (Dead Zone) or 6.3b (Core and Signal Lost). With half the crew the days double, with a quarter they quadruple; add curing days (timber 0, masonry 7, earthen 14, concrete 28). No wage, crew-mix, productivity or site-factor arithmetic is done at the table.
5. **Checks and result.** One D100 per stage; stages are required only for major projects (scale 8 and above: site and foundation, structure, enclosure, services, finish), because each stage is a real decision about what to build first and what to leave unfinished. Success gives a usable structure with its function (F22F); a failed stage costs time or materials as the GM rules; quality or condition is recorded as usable, degraded, unusable or destroyed (F22C).
   **Default for a failed stage** (used only when no more specific established rule or previously announced consequence applies; an announced consequence always wins): (1) time and materials already spent remain spent; (2) the stage is recorded **Failed / Pending Rework**; (3) work may continue to later stages without automatically repeating the failed check, subject to existing completion requirements and prerequisites (competency, structural dependence of later stages); (4) the group may **redo that stage** as a new attempt, paying its applicable time and material costs again; (5) the stage is **unusable** or **destroyed** only when an existing authoritative rule requires it, when that result was announced beforehand, or on a natural 100 under the critical-failure rule. **A Failed / Pending Rework stage does not count as a successfully completed stage.** The structure receives the function of F22F only when every required stage has succeeded, so a project with a Failed / Pending Rework stage is not complete until that stage is redone and succeeds; meanwhile the GM may rule that a later stage cannot proceed where it structurally depends on the failed one. The default adds no number and bypasses no competency gate.
   *Stage status and building condition are different records.* "Failed / Pending Rework" is the status of a construction stage. **Degraded** is reserved for the F22C building-condition classification (enclosure or services damaged or lost, foundation and structure sound; half capacity), and F22C's Unusable and Destroyed classifications are unchanged. A stage status never sets a building condition by itself; the building condition is classified only by the F22C criteria.

**Three sizes.** A *small repair* (scale 1 to 3) is one check with no stages. *Ordinary construction* (scale 4 to 7) is one check. A *major project* (scale 8 and above, including a fortified compound, a workshop complex or infrastructure) is staged and keeps the full lookup depth above.

**Optional detail, not required for play.** The mixed-crew BVU valuation (6.2), era and site factor arithmetic (6.3a), crew-maximum productivity (6.3b), the generic class table (6.5b) and the infrastructure labor rates (6.4a) remain for a GM who wants to price or plan a project; the standard procedure never needs them.
