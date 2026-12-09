"""Dead Zone occupation-kit valuation against the definitive catalogues (D13, 2026-12-06).

Kits stay free and are never deducted from starting funds (D1). This tool only measures how the 100 BVU starting funds
relate to kit contents. A kit item priced from the Dead Zone catalogue uses that catalogue's basePoints / K (K = 4). The nine
archetypes the Dead Zone product set omits are valued ONLY through the explicit, proposed functional-equivalent record in
`Development/Audits/D13-DZ-KIT-ARCHETYPE-RESOLUTION-2026-12-06.json`; there are no placeholder prices and no silent
substitution, and those values are reported separately as provisional.
Usage: python3 -I tools/integrity/dz_kits.py [--summary | --nine | --kits]
"""
import json, pathlib, sys, statistics
from decimal import Decimal as D
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from bvu import transaction
from bvu_anchors import points, K, ROOT

RES = json.loads((ROOT / "Development/Audits/D13-DZ-KIT-ARCHETYPE-RESOLUTION-2026-12-06.json").read_text())
KITS = json.loads((ROOT / "World/Equipment-and-Commerce/STARTING-INVENTORIES.json").read_text())["byOccupation"]
CORE = json.loads((ROOT / "World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json").read_text())["products"]
FUNDS = D(100)
EQ146 = ROOT / "World/Equipment-and-Commerce/EQ-146-VETERINARY-FIELD-KIT.json"
# bundled kit records valued by their own documented labor content, never by dollars (DR-17, 2026-12-09)
BUNDLED = {r["id"]: D(r["dzBVU"]) for r in [json.loads(EQ146.read_text())]} if EQ146.exists() else {}


def dz_kits():
    return {o: v for o, v in KITS.items() if v["setting"] == "Dead Zone"}


def evaluate():
    _, eq = points()
    res = RES["archetypes"]
    out = {}
    for o, v in dz_kits().items():
        items = v["items"]
        dup = len(items) != len(set(items))
        cat = [i for i in items if i in eq]
        prop = [i for i in items if i not in eq and i in res]
        bund = [i for i in items if i in BUNDLED and i not in eq and i not in res]
        unknown = [i for i in items if i not in eq and i not in res and i not in BUNDLED]
        exact = sum((D(eq[i]) for i in cat), D(0)) / K
        provisional = sum((D(res[i]["points"]) for i in prop), D(0)) / K + sum((BUNDLED[i] for i in bund), D(0))
        out[o] = {"name": v["name"], "catalogue": exact, "provisional": provisional, "total": exact + provisional,
                  "proposedItems": prop, "unknown": unknown, "duplicates": dup, "era_unavailable": v["unavailableInEra"]}
    return out


def dz_access():
    code = {}
    for p in CORE:
        code.setdefault(p["archetype"], (p.get("availability") or "").split("/")[-1])
    return code


def summary():
    ev = evaluate()
    acc = dz_access()
    kit_items = {o: v["items"] for o, v in dz_kits().items()}
    ra_kits = [o for o, it in kit_items.items() if any(acc.get(i) == "Ra" for i in it)]
    r_kits = [o for o, it in kit_items.items() if any(acc.get(i) == "R" for i in it)]
    totals = [e["total"] for e in ev.values()]
    cat_only = [e["catalogue"] for e in ev.values() if not e["proposedItems"]]  # the fully catalogue-priced kits only
    needing = [o for o, e in ev.items() if e["proposedItems"]]
    q = sorted(totals)
    q1, q3 = statistics.quantiles([float(t) for t in totals], n=4)[0], statistics.quantiles([float(t) for t in totals], n=4)[2]
    fence = q3 + 1.5 * (q3 - q1)
    return {
        "kits": len(ev), "fullyCataloguePriced": len(ev) - len(needing), "needProposedArchetype": len(needing), "unknownItems": sum(len(e["unknown"]) for e in ev.values()),
        "duplicatesInKit": sum(e["duplicates"] for e in ev.values()), "eraUnavailableListed": sum(bool(e["era_unavailable"]) for e in ev.values()),
        "minTotalBVU": f"{min(totals):.2f}", "maxTotalBVU": f"{max(totals):.2f}", "minCatalogueOnlyBVU": f"{min(cat_only):.2f}", "maxCatalogueOnlyBVU": f"{max(cat_only):.2f}",
        "kitsAtOrAboveFundsTotal": sum(t >= FUNDS for t in totals), "kitsAtOrAboveFunds": [e["name"] for e in ev.values() if e["total"] >= FUNDS], "kitsAtOrAboveFundsCatalogueOnly": sum(c >= FUNDS for c in cat_only),
        "outlierFenceBVU": f"{fence:.2f}", "outliers": [o for o, e in ev.items() if float(e["total"]) > fence],
        "kitsWithRareDeadZoneItems": len(ra_kits), "kitsWithRestrictedDeadZoneItems": len(r_kits), "medianTotalBVU": f"{statistics.median([float(t) for t in totals]):.2f}",
    }


def nine():
    rows = []
    byarch = {}
    for p in CORE:
        byarch.setdefault(p["archetype"], []).append(p)
    ev = evaluate()
    for a, r in RES["archetypes"].items():
        ps = byarch[a]
        rows.append({"archetype": a, "package": ps[0]["package"], "coreAvailability": ps[0]["availability"], "weightOz": min(p["weight_oz"] for p in ps),
                     "equivalent": r["equivalent"], "points": r["points"], "bvu": f"{transaction(D(r['points']) / K):.2f}", "disposition": r["disposition"],
                     "kitsAffected": sum(a in e["proposedItems"] for e in ev.values())})
    return rows


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--nine" in a: print(json.dumps(nine(), indent=1))
    elif "--kits" in a: print(json.dumps({o: {k: (f"{v:.2f}" if isinstance(v, D) else v) for k, v in e.items()} for o, e in evaluate().items()}, indent=1))
    else: print(json.dumps(summary(), indent=1))
