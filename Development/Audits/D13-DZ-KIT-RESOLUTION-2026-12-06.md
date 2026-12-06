# D13 — Dead Zone occupation kits: resolution of the 57 unpriceable kits (2026-12-06)

**Status.** Resolution applied as a **proposed, provisional** record; the Dead Zone catalogue itself is unchanged. Kits are free and never deducted from starting funds (D1). No placeholder prices, no dollar prices and no silent substitution: every use of an equivalent is listed here and in `D13-DZ-KIT-ARCHETYPE-RESOLUTION-2026-12-06.json`. Figures are derived by `tools/integrity/dz_kits.py` and pinned by `tests/canonical-integrity-dz-kits.test.mjs`. K = 4 (approved baseline).

## 1. Findings

- 121 Dead Zone occupation kits. **64** are priced entirely from the Dead Zone catalogue (catalogue-only range 21.00–84.50 BVU). **57** contain at least one of **nine** archetypes that the Dead Zone product set omits.
- Authority checked: the nine archetypes exist in the definitive Core catalogue (five products each) and carry their own era access codes; none is coded Unavailable (U) in the Dead Zone; no kit lists an item missing from both catalogues, no kit duplicates an item, and no Dead Zone kit lists an item as unavailable in the era (`unavailableInEra` is empty for all 121).
- Cause by archetype: one is a genuine catalogue omission (EQ-052 is Common in the Dead Zone yet absent); the other eight are coded Restricted or Rare in the Dead Zone, and the Dead Zone product set includes only some Rare archetypes (32 of 60), so these were left out of the shared set rather than excluded by era. The archetype records (sale unit, weight) come from the Core catalogue.

## 2. Resolution record (provisional)

| Archetype | Item (Core catalogue) | Core / SL / DZ access | Weight (oz) | Equivalent | Points | BVU | Kits affected |
|---|---|---|---:|---|---:|---:|---:|
| EQ-052 | Compact specialist tool set | R/C/C | 4 | EQ-037 | 20 | 5.00 | 6 |
| EQ-091 | High visibility work vest | C/C/R | 4 | EQ-048 | 12 | 3.00 | 11 |
| EQ-064 | Assorted nonprescription supplies | C/R/Ra | 8 | EQ-058 | 12 | 3.00 | 9 |
| EQ-130 | General laptop with charger | C/R/Ra | 64 | EQ-002 | 100 | 25.00 | 27 |
| EQ-132 | Portable external storage drive | C/R/Ra | 8 | EQ-018 | 24 | 6.00 | 13 |
| EQ-133 | General digital camera with battery | C/R/Ra | 24 | EQ-082 | 50 | 12.50 | 12 |
| EQ-134 | Portable digital voice recorder | C/R/Ra | 4 | EQ-019 | 40 | 10.00 | 5 |
| EQ-137 | Hand magnifier and UV inspection light | C/R/Ra | 8 | EQ-023 | 40 | 10.00 | 5 |
| EQ-135 | Packaged evidence collection supplies | R/R/Ra | 64 | EQ-055 | 32 | 8.00 | 1 |

Method: each omitted archetype takes the Dead Zone ladder points of one named, already-priced functional equivalent, so no new point value is invented. Rarity is carried by the access code and market state, never by price. Disposition for each is to **add the archetype to the Dead Zone product set** (as common, restricted or rare per its code) once the equivalent is confirmed; until then S3c reports the figures as provisional.

## 3. Kit valuations (K = 4)

| Measure | Value |
|---|---:|
| Kits | 121 |
| Priced only from the Dead Zone catalogue | 64 |
| Also using proposed equivalents | 57 |
| Minimum kit value, all kits (BVU) | 32.00 |
| Median kit value (BVU) | 53.00 |
| Maximum kit value, all kits (BVU) | 90.50 |
| Kits reaching the 100 BVU starting funds | 0 |
| Outliers above the Tukey fence (93.25 BVU) | 0 |

**Unresolved affordability.** None numerically (no kit reaches 100 BVU). The open point is confirmation of the nine equivalents. **Balance observations (reported, nothing changed):** the median free kit is worth about half the starting funds and the largest about nine-tenths, so occupation starts are materially richer than the 100 BVU alone; 76 kits contain items coded Rare and all 121 contain items coded Restricted in the Dead Zone, so a free kit grants goods an ordinary Dead Zone buyer could not simply purchase (27 kits include a laptop, Rare in the Dead Zone). Whether kits should be re-checked against Dead Zone access is an occupation-package question for the competencies and occupations block.
