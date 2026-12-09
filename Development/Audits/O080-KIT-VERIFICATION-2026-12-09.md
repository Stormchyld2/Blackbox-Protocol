# O-080 kit verification (DR-17, 2026-12-09)

Status: audit finding document. **Nothing is applied.** The author approved Option A at 60.12 BVU subject to verifying the proposed composition against canonical equipment IDs, availability and restrictions, with no substitute items and no duplicate equipment records.

## Verification
- **Identifier:** EQ-146 is unused (Core EQ-001 to EQ-145 are contiguous); adding it would make 146 records and change the pins that assert 145 records.
- **Existing O-080 items (unchanged):** EQ-072 water bottle, EQ-026 oil lamp, EQ-087 wool blanket, EQ-055 first aid kit, EQ-060 stethoscope and thermometer, EQ-065 hygiene and sanitation kit, EQ-064 common medications, EQ-045 rope 15 m.
- **Availability and restrictions:** the proposal gives C/C/Ra, no licence, no prescription medication. Consistent with EQ-055, EQ-060, EQ-064 and EQ-065 (C/R/Ra or R/R/Ra); no restricted item is added.

| Proposed EQ-146 content | Existing catalogue record | Result |
|---|---|---|
| halter and lead (24 oz, 2 h) | none (EQ-045 is plain rope) | unique, keep |
| hoof pick and trimming nippers (16 oz, 3 h) | none | unique, keep |
| large-animal dosing syringe and drench tube (10 oz, 3 h) | none | unique, keep |
| animal-safe antiseptic and wound dressings (24 oz, 3 h) | EQ-058 antiseptic and wound-care set, EQ-057 bandage and dressing set, and EQ-055 first aid kit already in the O-080 kit | **duplicate**, remove |
| restraint cord and twitch (12 oz, 1 h) | cord duplicates EQ-045 rope (already in the kit); twitch has no record | cord duplicate; twitch unique but its share of 12 oz and 1 h is not stated |
| examination gloves (10 oz, 1 h) | no exact record; EQ-048 are work gloves; EQ-065 and EQ-058 contents are undefined | possible overlap, undefined |

**Finding:** as proposed, Option A duplicates three existing records, which the author's condition forbids, so the 294 oz / 60.12 BVU figure cannot be applied as approved.

## Corrected composition for approval (values are assumptions, not applied)
| Variant | Contents | EQ-146 oz | EQ-146 BVU (hours x 5 / 8) | O-080 kit BVU (52.00 + EQ-146) |
|---|---|---:|---:|---:|
| A1 | halter and lead, hoof pick and nippers, dosing syringe and drench tube | 50 | 5.00 (8 h) | 57.00 |
| A2 | A1 plus examination gloves | 60 | 5.62 (9 h) | 57.62 |

A twitch can be added only if the author supplies its mass and hours. The approved 60.12 BVU is not reproduced by any duplicate-free composition. Decision requested: A1, A2, or Option B (kit unchanged). Until then O-080 is unchanged.

## Implementation addendum (2026-12-09)
The author approved variant A2 at 57.62 BVU, using existing records and one new bundled record. **EQ-146 Veterinary field kit** was added to the catalogue (Medical section) and once to the O-080 kit, with World/Equipment-and-Commerce/EQ-146-VETERINARY-FIELD-KIT.json as its record. Components (halter and lead 24 oz 2 h; hoof pick and trimming nippers 16 oz 3 h; large-animal dosing syringe and drench tube 10 oz 3 h; examination gloves 10 oz 1 h) are not separately purchasable. Total 60 oz and 9 h, both provisional assumptions carried from the 2026-12-07 proposal. Value: 52 + 9 x 5 / 8 = 57.625, shown 57.62 BVU. Dollar price is unset, so the O-080 kit dollar totals exclude EQ-146. Availability C/C/C (R11 durable-goods rule; the proposal's C/C/Ra is superseded; Dead Zone date eligibility remains open). O-080 kit mass is 258 oz ordinary and 292 oz well supported. The record is implemented by tools/integrity/eq146_vet_kit.py and checked by tests/canonical-integrity-eq146-vet-kit.test.mjs.
