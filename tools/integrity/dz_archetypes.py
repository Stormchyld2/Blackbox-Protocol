#!/usr/bin/env python3
"""Nine omitted Dead Zone archetypes, recorded in the definitive Dead Zone catalogue (creator decision 2026-12-07).

They are carried in the catalogue section `referenceArchetypes`, not in `products`, because every `products` entry must be stocked
by a supplier inventory under the existing H05 audits and the creator forbids assigning products to suppliers or generating stock.
Each record keeps five things apart: catalogue identity, reference valuation, historical eligibility, local stock and acquisition
authorization. No historical date is invented. Usage: dz_archetypes.py --check | --apply
"""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
DZ = ROOT / "data/dead-zone/DEAD-ZONE-CATALOGUE.json"
CORE = json.loads((ROOT / "World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json").read_text())
RES = json.loads((ROOT / "Development/Audits/D13-DZ-KIT-ARCHETYPE-RESOLUTION-2026-12-06.json").read_text())["archetypes"]
EQMD = (ROOT / "World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md").read_text()
K = 4


def eq_name(eq):
    m = re.search(rf"^\| {eq} \| ([^|]+)\|", EQMD, re.M)
    return m.group(1).strip()


def build():
    out = []
    for eq, r in RES.items():
        prods = [p for p in CORE["products"] if p["archetype"] == eq]
        p0 = prods[0]
        out.append({
            "archetype": eq,
            "identity": {"name": eq_name(eq), "saleUnit": p0["package"], "weight_oz": min(p["weight_oz"] for p in prods),
                         "coreProductSkus": sorted(p["id"] for p in prods), "source": "World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md"},
            "referenceValuation": {"status": "reference-value anchor only; not an equipment substitution", "equivalentArchetype": r["equivalent"],
                                   "basePoints": r["points"], "bvuAtK4": f"{r['points'] / K:.2f}", "verification": r["verification"]["verdict"],
                                   "source": "Development/Audits/D13-DZ-KIT-ARCHETYPE-RESOLUTION-2026-12-06.json"},
            "accessCode": {"core": p0["availability"].split("/")[0], "signalLost": p0["availability"].split("/")[1], "deadZone": p0["availability"].split("/")[2],
                           "note": "item access code preserved from the Core catalogue; F17D governs its meaning"},
            "historicalEligibility": {
                "status": "pre-collapse-existence-established; dead-zone-acquisition-unresolved",
                "preCollapseExistence": {"established": True, "evidence": "five products of this archetype in the 2026 Core inventory catalogue (Core era 2026-2030)"},
                "survivingOrRestoredEquipment": "possible only for units that existed before the collapse; the date by which such units stop being obtainable is not established",
                "newManufactureInDeadZone": "unresolved: no canonical production source or start date; no date assigned",
                "settlementFoundingYearsAreOnlyALowerBound": True,
                "dependencies": ["DZ-CHRONOLOGY-GAPS: archetype post-collapse availability and manufacture dates (Global History)"],
            },
            "localStock": None,
            "supplierAssignments": [],
            "acquisitionAuthorization": {"ordinaryMarketplaceAcquisition": False,
                                         "reason": "unresolved historical eligibility never permits ordinary marketplace acquisition",
                                         "ownershipAndScenarioProvenance": "preserved under F17D and F17B; a character keeps owned units, and a scenario may establish provenance"},
        })
    return out


def current():
    return json.loads(DZ.read_text())


if __name__ == "__main__":
    c = current()
    if "--apply" in sys.argv:
        c["referenceArchetypes"] = build()
        DZ.write_text(json.dumps(c, separators=(",", ":"), ensure_ascii=False) + "\n")
        c = current()
    products = {p["archetype"] for p in c["products"]}
    ra = c.get("referenceArchetypes", [])
    inv_skus = {x["sku"] for i in c["inventories"] for x in i["items"]}
    print(json.dumps({"count": len(ra), "matchesBuild": ra == build(), "duplicatesInProducts": sorted(r["archetype"] for r in ra if r["archetype"] in products),
                      "duplicateRecords": len(ra) - len({r["archetype"] for r in ra}), "inSupplierInventories": sorted(s for s in inv_skus if s.replace("SKU-", "") in {r["archetype"] for r in ra}),
                      "products": len(c["products"]), "localItems": len(c["localItems"])}, indent=1))
