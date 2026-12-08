#!/usr/bin/env python3
"""DR-04 (author decision 2026-12-08, Option B with affordability safeguards): Proposed comparison of Dead Zone catalogue food prices with energy-ration equivalents,
and the purchasing power of a level 1 worker (2 BVU per 8-hour working day). Observed comparisons only: not target price bands, no price or wage is changed,
no mandatory calorie tracking, energy equivalence is not nutritional adequacy, and nothing here promotes a Proposed value. Derived price ratios are shown to six places;
the energy values underneath stay exact in DZ-FOOD-ENERGY-BASIS.proposed.json and agri_reconcile.py.
Usage: python3 -I tools/integrity/food_price_comparison.py [--write]
"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import agri_reconcile as AR
import food_energy_basis as FEB

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "World/Equipment-and-Commerce/DZ-FOOD-PRICE-COMPARISON.proposed.json"
POINTS_PER_BVU = D(4)       # approved D13 scale constant
LEVEL1_WAGE = D(2)          # approved: 2 BVU per 8-hour working day at level 1
Q = D("0.000001")
PRICE_BASIS = ("Not documented in the catalogue (quoteMode conditional_reference, local_trade channel, no price rationale field). The factors listed in F20A 5d are "
               "permitted explanations, not documented causes of this price.")


def catalogue():
    return {o["id"]: o for o in json.loads((ROOT / "data/dead-zone/DEAD-ZONE-CATALOGUE.json").read_text())["localItems"]}


def row(cat, cid, food, state, unit, rations, source, assumptions, status="Proposed", role="reference"):
    o = cat[cid]
    pts = D(o["pricing"]["basePoints"])
    bvu = pts / POINTS_PER_BVU
    r = {"catalogueId": cid, "food": food, "preparationState": state, "saleUnit": unit, "basePoints": int(pts), "currentBVUPerSaleUnit": str(bvu),
         "rationEquivalentsPerSaleUnit": rations, "role": role, "level1WageBVUPerWorkingDay": str(LEVEL1_WAGE),
         "level1SaleUnitsPerWorkingDay": str((LEVEL1_WAGE / bvu).quantize(Q)), "priceBasis": PRICE_BASIS, "source": source, "assumptions": assumptions, "approvalStatus": status}
    if rations is None:
        r.update({"bvuPerRationEquivalent": None, "level1RationEquivalentsPerWorkingDay": None, "level1WageShareForOneRationEquivalent": None, "resolution": "unresolved: no energy conversion exists for this sale state"})
    elif D(rations) == 0:
        r.update({"bvuPerRationEquivalent": None, "level1RationEquivalentsPerWorkingDay": None, "level1WageShareForOneRationEquivalent": None, "resolution": "not applicable: the food has no energy"})
    else:
        per = bvu / D(rations)
        r.update({"bvuPerRationEquivalent": str(per.quantize(Q)), "level1RationEquivalentsPerWorkingDay": str((LEVEL1_WAGE / per).quantize(Q)),
                  "level1WageShareForOneRationEquivalent": str((per / LEVEL1_WAGE).quantize(Q)), "resolution": "converted"})
    return r


def rows():
    cat = catalogue()
    out = []
    for name, c in sorted(AR.conversions().items(), key=lambda kv: kv[1]["id"]):
        out.append(row(cat, c["id"], name, "as converted in F20A 5a", c["saleUnit"], str(D(c["kcalPerUnit"]) / AR.AM.KCAL_PER_RATION), "F20A 5a; " + c["basis"],
                       "energy per sale unit from the F20A crop table (ASSUMPTION densities); conversion method approved 2026-12-08, values Proposed", "Proposed"))
    basis = FEB.build()
    for f in basis["foods"]:
        if f["valueKind"] == "not human food":
            continue
        if not f["variants"]:
            out.append(row(cat, f["id"], f["name"], f["preparationState"], f["saleUnit"], None, "DZ-FOOD-ENERGY-BASIS.proposed.json", f["notes"], "Proposed (unresolved)"))
            continue
        for v in f["variants"]:
            role = "default reference" if "default reference" in v["label"] else ("documented alternative" if "documented alternative" in v["label"] else "reference")
            out.append(row(cat, f["id"], f["name"] + " (" + v["label"] + ")", f["preparationState"], f["saleUnit"], v["rationsPerSaleUnit"], v["source"] + "; " + v["record"],
                           f["saleUnitDefinition"] + "; " + v["edibleYield"], "Proposed", role))
    out.append(row(cat, "DZ-LOCAL-140", "Shellfish (seasonal) (sold in the shell)", "in the shell", "lb", None, "DZ-FOOD-ENERGY-BASIS.proposed.json",
                   "the approved shellfish sale unit is a pound of shucked edible meat; in-shell sale needs a separately established edible-yield conversion", "Proposed (unresolved)"))
    out.sort(key=lambda r: (r["catalogueId"], r["food"]))
    return out


def build():
    rs = rows()
    conv = [r for r in rs if r["resolution"] == "converted"]
    return {"decision": "DR-04 Option B with affordability safeguards, 2026-12-08", "status": "Proposed; observed comparisons, not target price bands; nothing is approved",
            "anchor": "1 BVU = standard adult daily food ration (approved, unchanged); grain is a reference subsistence cost comparison, not a mandatory pricing standard",
            "noChange": {"cataloguePrices": True, "wages": True, "agriculturalRates": True, "rationAnchor": True, "mandatoryCalorieTracking": False, "autoNormalization": False},
            "excluded": [{"catalogueId": "DZ-LOCAL-001", "food": "Animal feed", "reason": "livestock fodder, not a human food"}, {"catalogueId": "DZ-LOCAL-075", "food": "Hay", "reason": "livestock fodder, not a human food"}],
            "observed": {"Grain": "1.33", "Potatoes": "4.29", "Eggs": "4.76", "level1WageBVUPerWorkingDay": "2"},
            "rows": rs, "counts": {"rows": len(rs), "converted": len(conv), "unresolved": sum(1 for r in rs if r["resolution"].startswith("unresolved")), "notApplicable": sum(1 for r in rs if r["resolution"].startswith("not applicable"))}}


if __name__ == "__main__":
    out = build()
    if "--write" in sys.argv:
        OUT.write_text(json.dumps(out, indent=1) + "\n")
    else:
        print(json.dumps(out, indent=1))
