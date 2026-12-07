#!/usr/bin/env python3
"""Construction materials reconciliation (block 7, 2026-12-07). Audit only: reconciles the construction materials the F22D facility mapping needs
against existing crafting materials (MAT records), reference purchase packages, market products and equipment before any new record is proposed.
No record is created, no price or BVU value is derived. Candidate gaps are listed as proposals needing approval.
Usage: python3 -I tools/integrity/construction_materials.py [--full]
"""
import json, re, sys
from decimal import Decimal as D
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import construction_ladder as CL

NAHB_BOARD_FEET = 15000        # SOURCE: NAHB, "roughly 15,000 board feet of framing lumber" in an average new single-family house
LB_PER_BOARD_FOOT = D("2.3")   # ASSUMPTION: kiln-dried softwood; not retrieved this session
# need category -> (existing MAT ids that cover it, gap description or None, note)
NEEDS = {
    "framing and structural timber": (["MAT-001", "MAT-002"], None, "softwood and hardwood stock in mass units only"),
    "sheet goods": (["MAT-003"], None, "plywood stock in mass units only; no board or sheet unit"),
    "fasteners and hardware": (["MAT-016", "MAT-012", "MAT-018"], None, "nail, wood screw, hinge"),
    "masonry units and stone": (["MAT-050", "MAT-046"], None, "stone stock and prepared clay; fired brick or block exists only as a recipe discipline (Brick and tile making)"),
    "binder": (["MAT-049"], "cement or lime binder for concrete and render (MAT-049 is a prepared mortar material)", "decision: widen MAT-049 or add one binder record, not both"),
    "aggregate": (["MAT-047", "MAT-048"], None, "sand and gravel"),
    "water": (["MAT-077"], None, "nonpotable process water in fluid ounces"),
    "finish": (["MAT-035"], None, "prepared paint"),
    "steel": (["MAT-006", "MAT-007"], "structural steel sections (beams, angles)", "decision: one steel family with a form qualifier, not duplicate records"),
    "roofing": ([], "roofing material (shingle, tile, sheet, thatch)", "none"),
    "insulation": ([], "insulation and weatherproofing material", "none; G-046 competency exists without a material"),
    "glazing": ([], "window glass or glazing", "MAT-051 is a ceramic glaze and must not be mistaken for window glass"),
    "pipe and wire": ([], "pipe, conduit and building wire", "MAT-040 detachable cable is an electronics part, not building wire"),
    "sanitary fittings and ventilation": ([], "sanitary fittings and ventilation components", "none"),
}


def load(rel):
    return json.loads((ROOT / rel).read_text())


def audit():
    mats = {m["id"]: m for m in load("Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json")["materials"]}
    pk = {p["material_id"]: p for p in load("Mechanics/Crafting-and-Construction/CRAFTING-PURCHASE-REFERENCES.json")["material_packages"]}
    out = {}
    for cat, (ids, gap, note) in NEEDS.items():
        recs = []
        for i in ids:
            m, p = mats[i], pk[i]
            recs.append({"id": i, "name": m["name"], "unit": m["unit"], "availability": m["availability"], "availabilityCategory": m.get("availability_category"),
                         "packageNetQuantity": p["net_quantity"], "packageUnit": p["unit"], "packagePriceCents": p["price_cents"], "packageRetailer": p["retailer"],
                         "packageShippingMassOz": p["shipping_mass_oz"], "dzBvuValue": None})
        out[cat] = {"covered": bool(ids), "records": recs, "gap": gap, "note": note, "status": "partial" if ids and gap else "covered" if ids else "gap"}
    return out


NOT_MATERIALS = {"SKU-0271": "brand name Timber on a tent", "SKU-FW-010": "brand name Timber", "SKU-AX-022": "brand name Glass", "SKU-AX-042": "brand name Glassguard",
                 "SKU-0369": "safety glasses", "SKU-0370": "safety glasses", "SKU-0371": "safety glasses", "SKU-0372": "safety glasses", "SKU-EQ-093": "safety glasses", "TL-0030": "sander tool"}
TERMS = ["lumber", "plywood", "nail", "concrete", "shingle", "insulation", "brick", "mortar", "cement", "timber", "roofing", "glass", "pipe", "conduit", "paint", "sand", "gravel", "drywall"]


def product_hits():
    """Lexical matches in product names, each reviewed: a match counts as a construction material only if its id is not in NOT_MATERIALS."""
    matched, real = {}, []
    for f in ("World/Equipment-and-Commerce/MARKET-PRODUCTS.json", "World/Equipment-and-Commerce/MARKET-TOOLS-PRODUCTS.json"):
        for p in load(f).get("products", []):
            n = p.get("name", "")
            if any(re.search(r"\b" + k, n, re.I) for k in TERMS):
                matched[p["id"]] = n
                if p["id"] not in NOT_MATERIALS:
                    real.append(p["id"])
    return {"lexicalMatches": dict(sorted(matched.items())), "reviewedNotMaterials": dict(sorted(NOT_MATERIALS.items())), "constructionMaterialProducts": sorted(set(real)), "unreviewedMatches": sorted(set(real))}


def package_scale():
    mats = audit()
    pkg = mats["framing and structural timber"]["records"][0]
    mass_oz = D(NAHB_BOARD_FEET) * LB_PER_BOARD_FOOT * 16
    packages = (mass_oz / pkg["packageNetQuantity"]).to_integral_value(rounding="ROUND_CEILING")
    return {"framingBoardFeetPerHouse": NAHB_BOARD_FEET, "assumedLbPerBoardFoot": str(LB_PER_BOARD_FOOT), "framingMassOz": str(mass_oz.quantize(D("1"))), "softwoodPackageNetOz": pkg["packageNetQuantity"],
            "softwoodPackagesForOneHouseFraming": str(packages), "packagePriceCents": pkg["packagePriceCents"],
            "note": "reference packages are sized for craft inputs; construction needs bulk lots and an explicit board-foot to mass conversion (F18 open gate: unit and lot conversions); prices are fictional planning estimates, not validated"}


def unit_audit():
    mats = load("Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json")
    units = mats["units"]
    return {"definedUnits": sorted(units), "constructionUnitsUndefined": ["board foot", "sheet", "bag", "linear foot", "cubic yard"], "woodAndMasonryInMassOz": all(m["unit"] == "oz" for m in mats["materials"] if m["family"] in ("Wood", "Masonry and ceramics") and m["id"] not in ("MAT-051",) and "glaze" not in m["name"].lower()) or "mixed"}


def facility_coverage():
    rows = CL.rows()
    return {k: {"existingMaterialIds": v["existingMaterialIds"], "materialGaps": v["materialGaps"]} for k, v in rows.items()}


def veterinary_requirement():
    return {"occupation": "O-080 Livestock Healthcare Practitioner", "status": "outstanding catalogue requirement; kit unchanged",
            "missing": "no catalogued veterinary or animal-handling equipment archetype exists", "feedBagIsNotResolution": True,
            "action": "submit proposed equipment records for approval before any kit change"}


def build():
    return {"needs": audit(), "productHits": product_hits(), "packageScale": package_scale(), "units": unit_audit(), "gapCount": sum(1 for v in audit().values() if v["status"] == "gap"),
            "coveredCount": sum(1 for v in audit().values() if v["status"] == "covered"), "partialCount": sum(1 for v in audit().values() if v["status"] == "partial"),
            "totalMaterialRecords": len(load("Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json")["materials"]), "facilityCoverage": facility_coverage(),
            "veterinaryRequirement": veterinary_requirement(), "recordsCreated": 0, "pricesDerived": 0}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1, ensure_ascii=False))
