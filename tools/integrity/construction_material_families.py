#!/usr/bin/env python3
"""Construction material families, trade units, packages and Dead Zone BVU (PROPOSED, 2026-12-07; author-authorized development).

Authorized families: roofing, insulation, weatherproofing, glazing, pipe, building wire, sanitary fittings, ventilation, binder, structural steel.
Rules followed: reuse existing records and families (softwood MAT-001, plywood MAT-003, sand MAT-047, gravel MAT-048, steel MAT-006/007, DZ-LOCAL glass,
wire, scrap steel, pulleys, crowbar EQ-034) and add only a form where none exists; trade units are defined by dimensions and density per product, never by
a universal mass conversion; net quantity is kept apart from shipping weight; Dead Zone BVU comes from the approved framework only: an existing catalogue
valuation is reused where one exists, otherwise a labor-content value = hours of production or recovery / 8 x the approved wage of the work's level.
No dollar is converted to BVU. Core and Signal Lost dollar package prices are NOT set here (F18 quotes govern). ASSUMPTION unless tagged SOURCE.
Usage: python3 -I tools/integrity/construction_material_families.py [--write]
"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "Mechanics/Crafting-and-Construction/CONSTRUCTION-MATERIALS-FAMILIES.proposed.json"
WAGE = {1: D(2), 2: D(3), 3: D(5), 4: D(8), 5: D(12)}   # approved Dead Zone BVU per 8-hour day
OZ_PER_LB = 16
# form: (id, family, name, tradeUnit, unit definition, net lb per trade unit, mass basis, shipping factor, bulk trade units, small trade units,
#        DZ labor hours per trade unit, work level, DZ catalogue reuse id or None, availability category, form note)
FORMS = [
 ("MAT-086", "Roofing", "Asphalt shingle", "bundle", "one bundle covering about 33 square feet", D(65), "ASSUMPTION typical bundle mass", D("1.05"), 40, 1, D(6), 2, None, "durable_general", "bulk = one pallet of 40 bundles"),
 ("MAT-087", "Roofing", "Clay roof tile", "square foot of coverage", "one square foot of finished roof", D(10), "ASSUMPTION fired clay tile", D("1.25"), 100, 10, D("1.2"), 3, None, "durable_general", "fragile; shipping includes crating"),
 ("MAT-088", "Insulation", "Fibre batt insulation", "roll", "one roll covering about 40 square feet", D(10), "ASSUMPTION", D("1.05"), 10, 1, D(5), 2, None, "durable_general", "compressed for shipping"),
 ("MAT-089", "Insulation", "Loose-fill insulation", "bag", "one bag of 25 lb net", D(25), "ASSUMPTION typical bag", D("1.02"), 20, 1, D(4), 1, None, "durable_general", "natural fills (straw, DZ-LOCAL-149) use the straw record"),
 ("MAT-090", "Weatherproofing", "Weather membrane", "roll", "one roll covering 150 square feet", D(12), "ASSUMPTION", D("1.05"), 4, 1, D(6), 2, None, "durable_general", "in Dead Zone a tarpaulin (DZ-LOCAL-151) is the local analogue"),
 ("MAT-091", "Weatherproofing", "Sealant cartridge", "cartridge", "one 10 fl oz cartridge", D("0.9"), "ASSUMPTION", D("1.10"), 12, 1, D(2), 2, None, "specialist_power", "shelf life limited"),
 ("MAT-092", "Glazing", "Window glass sheet", "square foot", "one square foot of 1/8 inch sheet", D("1.64"), "SOURCE computed: glass density about 2.5 g/cm3 x 3.2 mm", D("1.30"), 102, 6, None, 3, "DZ-LOCAL-064", "specialist_power", "approved 6 sq ft pane; bulk 17 panes, small 1 pane"),
 ("MAT-093", "Pipe", "Copper pipe, 1/2 inch", "foot", "one foot of 1/2 inch nominal pipe", D("0.285"), "ASSUMPTION typical type L wall", D("1.10"), 100, 10, D("0.4"), 3, None, "specialist_power", "salvage normal in Dead Zone; DZ-LOCAL-106 fittings are a separate lot"),
 ("MAT-094", "Pipe", "Plastic pipe, 1/2 inch", "foot", "one foot of 1/2 inch nominal pipe", D("0.16"), "ASSUMPTION", D("1.10"), 100, 10, D("0.3"), 3, None, "specialist_power", "not produced locally in Dead Zone; salvage only"),
 ("MAT-095", "Building wire", "Building wire, 12 AWG cable", "foot", "one foot of insulated twelve-gauge cable", D("0.03"), "ASSUMPTION", D("1.05"), 250, 25, None, 3, "DZ-LOCAL-031", "specialist_power", "DZ catalogue values copper wire per foot with no stated gauge: gauge and insulation must be declared"),
 ("MAT-096", "Sanitary fittings", "Toilet fixture", "each", "one complete fixture", D(70), "ASSUMPTION", D("1.15"), 4, 1, D(12), 3, None, "specialist_power", "needs pipe; counts as one fitting"),
 ("MAT-097", "Sanitary fittings", "Lavatory basin", "each", "one basin with fittings", D(30), "ASSUMPTION", D("1.15"), 4, 1, D(8), 3, None, "specialist_power", "needs pipe"),
 ("MAT-098", "Ventilation", "Duct section", "each", "one 6 inch by 5 foot sheet-metal duct", D(4), "ASSUMPTION", D("1.10"), 20, 1, D(3), 3, None, "specialist_power", "made from steel sheet MAT-007"),
 ("MAT-099", "Ventilation", "Louvred vent", "each", "one wall or roof vent", D(3), "ASSUMPTION", D("1.10"), 20, 1, D(2), 2, None, "durable_general", ""),
 ("MAT-100", "Binder", "Portland cement", "bag", "one 94 lb bag", D(94), "SOURCE standard US bag", D("1.03"), 40, 1, D(16), 4, None, "specialist_power", "kiln product; in Dead Zone only from salvage or a working kiln"),
 ("MAT-101", "Binder", "Hydrated lime", "bag", "one 50 lb bag", D(50), "SOURCE standard US bag", D("1.03"), 40, 1, D(10), 3, None, "specialist_power", "usable as mortar or render binder"),
 ("MAT-102", "Structural steel", "Structural steel angle, 2 x 2 x 1/4 inch", "foot", "one foot of angle", D("3.19"), "SOURCE AISC shape table", D("1.02"), 100, 6, None, 3, "DZ-LOCAL-134", "specialist_power", "value follows scrap steel per lb (DZ-LOCAL-134) times 3.19 lb per foot"),
]
# existing records: trade-unit conversions by dimension and density (no universal mass conversion)
EXISTING_UNITS = [
 ("MAT-001", "Untreated softwood stock", "board foot", "144 cubic inches", D("2.2"), "ASSUMPTION species-dependent: about 26 lb per cubic foot", "bulk = bundle of 1,000 board feet; small = existing 160 oz reference package (4.5 board feet)", D("0.15"), 2),
 ("MAT-003", "Plywood stock", "sheet", "4 ft x 8 ft x 3/4 in", D(70), "ASSUMPTION about 2.2 lb per square foot", "bulk = bundle of 20 sheets", D(4), 3),
 ("MAT-047", "Sand stock", "cubic yard", "27 cubic feet", D(2700), "ASSUMPTION loose dry sand", "bulk = 1 cubic yard", D(4), 1),
 ("MAT-048", "Gravel stock", "cubic yard", "27 cubic feet", D(2700), "ASSUMPTION loose crushed gravel", "bulk = 1 cubic yard", D(6), 1),
]
# material take-off for one family house (1,000 sq ft), quantities in trade units: ASSUMPTION except framing (SOURCE NAHB about 15,000 board feet)
TAKEOFF_FAMILY_HOUSE = {"MAT-001": 15000, "MAT-003": 40, "MAT-047": 8, "MAT-048": 12, "MAT-086": 36, "MAT-088": 25, "MAT-090": 7, "MAT-092": 80, "MAT-093": 200,
                        "MAT-095": 1500, "MAT-096": 1, "MAT-097": 2, "MAT-099": 4, "MAT-100": 20}
EQUIPMENT = [
 ("EQ-C01", "Scaffold section", "one 6 ft bay with planks and braces", D(120), "specialist_power", 3, D(16), "G-041", "needed for work above 8 ft"),
 ("EQ-C02", "Block and tackle hoist", "pulley set with 50 ft rope", D(25), "specialist_power", 3, D(6), "G-041", "DZ-LOCAL-111 pulley wheels supply the sheaves; rope DZ-LOCAL-120"),
 ("EQ-C03", "Formwork panel set", "reusable panels for 20 square feet of concrete or earth form", D(80), "durable_general", 2, D(24), "G-042", "form qualifier for wall and slab work"),
 ("EQ-C04", "Mattock", "digging and grubbing tool", D(6), "durable_general", 2, D(4), "G-041", "hand excavation; infrastructure labor basis in F22D section 6.4"),
 ("EQ-C05", "Masonry trowel", "hand trowel", D(1), "durable_general", 2, D(2), "G-042", "complements CT-014 masonry tool set; do not duplicate its content"),
 ("EQ-C06", "Hand plane", "smoothing plane", D(3), "durable_general", 3, D(8), "G-041", "carpentry finish"),
]
EXISTING_EQUIPMENT = {"crowbar": "SKU-EQ-034 / EQ-034 (Core catalogue)", "pulley": "DZ-LOCAL-111, DZ-LOCAL-112", "hammer, shovel, axe, chisel, ladder": "market tools file"}
CATEGORY_CODE = {"durable_general": "C/C", "specialist_power": "C/Ra"}   # R11 category defaults (approved 2026-12-06)


def dz_points():
    d = json.loads((ROOT / "data/dead-zone/DEAD-ZONE-CATALOGUE.json").read_text())
    L = d["localItems"] if isinstance(d["localItems"], list) else list(d["localItems"].values())
    return {o["id"]: (o.get("pricing") or {}) for o in L}


def form_rows():
    pts = dz_points()
    rows = []
    for (i, fam, name, unit, defn, lb, basis, ship, bulk, small, hrs, lvl, reuse, cat, note) in FORMS:
        net_oz = (lb * OZ_PER_LB).quantize(D("0.1"))
        row = {"id": i, "family": fam, "name": name, "tradeUnit": unit, "unitDefinition": defn, "netOzPerTradeUnit": str(net_oz), "massBasis": basis,
               "shippingOzPerTradeUnit": str((net_oz * ship).quantize(D("0.1"))), "shippingFactor": str(ship),
               "bulkPackageTradeUnits": bulk, "smallCraftingPackageTradeUnits": small, "bulkNetOz": str((net_oz * bulk).quantize(D("1"))),
               "availabilityCategory": cat, "availability": CATEGORY_CODE[cat], "availabilityBasis": "R11 category rule (approved defaults, applied as Proposed); Dead Zone date eligibility per F17B", "note": note, "status": "proposed"}
        if reuse:
            p = pts[reuse]
            if i == "MAT-092":
                row["dzBVUPerTradeUnit"] = str(D(p["basePoints"]) / 4 / 6)
                row["dzBVUMethod"] = "existing catalogue valuation DZ-LOCAL-064 (15 points per pane); approved 6 sq ft per pane"
            elif i == "MAT-102":
                bvu = (D(p["basePoints"]) / 4 * lb).quantize(D("0.01"))   # per lb of scrap steel x lb per foot
                row["dzBVUPerTradeUnit"] = str(bvu)
                row["dzBVUMethod"] = f"existing catalogue valuation {reuse} ({p['basePoints']} points per lb, 4 points = 1 BVU) x {lb} lb"
            else:
                bvu = (D(p["basePoints"]) / 4).quantize(D("0.01"))
                row["dzBVUPerTradeUnit"] = str(bvu)
                row["dzBVUMethod"] = f"existing catalogue valuation {reuse} ({p['basePoints']} points per {p['saleUnit']}); trade unit mapping needs a declared size"
            row["dzReuse"] = reuse
        else:
            bvu = (hrs / 8 * WAGE[lvl]).quantize(D("0.01"))
            row["dzBVUPerTradeUnit"] = str(bvu)
            row["dzBVUMethod"] = f"labor content: {hrs} hours of production or recovery at level {lvl} ({WAGE[lvl]} BVU per 8-hour day)"
            row["dzReuse"] = None
        rows.append(row)
    return rows


def existing_rows():
    out = []
    for i, name, unit, defn, lb, basis, pk, hrs, lvl in EXISTING_UNITS:
        out.append({"materialId": i, "name": name, "tradeUnit": unit, "unitDefinition": defn, "netOzPerTradeUnit": str((lb * OZ_PER_LB).quantize(D("1"))), "massBasis": basis, "packages": pk,
                    "dzBVUPerTradeUnit": str((hrs / 8 * WAGE[lvl]).quantize(D("0.001"))), "dzBVUMethod": f"labor content: {hrs} hours at level {lvl}"})
    return out


def equipment_rows():
    out = []
    for i, name, desc, lb, cat, lvl, hrs, comp, note in EQUIPMENT:
        out.append({"id": i, "name": name, "description": desc, "weightOz": str((lb * OZ_PER_LB).quantize(D("1"))), "availabilityCategory": cat, "availability": CATEGORY_CODE[cat],
                    "leadCompetency": comp, "dzBVU": str((hrs / 8 * WAGE[lvl]).quantize(D("0.01"))), "dzBVUMethod": f"labor content: {hrs} hours at level {lvl}", "note": note, "status": "proposed"})
    return out


def calibration():
    """Hours implied by existing DZ catalogue valuations at the level 2 wage: shows the labor-content scale matches the approved catalogue."""
    pts = dz_points()
    out = {}
    for i, label in (("DZ-LOCAL-108", "plank"), ("DZ-LOCAL-153", "timber piece"), ("DZ-LOCAL-064", "glass pane"), ("DZ-LOCAL-151", "tarpaulin")):
        bvu = D(pts[i]["basePoints"]) / 4
        out[label] = {"id": i, "bvu": str(bvu), "impliedHoursAtLevel2": str((bvu / WAGE[2] * 8).quantize(D("0.1")))}
    return out


def takeoff():
    vals = {r["id"]: D(r["dzBVUPerTradeUnit"]) for r in form_rows()}
    vals.update({r["materialId"]: D(r["dzBVUPerTradeUnit"]) for r in existing_rows()})
    lines = {i: str((vals[i] * q).quantize(D("1"))) for i, q in TAKEOFF_FAMILY_HOUSE.items()}
    total = sum(vals[i] * q for i, q in TAKEOFF_FAMILY_HOUSE.items())
    labor = D(1525)   # F22D section 6.2 mixed-crew labor value of a 2,000-hour family house
    no_wire = total - vals["MAT-095"] * TAKEOFF_FAMILY_HOUSE["MAT-095"]
    return {"lines": lines, "withoutWiringBVU": str(no_wire.quantize(D("1"))), "withoutWiringShareOfLabor": str((no_wire / D(1525)).quantize(D("0.01"))), "totalBVU": str(total.quantize(D("1"))), "laborOnlyBVU": str(labor), "materialsShareOfLabor": str((total / labor).quantize(D("0.01"))),
            "materialsShareOfTotal": str((total / (total + labor)).quantize(D("0.01")))}


def build():
    f = form_rows()
    housing = {r["name"]: r for r in f}
    return {"status": "Proposed; author-authorized development 2026-12-07", "families": sorted({r["family"] for r in f}), "forms": f, "existingUnitConversions": existing_rows(),
            "equipment": equipment_rows(), "existingEquipmentReused": EXISTING_EQUIPMENT, "calibration": calibration(),
            "familyHouseTakeoff": takeoff(), "universalMassConversion": False, "corePriceSet": False,
            "houseFramingBulkBundles": str((D(15000) / 1000).quantize(D("1"))), "ids": [r["id"] for r in f]}


if __name__ == "__main__":
    out = build()
    if "--write" in sys.argv:
        OUT.write_text(json.dumps(out, indent=1) + "\n")
    else:
        print(json.dumps(out, indent=1))
