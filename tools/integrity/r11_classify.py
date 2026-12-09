#!/usr/bin/env python3
"""Category-based availability defaults for the 1,244 expansion (EXP-*) products (creator decision 2026-12-07).

Core / Signal Lost codes only (the Core catalogue declares eras core and signal-lost); R11's Dead Zone codes are
discarded. Codes are category defaults applied as Proposed values; EQ-archetype codes are never touched. Stock is not
touched. Usage: r11_classify.py --check (verify catalogue vs rules, print summary) | --apply (write the catalogue).
"""
import json, pathlib, sys, collections
ROOT = pathlib.Path(__file__).resolve().parents[2]
CAT = ROOT / "World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json"

CODES = {  # category -> (Core, Signal Lost), creator decision 2026-12-07
    "cold_chain": "C/Ra", "durable_general": "C/C", "specialist_power": "C/Ra",
    "facility_specialist_vehicle": "R/Ra", "ordinary_vehicle": "C/Ra",
}
JUST = {
    "cold_chain": "Refrigerated or frozen at retail: obtainable in Core, but in Signal Lost only from a specific source with working refrigeration.",
    "durable_general": "Shelf-stable food, ordinary durable goods and consumer equipment: obtainable through ordinary channels in both eras.",
    "specialist_power": "Specialist, clinical or power equipment: ordinary in Core, in Signal Lost needs a specific source.",
    "facility_specialist_vehicle": "Installed or commercial facility assets and specialist-body vehicles: authorization, allocation or an approved contact in Core (F17D restricted); a specific source in Signal Lost.",
    "ordinary_vehicle": "Ordinary road vehicles and trailers: sold commercially in Core; in Signal Lost only from a specific source.",
}
SOURCE = "Creator decision 2026-12-07 (R11 category defaults) applied under F17D definitions; rule table in `availability_rules`"

def base(n): return n.split(" — ")[0].split(",")[0].strip()

SPECIAL_VEH = {"Refrigerated box truck", "Dump truck", "Rollback recovery truck", "Heavy tractor unit", "Refrigerated cargo trailer",
    "Mobile generator trailer chassis", "Patient transport ambulance", "Rescue support truck", "Fire service brush truck",
    "Road maintenance service truck", "Mobile command van", "Mobile medical clinic van"}
FRESH_AMBIENT = {"Tomatoes", "Bananas", "Potatoes", "Sweet potatoes", "Yellow onions", "Red onions", "Apples"}
FRESH = {"Apples", "Bananas", "Oranges", "Pears", "Peaches", "Plums", "Grapes", "Strawberries", "Blueberries", "Raspberries", "Blackberries", "Lemons", "Limes", "Avocados", "Tomatoes", "Potatoes", "Sweet potatoes", "Yellow onions", "Red onions", "Carrots", "Celery", "Broccoli", "Cauliflower", "Cucumbers", "Bell peppers", "Zucchini", "Green beans", "Spinach", "Romaine lettuce", "Cabbage", "Mushrooms"}
COLD_WORDS = ("milk", "eggs", "yogurt", "cheese", "cream", "butter", "chicken breast", "ground", "steak", "pork", "chicken thighs", "chicken drumsticks", "turkey", "fillets", "shrimp", "sausage", "stew meat", "pizza", "lasagna", "pot pie", "french fries", "hash browns", "frozen", "mixed berries", "mango", "broccoli florets", "cauliflower florets", "chopped spinach", "cottage")
NOT_COLD = ("coconut milk", "powdered milk", "tomato", "stew", "sour cream")  # exact handling below
VITALIS_SPECIAL = {"Medical examination light", "Clinical storage cabinet", "Digital blood pressure monitor", "Manual blood pressure cuff", "Stethoscope", "Reflex hammer", "Clinical scale", "Peak flow meter", "Otoscope", "Vision screening chart", "IV pole", "Sharps disposal container", "Biohazard waste bags", "Specimen collection cup", "Insulated specimen carrier", "Lockable medical transport case", "Emergency stretcher", "Rescue litter", "Trauma shears", "Medical instrument tray", "Dressing forceps"}
VITALIS_FAC_SPECIAL = {"Examination table", "Instrument trolley"}
GRIDLINE_GENERAL = {"Electrical cable organizer", "Electrical tape pack", "Heat-shrink assortment", "Cable lug assortment", "Weatherproof cable gland pack", "Wire stripper", "Cable crimper", "Outlet tester", "Noncontact voltage tester", "USB charging hub", "Surge protector", "Solar rechargeable work light", "Battery terminal cover set"}
MERIDIAN_FAC_FOOD = {"Bulk bread flour", "Bulk vegetable oil"}

def fresh_cold(name):
    b = base(name)
    if b in FRESH: return b not in FRESH_AMBIENT
    if "1 lb package" in name and b == "Chicken breast": return True
    if b in ("Whole milk", "Large eggs", "Frozen mixed vegetables"): return True
    if b in ("Coconut milk", "Powdered milk", "Tomato sauce", "Tomato soup", "Beef stew", "Chicken noodle soup", "Vegetable soup", "Chicken and rice soup", "Tomato paste", "Crushed tomatoes", "Canned tomatoes", "Diced tomatoes"): return False
    if name.endswith(("15 oz", "13.5 oz", "6 oz")) or "2 ×" in name: return False
    return any(w in b.lower() for w in COLD_WORDS)

def classify(p, retailer):
    k, n, b = p["inventory_kind"], p["name"], base(p["name"])
    if k == "vehicle_asset":
        return ("facility_specialist_vehicle" if b in SPECIAL_VEH else "ordinary_vehicle"), "V-specialist" if b in SPECIAL_VEH else "V-ordinary"
    if k == "facility_asset":
        if retailer == "gridline-energy": return "specialist_power", "FX-power-exception"
        if retailer == "haven-home": return "durable_general", "FX-household-appliance-exception"
        if retailer == "vitalis-medical-supply":
            return ("specialist_power", "FX-clinical-exception") if b in VITALIS_FAC_SPECIAL else ("durable_general", "FX-ordinary-furniture-exception")
        if retailer == "meridian-foodservice-supply" and b in MERIDIAN_FAC_FOOD: return "durable_general", "FX-bulk-food-exception"
        return "facility_specialist_vehicle", "F-facility-default"
    if retailer == "freshfield-market":
        return ("cold_chain", "E-cold-chain") if fresh_cold(n) else ("durable_general", "E-durable-food")
    if retailer == "vitalis-medical-supply":
        return ("specialist_power", "E-clinical-specialist") if b in VITALIS_SPECIAL else ("durable_general", "E-consumer-medical")
    if retailer == "gridline-energy":
        return ("durable_general", "E-electrical-tool-consumable") if b in GRIDLINE_GENERAL else ("specialist_power", "E-power")
    return "durable_general", "E-general"

def load():
    c = json.loads(CAT.read_text())
    retailer = {l["product_id"]: l["retailer_id"] for l in reversed(c["listings"])}
    return c, retailer

def plan(c, retailer):
    out = {}
    for p in c["products"]:
        if p["id"].startswith("EXP-") and (not p["availability"] or p.get("availability_status") == "proposed"):
            cat, rule = classify(p, retailer[p["id"]]); out[p["id"]] = (cat, rule)
    return out

def summary(c, pl):
    cats = collections.Counter(v[0] for v in pl.values()); rules = collections.Counter(v[1] for v in pl.values())
    return {"expansionProducts": len(pl), "byCategory": dict(cats), "byRule": dict(sorted(rules.items()))}

if __name__ == "__main__":
    c, retailer = load(); pl = plan(c, retailer)
    if "--apply" in sys.argv:
        byid = {p["id"]: p for p in c["products"]}
        for pid, (cat, rule) in pl.items():
            p = byid[pid]; p["availability"] = CODES[cat]
            p["availability_status"] = "proposed"; p["availability_category"] = cat; p["availability_rule"] = rule
        for l in c["listings"]:
            if l["product_id"] in pl: l["era_availability"] = CODES[pl[l["product_id"]][0]]
        c["availability_rules"] = {"source": SOURCE, "status": "Proposed pending substantive verification; Dead Zone positions are not carried (see data/dead-zone/DEAD-ZONE-CATALOGUE.json); EQ-archetype codes untouched; stock not set",
                                   "categories": {k: {"codes": CODES[k], "justification": JUST[k]} for k in CODES}}
        CAT.write_text(json.dumps(c, separators=(",", ":"), ensure_ascii=False) + "\n")
    c, retailer = load(); pl = plan(c, retailer)
    bad = [pid for pid, (cat, rule) in pl.items() if next(p for p in c["products"] if p["id"] == pid)["availability"] != CODES[cat]]
    s = summary(c, pl); s["mismatchWithRules"] = len(bad)
    print(json.dumps(s, indent=1))
