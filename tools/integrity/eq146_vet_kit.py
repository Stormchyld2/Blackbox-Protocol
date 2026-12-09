#!/usr/bin/env python3
"""DR-17 (decided 2026-12-09): EQ-146 Veterinary field kit, one bundled equipment record, and its addition to the O-080 Livestock Healthcare Practitioner kit.

EQ-146 is one purchasable kit; its four components (halter and lead, hoof pick and nippers, large-animal dosing syringe and drench tube, examination gloves) are
not catalogue products. Masses and labor hours are the provisional ASSUMPTIONS already documented in the 2026-12-07 O-080 proposal (vet_archetype.py); no value is
new. The dollar price is unset (the catalogue convention of two price bounds does not apply and none is invented). The Dead Zone value is labor content at the
approved level 3 wage (5 BVU per 8-hour day): 9 hours = 5.625, shown to the cent as 5.62 under the same rounding that gave 8.12 for 13 hours; the O-080 kit
(52.00 BVU) becomes 57.62. Availability follows the approved R11 category rule for ordinary durable goods (C/C) and the third code C carried by the durable animal-husbandry goods EQ-120 to EQ-125.
Usage: python3 -I tools/integrity/eq146_vet_kit.py [--apply | --check]"""
import json, re, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import vet_archetype as VA

ROOT = Path(__file__).resolve().parents[2]
REC = ROOT / "World/Equipment-and-Commerce/EQ-146-VETERINARY-FIELD-KIT.json"
JS = ROOT / "World/Equipment-and-Commerce/STARTING-INVENTORIES.json"
MD = ROOT / "World/Equipment-and-Commerce/STARTING-INVENTORIES.md"
CATMD = ROOT / "World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md"
KEEP = ["halter and lead", "hoof pick and trimming nippers", "large-animal dosing syringe and drench tube", "examination gloves (consumable, 10 pairs)"]
ROW_ANCHOR = "| EQ-066 | Water purification tablets |"
ROW = ("| EQ-146 | Veterinary field kit | bundled kit for livestock handling, hoof care, dosing and examination; one purchasable unit, components not sold separately | C/C/C | 3 lb 12 oz | unset | "
       "Provisional: mass and labor hours are assumptions (O-080 proposal 2026-12-07); dollar price unset; owner approval 2026-12-09 (DR-17) |")
KIT_BASE_BVU = D("52")


def record():
    comps = [c for c in VA.CONTENTS if c[0] in KEEP]
    assert [c[0] for c in comps] == KEEP
    oz = sum(c[1] for c in comps)
    hours = sum(c[2] for c in comps)
    bvu = (hours / 8 * VA.WAGE[VA.LABOR_LEVEL]).quantize(D("0.01"))
    return {"id": "EQ-146", "name": "Veterinary field kit", "kind": "bundled kit", "status": "approved by the project owner 2026-12-09 (DR-17); values provisional where marked",
            "purchasableUnit": "one kit", "componentsPurchasableSeparately": False,
            "components": [{"item": c[0], "weightOz": str(c[1]), "laborHours": str(c[2]), "status": "provisional assumption", "catalogueProduct": False} for c in comps],
            "weightOz": str(oz), "weightStatus": "provisional assumption (sum of the documented component assumptions); not a measurement",
            "laborHours": str(hours), "laborHoursStatus": "provisional assumption (sum of the documented component assumptions); not a measurement",
            "dollarPrice": None, "dollarPriceStatus": "unset; no price range invented and no existing catalogue value changed",
            "availability": "C/C/C", "availabilityBasis": "approved R11 category rule for ordinary durable goods (C/C for Core and Signal Lost) and the same third code C that the durable animal-husbandry goods EQ-120 to EQ-125 carry; Dead Zone date eligibility is not established (F17B)",
            "dzBVU": str(bvu), "dzBVUMethod": f"labor content: {hours} hours at level {VA.LABOR_LEVEL} ({VA.WAGE[VA.LABOR_LEVEL]} BVU per 8-hour day) = {hours / 8 * VA.WAGE[VA.LABOR_LEVEL]}, shown to the cent; no dollar conversion",
            "distinctFrom": {"EQ-055/057/058": "human first aid, dressings and antiseptic are not duplicated", "EQ-045": "rope is not duplicated", "EQ-124": "a feed bag is not a substitute"},
            "o080Kit": {"occupation": "O-080", "baseBVU": str(KIT_BASE_BVU), "kitBVU": str(KIT_BASE_BVU + bvu), "ordinaryWeightOz": 198 + int(oz), "wellSupportedWeightOz": 232 + int(oz)},
            "competencies": ["G-019 Livestock care", "DZ-G-015 Herd health observation"],
            "access": "no licence for the equipment; contains no prescription medication; prescribing and independent veterinary practice follow the occupation's qualification and local law, never the kit"}


def apply():
    r = record()
    REC.write_text(json.dumps(r, indent=1) + "\n")
    k = json.loads(JS.read_text())
    o = k["byOccupation"]["O-080"]
    if "EQ-146" not in o["items"]:
        o["items"].append("EQ-146")
        for key in ("ordinary", "wellSupported"):
            t = o["referenceTotals"][key]
            t["weightOz"] += int(D(r["weightOz"]))
            t["weightKg"] = round(t["weightOz"] * 0.028349523125, 3)
            t["unpricedItems"] = ["EQ-146"]
    k["reconciliation"]["correctionNote"] = "2026-12-07 creator-approved corrections: O-225 EQ-125, O-222 and O-335 EQ-124 as shared access; O-247 adds EQ-082; O-342 unchanged; 2026-12-09 DR-17: O-080 adds the bundled EQ-146 veterinary field kit (dollar price unset, so price totals exclude it)."
    JS.write_text(json.dumps(k, indent=1, ensure_ascii=False) + "\n")
    md = MD.read_text()
    line = re.search(r"^\| O-080 \|[^\n]*$", md, re.M).group(0)
    if "EQ-146" not in line:
        md = md.replace(line, line[: -2] + ", EQ-146 |", 1)
        MD.write_text(md)
    cat = CATMD.read_text()
    if "| EQ-146 |" not in cat:
        i = cat.index(ROW_ANCHOR)
        j = cat.index("\n", i)
        cat = cat[: j + 1] + ROW + "\n" + cat[j + 1:]
        CATMD.write_text(cat)


def check():
    r = record()
    stored = json.loads(REC.read_text()) if REC.exists() else None
    k = json.loads(JS.read_text())["byOccupation"]
    kits_with = sorted(o for o, v in k.items() if "EQ-146" in v["items"])
    cat = CATMD.read_text()
    rows = re.findall(r"^\| EQ-146 \|", cat, re.M)
    return {"record": r, "matchesStored": stored == r, "kitsWithEQ146": kits_with, "o080Count": k["O-080"]["items"].count("EQ-146"), "catalogueRows": len(rows),
            "o080Items": k["O-080"]["items"], "o080Totals": k["O-080"]["referenceTotals"]}


if __name__ == "__main__":
    if "--apply" in sys.argv:
        apply()
    print(json.dumps({k: v for k, v in check().items() if k != "record"}, indent=1))
