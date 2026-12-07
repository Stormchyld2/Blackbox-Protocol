#!/usr/bin/env python3
"""Counts of the unknown availability and stock fields in the definitive Core catalogue.

Reads only `World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json` and `EQUIPMENT-CATALOGUE.md`.
Prints JSON. Nothing is derived from prices; this only measures what is unknown.
"""
import json, pathlib, re, collections
ROOT = pathlib.Path(__file__).resolve().parents[2]
cat = json.loads((ROOT / "World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json").read_text())
eq = set(re.findall(r"^\| (EQ-\d+) \|", (ROOT / "World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md").read_text(), re.M))
P, L = cat["products"], cat["listings"]
nullA = [p for p in P if not p["availability"]]
exp = [p for p in P if p["id"].startswith("EXP-")]
nullS = [p for p in P if p["stock_default"] is None]
out = {
    "products": len(P), "listings": len(L), "eqArchetypes": len(eq),
    "expansionProducts": len(exp),
    "expansionProposedAvailability": sum(1 for p in exp if p.get("availability_status") == "proposed" and p["availability"]),
    "nullAvailabilityProducts": len(nullA),
    "nullAvailabilityWithEqArchetype": sum(1 for p in nullA if p["archetype"] in eq),
    "nullAvailabilityIdPrefixes": dict(collections.Counter(p["id"][:3] for p in nullA)),
    "nullAvailabilityExpansionWithStock": sum(1 for p in exp if p["stock_default"] is not None and p.get("availability_status") == "proposed"),
    "nullAvailabilityListings": sum(1 for l in L if not l["era_availability"]),
    "nullStockProducts": len(nullS),
    "nullStockListings": sum(1 for l in L if l["stock_default"] is None),
    "nullAvailabilityByKind": dict(collections.Counter(p["inventory_kind"] for p in nullA)),
}
print(json.dumps(out, indent=1))
