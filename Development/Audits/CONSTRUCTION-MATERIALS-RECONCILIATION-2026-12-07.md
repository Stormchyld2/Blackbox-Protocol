---
name: Construction materials reconciliation
description: Construction materials, units, packages and gaps reconciled against existing records
---
# Construction materials reconciliation (block 7, 2026-12-07)

Status: **audit findings and proposals only (P).** No record is created or changed, no price or Dead Zone BVU value is derived, and nothing is declared complete. Evidence: `python3 -I tools/integrity/construction_materials.py`; verified by `tests/canonical-integrity-construction-materials.test.mjs`. It reconciles what the proposed F22D facility mapping needs against the 85 existing crafting materials, their reference purchase packages, the market product files and the equipment records.

## 1. Coverage of the materials a facility needs
| Need | Existing records | Status |
|---|---|---|
| Framing and structural timber | MAT-001 untreated softwood, MAT-002 hardwood (mass units only) | Covered |
| Sheet goods | MAT-003 plywood (mass units, no sheet unit) | Covered |
| Fasteners and hardware | MAT-016 nail, MAT-012 wood screw, MAT-018 hinge | Covered |
| Masonry units and stone | MAT-050 stone stock, MAT-046 prepared clay (fired brick or block exists only as the recipe discipline Brick and tile making) | Covered |
| Binder | MAT-049 prepared mortar material | Partial: no cement or lime binder for concrete and render |
| Aggregate | MAT-047 sand, MAT-048 gravel | Covered |
| Water | MAT-077 nonpotable process water (fluid ounces) | Covered |
| Finish | MAT-035 prepared paint | Covered |
| Steel | MAT-006 mild steel stock, MAT-007 steel sheet | Partial: no structural sections |
| Roofing | none | Gap |
| Insulation and weatherproofing | none (competency G-046 exists without a material) | Gap |
| Glazing | none | Gap |
| Pipe and wire | none | Gap |
| Sanitary fittings and ventilation | none | Gap |
Result: 7 needs covered, 2 partial, 5 gaps.

## 2. Duplicate and conflicting-definition risks (prevented by not adding records yet)
- MAT-051 Prepared ceramic glaze is a kiln finish and must not be read as window glass (glazing).
- MAT-040 Compatible detachable cable is an electronics part and must not be read as building wire.
- MAT-049 prepared mortar and a new binder would overlap: decide to widen MAT-049 or add one binder record, not both.
- MAT-006 and a structural-section record would split one steel family: use one family with a form qualifier.
- The market product files contain no construction material. Lexical matches (tent brand Timber, Glass brand names, safety glasses, an orbital sander) were reviewed and are not materials.

## 3. Units, packaging and weights
- Defined units are only oz (mass), fl_oz (fluid) and count. Construction trade units (board foot, sheet, bag, linear foot, cubic yard) have no definition or conversion; F18 lists unit and lot conversions as an open gate.
- Order of magnitude: an average new US house uses about 15,000 board feet of framing lumber (SOURCE: NAHB, Framing Lumber Prices page). At an assumed 2.3 lb per board foot (ASSUMPTION, not retrieved) that is about 552,000 oz, or about 3,450 of the 160 oz reference softwood packages. The reference packages are sized for craft inputs and are unsuitable for construction purchasing. Their prices are fictional planning estimates and are not validated.
- Packages record net quantity separately from shipping mass; shipping mass is null for every reviewed package.

## 4. Availability, pricing and era applicability
- Existing construction materials carry availability C/C from the approved R11 category rule (durable_general), marked Proposed. Roofing, insulation, glazing, pipe, wire and sanitary fittings have no availability because they have no record.
- Pricing exists only as Core dollar planning estimates on the reference packages. No Dead Zone BVU value exists for any material and none is derived here from dollars. Signal Lost stays dollars only.
- Campaign-date eligibility of these materials is not established; no dates are invented.

## 5. Proposals needing approval (nothing created)
1. Define construction trade units and their conversion to the existing mass units, then approve bulk-lot packages.
2. Add records for the five gap families (roofing, insulation, glazing, pipe and wire, sanitary fittings and ventilation) only after the duplicate checks above, and decide the binder and steel questions.
3. Assign R11 availability and valuation after the BVU anchor method is decided.
4. Material BVU valuation remains open.

## 6. Outstanding catalogue requirement: veterinary and animal-handling equipment (O-080)
Author decision 2026-12-07: O-080 Livestock Healthcare Practitioner is unchanged. A feed bag does not resolve the underlying deficiency. **No veterinary or animal-handling equipment archetype exists in the catalogue.** This is recorded as an outstanding catalogue requirement. Proposed equipment must be submitted for approval before the occupational kit is modified.

## 7. Open
All gaps and decisions above stay open. Recipe gameplay validation, ration BVU anchor, specialist tool campaign-date eligibility and material BVU valuation also remain open.
