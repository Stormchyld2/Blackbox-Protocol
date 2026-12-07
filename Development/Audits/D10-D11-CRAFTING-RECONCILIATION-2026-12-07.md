---
name: D10 D11 crafting reconciliation
description: Specialist tools reconciled against the catalogue; candle making mapped
---
# D10 and D11 crafting reconciliation (2026-12-07)

Status: **Applied as Proposed (P), under the creator's approvals of 2026-12-07.** Applied by `tools/integrity/crafting_d10_d11.py`; verified by `tests/canonical-integrity-crafting-d10-d11.test.mjs` and mutations M73 to M76.

## D11, specialist tools
The 16 candidates (CT-001 to CT-016) were compared with the authoritative Core catalogue by function, not by title. Three duplicate catalogued equipment and are consolidated; the recipes that used them now cite canonical ids. Thirteen are genuinely missing and are added to the Core catalogue section `specialistCraftingTools` (separate from `products`: product, listing and retailer counts are unchanged at 2,274 / 2,360). Distinct tools stay distinct: the sewing machine is not the field sewing repair kit (TL-0074), fabric shears and a measuring set are not general scissors, and the pottery wheel is separate from the pottery hand tool set.

### Consolidated into catalogued equipment
| Candidate | Canonical id | Reason |
|---|---|---|
| CT-008 | EQ-128 | duplicate of the catalogued hand grain mill (EQ-128); same purpose, one canonical id |
| CT-009 | EXP-1376 | functional equivalent: the catalogued commercial digital portion scale measures food mass for preparation; EXP-1052 (shipping scale) is an acceptable alternate |
| CT-013 | TL-0064, EXP-1430 | set decomposed into catalogued items: manual grain scoop (TL-0064) and food-grade 5 gal bucket (EXP-1430) |

### Added as Proposed records
| ID | Name | Discipline | Competencies of the discipline | Price | Weight | Availability (R11 category) |
|---|---|---|---|---|---|---|
| CT-001 | Leatherworking hand tool set | CRD-04 | G-057, DZ-G-037, DZ-G-016 | $39.99 | 24 oz | C/C (durable_general) |
| CT-002 | Textile shears and measuring set | CRD-05 | G-056, DZ-G-034, DZ-G-035 | $24.99 | 16 oz | C/C (durable_general) |
| CT-003 | Household sewing machine | CRD-05 | G-056, DZ-G-034, DZ-G-035 | $159.99 | 192 oz | C/Ra (specialist_power) |
| CT-004 | Manual weaving frame | CRD-05 | G-056, DZ-G-034, DZ-G-035 | $39.99 | 48 oz | C/C (durable_general) |
| CT-005 | Pottery hand tool set | CRD-13 | DZ-G-027, DZ-G-093, DZ-G-028 | $24.99 | 12 oz | C/C (durable_general) |
| CT-006 | Pottery wheel | CRD-13 | DZ-G-027, DZ-G-093, DZ-G-028 | $349.99 | 640 oz | C/Ra (specialist_power) |
| CT-007 | Basket weaving tool set | CRD-16 | DZ-G-031, DZ-G-030, DZ-G-094 | $29.99 | 16 oz | C/C (durable_general) |
| CT-010 | Food fermentation vessel set | CRD-10 | DZ-G-007, G-003, G-005 | $39.99 | 48 oz | C/C (durable_general) |
| CT-011 | Seedling propagation tray set | CRD-11 | G-011, G-012, G-013 | $19.99 | 24 oz | C/C (durable_general) |
| CT-012 | Manual soil sieve | CRD-11 | G-011, G-012, G-013 | $24.99 | 32 oz | C/C (durable_general) |
| CT-014 | Nonstructural masonry hand tool set | CRD-15 | G-041, G-042, G-045 | $49.99 | 64 oz | C/C (durable_general) |
| CT-015 | Prepared-base craft mold set | CRD-14 | DZ-G-096, G-060 | $19.99 | 16 oz | C/C (durable_general) |
| CT-016 | Workshop bench anvil | CRD-02 | G-052, G-051, G-060 | $199.99 | 800 oz | R/Ra (facility_specialist_vehicle) |

Availability replaces the placeholder "GM-established" with the approved R11 category rules (general C/C; power-dependent C/Ra; facility and heavy specialist R/Ra). Stock stays unknown. Prices and weights are the existing fictional estimates, in dollars. Dead Zone value, if needed, comes from the BVU anchors and never from these dollar prices. Historical (campaign-date) eligibility of the new tools is not established; they follow the existing F17B rule that unresolved eligibility does not by itself permit ordinary marketplace acquisition.

## D10, candle making
Candle making is retained. Existing discipline CRD-14 already pairs soap and candle making, and the prepared-wax recipe shares the mold, melt and set procedure of the prepared-base soap recipe CR-BP-044. CR-BP-045 is therefore governed by the existing competency DZ-G-096 at level 2, the same as CR-BP-044. No new competency is created, workshop safety (G-060) stays a safety prerequisite and not a qualification, and the CRD-14 scope text records the mapping as Proposed. Note for the author: DZ-G-096's own scope text says "traditional soap production safety"; the mapping is recorded on the discipline, and the competency text is left unchanged.

## Effect
S4 now passes its structural check: 50 of 50 Core recipes have every tool and a governing competency resolved. This is not a claim that crafting is complete; materials, quantities, production chains and gameplay execution are validated in the next block.

## Open items
1. Campaign-date eligibility of the 13 added tools (gap registered, no dates invented).
2. Software contracts that read `CRAFTING-PURCHASE-REFERENCES.json` now see `disposition` and `canonical_ids` on every candidate (additive fields).
