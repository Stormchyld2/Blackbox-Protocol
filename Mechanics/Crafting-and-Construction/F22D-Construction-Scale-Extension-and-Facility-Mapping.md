# F22D — Construction scale extension and facility mapping (PROPOSED, D7)

Status: **Proposed (P), not canonical.** Developed under the author's decision of 2026-12-07 ("approved to develop, not automatically approved as final mechanics"). DESIGN-NOTES 7.4 is not edited. Reproduce every number with `python3 -I tools/integrity/construction_ladder.py`. Every typical area and complexity factor is an ASSUMPTION for approval; facilities are illustrative sizes, not canon.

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

Eleven of the fourteen exceed the approved 1,200-hour ceiling. Utilities and infrastructure (wells, water distribution, sanitation, power) have no floor area and are not mapped; they need a separate labor basis and remain open.

## 3. Competencies, materials and equipment (existing records only)
- **Competencies:** Carpentry G-041, Masonry G-042, Plumbing fundamentals G-043, Roofing G-044, Insulation and weatherproofing G-046, Building maintenance G-047 (the natural lead for F22C routine maintenance), Site measurement G-050, Earthen construction DZ-G-050, Dry stone construction DZ-G-051, Reconstruction engineering practice DZ-P-001. The governing skill is Construction (INT). Ownership of tools confers no competency.
- **Materials already catalogued:** softwood MAT-001, hardwood MAT-002, plywood MAT-003, wood screw MAT-012, nail MAT-016, hinge MAT-018, mild steel stock MAT-006, prepared paint MAT-035, prepared clay MAT-046, sand MAT-047, gravel MAT-048, prepared mortar material MAT-049, stone stock MAT-050, process water MAT-077. No quantities are proposed here; they belong to the construction materials reconciliation block.
- **Gaps (not invented here):** roofing material, insulation, glazing, pipe and wire, sanitary fittings, a cement or lime binder (sand and gravel exist, a binder for concrete does not), structural steel sections (only mild steel stock and sheet exist) and ventilation have no material record. See the facility rows in the tool output.
- **Equipment already catalogued:** 25 ft tape measure TL-0014, 48-inch box level TL-0015, 12-inch combination square TL-0016, 18-inch hand saw TL-0022, nonstructural masonry hand tool set CT-014 (Proposed), plus hammer, shovel, wheelbarrow, ladder, axe and chisel entries in the market tools file. **Absent:** scaffolding, hoist, formwork, crowbar, mattock, trowel, plane. The 13 specialist crafting tools remain Proposed and are not used here.

## 4. Consequences for the author
1. In Dead Zone the labor-only cost of a family house at the required level wage is up to 3,000 BVU (2,000 hours at the competency V wage of 12 BVU per 8-hour day; an upper bound because crews can be mixed), against starting funds of 100 BVU. Ownership by purchase or building from funds is out of reach for starting characters; custody, shared construction and agreements are the realistic routes. This is a consequence, not a price anchor.
2. Under the proposed annual upkeep (F22C) a family house needs 200 hours a year, about five work-weeks for one person.
3. Service-unit capacity per facility is **not** defined here. D7 option (a) (one service unit per facility per period) conflicts with the approved 8.4 service units and the clinic example (installed capacity 10), so capacity stays a recorded value on the facility record until the author decides.

## 5. Open decisions
Approve or change scales 8 to 10, the 2.0 hours per square foot, the complexity factors and the typical areas; decide how utilities are mapped; decide the service-unit rule above; and decide whether scale 9 and above requires the supervising lead.
