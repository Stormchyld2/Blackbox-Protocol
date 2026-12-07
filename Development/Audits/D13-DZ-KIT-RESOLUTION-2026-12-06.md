# D13 — Dead Zone occupation kits: resolution of the 57 unpriceable kits (2026-12-06; verified 2026-12-07)

**Status.** Proposed, provisional record, **verified 2026-12-07** under the creator's conditional approval of the nine functional-equivalent mappings **as reference-value anchors only**. They are not mechanical equipment substitutions: each item keeps its own identity, weight, sale unit, functionality, historical availability and access code. The nine archetypes were added on 2026-12-07 to the Dead Zone catalogue section `referenceArchetypes` (not to `products`, which the H05 audits tie to supplier inventories), with explicit unresolved historical eligibility, no supplier and no stock; see F17B section 4. Kits are free and never deducted from starting funds (D1). No placeholder prices, no dollar prices and no silent substitution: every use of an equivalent is listed here and in `D13-DZ-KIT-ARCHETYPE-RESOLUTION-2026-12-06.json`. Figures are derived by `tools/integrity/dz_kits.py` and pinned by `tests/canonical-integrity-dz-kits.test.mjs`. K = 4 (approved baseline).

## 1. Findings

- 121 Dead Zone occupation kits. **64** are priced entirely from the Dead Zone catalogue (catalogue-only range 32.00–84.50 BVU, over those 64 kits). **57** contain at least one of **nine** archetypes that the Dead Zone product set omits.
- Authority checked: the nine archetypes exist in the definitive Core catalogue (five products each) and carry their own era access codes; none is coded Unavailable (U) in the Dead Zone; no kit lists an item missing from both catalogues, no kit duplicates an item, and no Dead Zone kit lists an item as unavailable in the era (`unavailableInEra` is empty for all 121).
- Cause by archetype: one is a genuine catalogue omission (EQ-052 is Common in the Dead Zone yet absent); the other eight are coded Restricted or Rare in the Dead Zone, and the Dead Zone product set includes only some Rare archetypes (32 of 60), so these were left out of the shared set rather than excluded by era. The archetype records (sale unit, weight) come from the Core catalogue.
- Statistics correction (2026-12-07): the earlier catalogue-only range (21.00–84.50) took the catalogue-priced part of all 121 kits, which mixed in the partial values of the 57 kits that also use equivalents. It is now computed over the 64 fully catalogue-priced kits only, so it agrees with the K sensitivity table in `D13-BVU-ANCHOR-PROPOSAL-2026-12-06.md`.

## 2. Verification of the nine mappings (2026-12-07)

Each mapping was checked for comparable utility, production requirement, durability, technology and replacement value against the Dead Zone ladder (`basePoints`, not dollars).

| Archetype | Verdict | Reasoning |
|---|---|---|
| EQ-052 | confirmed | Lock pick set vs screwdriver set: precision steel hand tools, low technology, high durability, one machinist or smith to replace. Comparable. |
| EQ-091 | confirmed | Hi-visibility vest vs work gloves: sewn protective accessory, low technology, low durability, replaceable by hand sewing. Comparable. |
| EQ-064 | re-anchored | Common medications are pharmaceuticals: finite shelf life and no Dead Zone production route, unlike wound-care textile supplies. The general first aid kit (the ladder's anchor that includes over-the-counter medicines) is the closest comparable replacement value. |
| EQ-130 | confirmed, lower bound | Laptop vs handheld radio with battery: both powered, semiconductor-dependent and irreplaceable after the collapse. The ladder has no electronics anchor above 100 points, so this is a floor, not an overvaluation; it needs power and a charger to be usable. |
| EQ-132 | re-anchored | A storage drive depends on semiconductor or disc manufacture, a higher technology than rechargeable cells. The digital multimeter is the ladder's closest unpowered-by-cell digital electronic device. |
| EQ-133 | re-anchored | A camera combines optics and an electronic sensor with a battery; binoculars carry only the optics. The handheld radio with battery is the closest ladder anchor for a battery-powered portable electronic device with an added lens. |
| EQ-134 | confirmed | Voice recorder vs hand-crank charger: small battery-powered electronics, comparable technology, durability and scarcity of replacement. |
| EQ-137 | confirmed | Magnifier with UV light vs LED flashlight: an LED lamp with a lens, comparable technology, production and durability. |
| EQ-135 | confirmed | Evidence collection supplies vs first aid kit: packaged field kit of consumables, comparable production and replacement. |

Three mappings were unsuitable and were re-anchored to a better-matching ladder item rather than forced; their earlier equivalents and points are kept in the JSON record under `previous`.

## 3. Resolution record

| Archetype | Item (Core catalogue) | Core / SL / DZ access | Weight (oz) | Equivalent | Points | BVU | Kits affected |
|---|---|---|---:|---|---:|---:|---:|
| EQ-052 | Compact specialist tool set | R/C/C | 4 | EQ-037 | 20 | 5.00 | 6 |
| EQ-091 | High visibility work vest | C/C/R | 4 | EQ-048 | 12 | 3.00 | 11 |
| EQ-064 | Assorted nonprescription supplies | C/R/Ra | 8 | EQ-055 | 32 | 8.00 | 9 |
| EQ-130 | General laptop with charger | C/R/Ra | 64 | EQ-002 | 100 | 25.00 | 27 |
| EQ-132 | Portable external storage drive | C/R/Ra | 8 | EQ-038 | 64 | 16.00 | 13 |
| EQ-133 | General digital camera with battery | C/R/Ra | 24 | EQ-002 | 100 | 25.00 | 12 |
| EQ-134 | Portable digital voice recorder | C/R/Ra | 4 | EQ-019 | 40 | 10.00 | 5 |
| EQ-137 | Hand magnifier and UV inspection light | C/R/Ra | 8 | EQ-023 | 40 | 10.00 | 5 |
| EQ-135 | Packaged evidence collection supplies | R/R/Ra | 64 | EQ-055 | 32 | 8.00 | 1 |

Method: each omitted archetype takes the Dead Zone ladder points of one named, already-priced functional equivalent, so no new point value is invented. Rarity is carried by the access code and market state, never by price.

## 4. Kit valuations (K = 4)

| Measure | Value |
|---|---:|
| Kits | 121 |
| Priced only from the Dead Zone catalogue | 64 |
| Also using proposed equivalents | 57 |
| Minimum kit value, all kits (BVU) | 32.00 |
| Median kit value (BVU) | 55.00 |
| Maximum kit value, all kits (BVU) | 101.00 |
| Kits valued at or above the 100 BVU starting funds | 2 (Intelligence Gatherer, Technology Restoration Specialist) |
| Outliers above the Tukey fence (119.00 BVU) | 0 |

**Balance observations (reported, nothing changed).** Kits are free, so a kit valued at the funds is not a defect. After verification 2 kits are valued at or just above 100 BVU (previously none), because three equivalents moved up. The median free kit is worth a little over half the starting funds. 76 kits contain items coded Rare and all 121 contain items coded Restricted in the Dead Zone, so a free kit grants goods an ordinary Dead Zone buyer could not simply purchase (27 kits include a laptop, Rare in the Dead Zone). These are **not to be removed automatically**: the occupation reconciliation must verify, kit by kit, occupation-specific need, acquisition provenance, historical eligibility, condition, power requirements, consumables, maintenance and practical usability. A free kit does not bypass historical availability or access rules; it needs a legitimate basis of occupational issue or retained ownership.
