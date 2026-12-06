"""D13 proposal arithmetic: anchor reference values in BVU, derived from the Dead Zone catalogue's own relative-value
ladder (`basePoints`, an in-canon abstract scale) and ONE creator-adjustable scale constant K (basePoints per 1 BVU).
Dollar prices are not used anywhere. Everything here is PROPOSED for single creator review, not approved canon.
Usage: python3 tools/integrity/bvu_anchors.py [--md | --sensitivity | --arbitrage]
"""
import json, pathlib, sys
from decimal import Decimal as D
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from bvu import transaction, MARKET, MERCHANT_BUY, CONDITION

ROOT = pathlib.Path(__file__).resolve().parents[2]
K = D(4)  # proposed: 4 basePoints = 1 BVU (one standard staple unit: hard bread, cornmeal, grain)
CAT = json.loads((ROOT / "data/dead-zone/DEAD-ZONE-CATALOGUE.json").read_text())

# (kind, key, label, unit). local = Dead Zone local item by name; eq = shared product archetype.
ANCHORS = [
    ("local", "Hard bread", "Hard bread", "each"), ("local", "Cornmeal", "Cornmeal", "lb"), ("local", "Flour", "Flour", "lb"),
    ("local", "Dried beans", "Dried beans", "lb"), ("local", "Eggs", "Eggs", "dozen"), ("local", "Goat milk", "Goat milk", "US qt"),
    ("local", "Clean water", "Clean water", "US qt"), ("local", "Firewood", "Firewood", "lb"), ("local", "Charcoal", "Charcoal", "lb"),
    ("local", "Copper wire", "Copper wire", "ft"), ("local", "Bandages", "Bandages", "each"), ("local", "Batteries", "Batteries", "lot of 4"),
    ("eq", "EQ-027", "Candles (pack)", "each"), ("eq", "EQ-048", "Work gloves", "each"), ("eq", "EQ-050", "Utility knife", "each"),
    ("eq", "EQ-072", "Water bottle or bladder", "each"), ("eq", "EQ-029", "Claw hammer", "each"), ("eq", "EQ-033", "Shovel", "each"),
    ("eq", "EQ-049", "Machete", "each"), ("eq", "EQ-055", "First aid kit", "each"), ("eq", "EQ-051", "Multitool", "each"),
    ("eq", "EQ-087", "Wool blanket", "each"), ("eq", "EQ-023", "LED flashlight", "each"), ("eq", "EQ-067", "Backpack 40 L", "each"),
    ("eq", "EQ-001", "GMRS handheld radio pair", "pair"), ("eq", "EQ-101", "Bow", "each"), ("eq", "EQ-095", "Protective vest", "each"),
    ("eq", "EQ-103", "Handgun", "each"), ("eq", "EQ-104", "Long gun (hunting)", "each"), ("eq", "EQ-119", "Riding horse and tack", "each"),
    ("eq", "EQ-114", "Farm tractor", "each"),
]


def points():
    loc = {x["name"]: x["pricing"]["basePoints"] for x in CAT["localItems"] if x.get("pricing")}
    eq = {}
    for p in CAT["products"]:
        if p.get("pricing"):
            a = p["archetype"]
            eq[a] = min(eq.get(a, 10**9), p["pricing"]["basePoints"])
    return loc, eq


def bvu(pts, k=None):
    return transaction(D(pts) / (k or K))


def table(k=None):
    loc, eq = points()
    rows = []
    for kind, key, label, unit in ANCHORS:
        pts = (loc if kind == "local" else eq)[key]
        rows.append((label, unit, pts, bvu(pts, k)))
    return rows


def md():
    out = ["| Item | Sale unit | Catalogue points | Reference BVU |", "|---|---|---:|---:|"]
    for label, unit, pts, v in table():
        out.append(f"| {label} | {unit} | {pts} | {v:.2f} |")
    return "\n".join(out)


def kit_costs(k):
    loc, eq = points()
    kits = json.loads((ROOT / "World/Equipment-and-Commerce/STARTING-INVENTORIES.json").read_text())["byOccupation"]
    costs = []
    for v in kits.values():
        if v["setting"] == "Dead Zone" and all(i in eq for i in v["items"]):
            costs.append(sum(D(eq[i]) for i in v["items"]) / k)
    return len(costs), min(costs), max(costs)


def sensitivity():
    rows = []
    for k in (3, 4, 5, 6):
        n, lo, hi = kit_costs(D(k))
        rows.append({"K": k, "kitsPriced": n, "cheapestKitBVU": f"{lo:.2f}", "costliestKitBVU": f"{hi:.2f}",
                     "handgunBVU": f"{bvu(250, D(k)):.2f}", "rationStapleBVU": f"{bvu(4, D(k)):.2f}"})
    return rows


def arbitrage(capacity=D(40)):
    """Margin bound for buying in Surplus and selling in Critical Shortage when the merchant buys at most `capacity` BVU of
    offers per weekly refresh (proposed default). Item reference value does not matter: gain is a fixed share of the offers."""
    buy = MARKET["Surplus"]; offer = MERCHANT_BUY * MARKET["Critical Shortage"]
    per_offer_bvu_gain = (1 - buy / offer)
    return {"capacityBVU": str(capacity), "costPerOfferBVU": str((buy / offer).quantize(D("0.01"))),
            "maxGainPerMerchantWeekBVU": str((capacity * per_offer_bvu_gain).quantize(D("0.01")))}


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--md" in a: print(md())
    elif "--sensitivity" in a: print(json.dumps(sensitivity(), indent=1))
    elif "--arbitrage" in a: print(json.dumps(arbitrage(), indent=1))
    else: print(json.dumps([{"item": r[0], "unit": r[1], "points": r[2], "bvu": f"{r[3]:.2f}"} for r in table()], indent=1))
