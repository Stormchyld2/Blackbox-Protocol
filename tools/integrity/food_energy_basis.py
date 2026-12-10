#!/usr/bin/env python3
"""DR-01 (author decision 2026-12-08, Option B with safeguards): proposed energy bases for the Dead Zone catalogue foods that had none.
Method (approved): rations per sale unit = kcal per sale unit / 2,000. Author-approved 2026-12-10 (C5) after individual verification of each record; RF-12 closed.
Ration-equivalents are energy equivalents only: they say nothing about protein, fat, micronutrients, variety or safety (complete adequacy is not implied).
No food price, BVU valuation or era price is read or changed here. Values are exact decimals and are never rounded in the data file.
Source records are USDA FoodData Central (FDC) SR Legacy records, read 2026-12-08 through portal-data/external/<FDC id>, unless a mirror is named.
Usage: python3 -I tools/integrity/food_energy_basis.py [--write]
"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "World/Equipment-and-Commerce/DZ-FOOD-ENERGY-BASIS.proposed.json"
KCAL_PER_RATION = D(2000)
LB_G = D("453.59237")
FDC = "USDA FoodData Central SR Legacy, FDC id "

# (record name, source, kcal per 100 g, edible yield note)
R = {
 "carrots": ("Carrots, raw", FDC + "170393", D(41), "record lists no refuse figure in the retrieved portions; sale lb taken as edible weight"),
 "onions": ("Onions, raw", FDC + "170000", D(40), "record lists no refuse figure in the retrieved portions; sale lb taken as edible weight"),
 "cabbage": ("Cabbage, raw", FDC + "169975", D(25), "total refuse 0 in the record"),
 "tomatoes": ("Tomatoes, red, ripe, raw, year round average", FDC + "170457", D(18), "total refuse 0 in the record"),
 "apples_dried": ("Apples, dried, sulfured, uncooked", FDC + "171691", D(243), "refuse 0; edible yield 100%"),
 "apricots_dried": ("Apricots, dried, sulfured, uncooked", FDC + "173941", D(241), "refuse 0; edible yield 100%"),
 "prunes_dried": ("Plums, dried (prunes), uncooked", "mirror: triagemethod.com page for USDA SR Legacy (FDC id not retrieved)", D(240), "pitted weight as listed"),
 "blueberries_dried": ("Blueberries, dried, sweetened", FDC + "168158", D(317), "refuse 0; edible yield 100%; the record is sweetened"),
 "cod_dried_salted": ("Fish, cod, Atlantic, dried and salted", FDC + "174190", D(290), "refuse 0; edible yield 100%"),
 "jerky": ("Snacks, beef jerky, chopped and formed", FDC + "167536", D(410), "refuse 0; edible yield 100%"),
 "beef_cured_dried": ("Beef, cured, dried", FDC + "170604", D(153), "refuse 0; edible yield 100%"),
 "sauerkraut": ("Sauerkraut, canned, solids and liquids", "mirror: triagemethod.com page for USDA SR Legacy (FDC id not retrieved)", D(19), "solids and liquids"),
 "cod_liver_oil": ("Fish oil, cod liver", "mirror: nutritionvalue.org page citing USDA SR Release 28 (FDC id not retrieved)", D(902), "oil, no refuse"),
 "cod_raw": ("Fish, cod, Atlantic, raw", FDC + "171955", D(82), "refuse 0 in the record (fillet weight); whole-fish yield not retrieved"),
 "salmon_raw": ("Fish, salmon, chinook, raw", FDC + "173688", D(179), "refuse 0 in the record (fillet weight); whole-fish yield not retrieved"),
 "goat_milk": ("Milk, goat, fluid, with added vitamin D", FDC + "171278", D(69), "fluid; 1 quart = 976 g in the record"),
 "matzo": ("Crackers, matzo, plain", FDC + "172740", D(395), "analog for a flour-and-water baked cracker; refuse 0"),
 "cheddar": ("Cheese, cheddar", FDC + "173414", D(403), "analog for hard cheese; refuse 0"),
 "honey": ("Honey", FDC + "169640", D(304), "no refuse"),
 "jam": ("Jams and preserves", FDC + "169641", D(278), "calculated, not analytical; refuse 0"),
 "pickles": ("Pickles, cucumber, sour", FDC + "169379", D(11), "refuse 0; drained pickles"),
 "fruit_cocktail": ("Fruit cocktail, canned, extra heavy syrup, solids and liquids", FDC + "173029", D(88), "solids and liquids; the record is extra heavy syrup"),
 "salt": ("Salt, table", FDC + "173468", D(0), "no energy"),
 "clam": ("Mollusks, clam, mixed species, raw", "mirror: triagemethod.com page for USDA SR Legacy (FDC id not retrieved)", D(86), "edible meat; 1 lb in the shell yields 68 g meat (about 15%)"),
 "lox": ("Fish, salmon, chinook, smoked (lox), regular", FDC + "171985", D(117), "refuse 0; edible yield 100%"),
 "cider_vinegar": ("Vinegar, cider", FDC + "173469", D(21), "no refuse; 1 cup = 239 g in the record"),
}
QT_ML = D("946.353")


def row(cid, name, unit, grams, grams_basis, choices, state, notes, kind="single"):
    """choices: list of (label, record key). Each choice gets kcal per unit and rations per unit, unrounded."""
    variants = []
    for label, key in choices:
        rec, src, k100, yld = R[key]
        kcal = k100 * grams / D(100)
        variants.append({"label": label, "record": rec, "source": src, "kcalPer100g": str(k100), "edibleYield": yld, "kcalPerSaleUnit": str(kcal), "rationsPerSaleUnit": str(kcal / KCAL_PER_RATION)})
    return {"id": cid, "name": name, "saleUnit": unit, "gramsPerSaleUnit": str(grams), "saleUnitDefinition": grams_basis, "preparationState": state, "valueKind": kind, "variants": variants, "notes": notes, "status": APPROVED_STATUS, "verification": VERIFICATION}


def rows():
    qt_goat = D(976)
    qt_vinegar = D(239) * 4
    qt_oil = QT_ML * D("0.92")
    hardtack_g = D("1.7") * D("28.349523125")
    out = [
     row("DZ-LOCAL-018", "Carrots", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("carrots, raw", "carrots")], "raw", "Cooked or dried carrots are different records and are not covered."),
     row("DZ-LOCAL-101", "Onions", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("onions, raw", "onions")], "raw", "Cooked or dried onions are not covered."),
     row("DZ-LOCAL-036", "Dried apples", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("apples, dried, sulfured", "apples_dried")], "dried, uncooked", "Rehydrated or stewed apples are not covered."),
     row("DZ-LOCAL-038", "Dried berries", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("blueberries, dried, sweetened", "blueberries_dried")], "dried, sweetened", "Unsweetened or other berries differ; the value is for the sweetened blueberry record only."),
     row("DZ-LOCAL-039", "Dried fish", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("cod, dried and salted", "cod_dried_salted")], "dried and salted, uncooked", "Shares the Salted fish record; a lean white fish. Fattier dried fish holds more energy."),
     row("DZ-LOCAL-040", "Dried food", "lot of 1 lb", LB_G, "lot of 1 lb of identified dried edible food (catalogue lotDefinition)", [], "as identified", "No single value: the catalogue lot must record its ingredients, so it converts by the identified ingredient's record. A lot with no identified contents is not a valid lot under its own definition and has no conversion.", kind="by identified contents"),
     row("DZ-LOCAL-041", "Dried fruit", "lot of 1 lb", LB_G, "lot of 1 lb of identified dried fruit (catalogue lotDefinition)", [("apples, dried", "apples_dried"), ("apricots, dried", "apricots_dried"), ("prunes, dried", "prunes_dried"), ("blueberries, dried, sweetened", "blueberries_dried")], "dried, uncooked", "Converts by the fruit the lot records. The four references bracket 240 to 317 kcal per 100 g; no mixed-fruit average is invented.", kind="by identified contents"),
     row("DZ-LOCAL-042", "Dried meat", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("beef jerky, chopped and formed (default reference)", "jerky"), ("beef, cured, dried (documented alternative variant)", "beef_cured_dried")], "dried", "Beef jerky is the approved default reference. Cured dried beef (153 kcal per 100 g) is kept as a documented alternative variant. The two are different preparation methods and are not interchangeable."),
     row("DZ-LOCAL-050", "Fermented cabbage", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("sauerkraut, canned, solids and liquids", "sauerkraut")], "fermented, solids and liquids", "Very low energy per pound."),
     row("DZ-LOCAL-053", "Fish oil", "US qt", qt_oil, "1 US qt = 946.353 mL; density 0.92 g/mL (CAMEO states 0.918 to 0.927)", [("cod liver oil", "cod_liver_oil")], "oil", "Density is from CAMEO (Museum of Fine Arts, Boston), not from the nutrient record. A quart is a large quantity: the energy is in oil, which is not a complete food."),
     row("DZ-LOCAL-059", "Fresh fish", "lb", LB_G, "1 avoirdupois lb = 453.59237 g of fillet or flesh", [("lean fish: Atlantic cod, raw", "cod_raw"), ("fatty fish: chinook salmon, raw", "salmon_raw")], "raw flesh", "Converts by the species caught; the two references bracket lean and fatty fish. Whole-fish edible yield was not retrieved, so a pound of whole fish is not covered.", kind="by identified contents"),
     row("DZ-LOCAL-060", "Fresh vegetables", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("carrots", "carrots"), ("onions", "onions"), ("cabbage", "cabbage"), ("tomatoes", "tomatoes")], "raw", "Converts by the vegetable; the references span 18 to 41 kcal per 100 g. Starchy vegetables (potatoes) are already in the approved table.", kind="by identified contents"),
     row("DZ-LOCAL-065", "Goat milk", "US qt", qt_goat, "1 US qt = 976 g (FDC portion weight)", [("goat milk, fluid", "goat_milk")], "fluid", ""),
     row("DZ-LOCAL-073", "Hard bread", "each", hardtack_g, "one hardtack cracker, 1.7 oz = 48.1941893125 g (historical reference weight from the 1.6 to 1.8 oz range, Civil War Monitor); a standardized catalogue reference, not a universal historical cracker weight", [("matzo, plain (analog)", "matzo")], "baked, dry", "USDA holds no hardtack record, so a flour-and-water cracker is used as an analog. Cross-check: the historical Union ration was 9 to 10 crackers a day, which is about 1,800 kcal at this value, close to one ration."),
     row("DZ-LOCAL-074", "Hard cheese", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("cheddar cheese (analog)", "cheddar")], "hard, aged", "Cheddar stands in for hard cheese in general."),
     row("DZ-LOCAL-078", "Honey", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("honey", "honey")], "liquid or crystallized", ""),
     row("DZ-LOCAL-083", "Jam", "each", LB_G, "standard catalogue jar: net edible contents 16 oz (1 lb) = 453.59237 g; container weight is excluded from nutrition and included in physical inventory weight where applicable; an approved catalogue sale-unit definition, not a USDA packaging specification", [("jams and preserves", "jam")], "preserved", "Energy 278 kcal per 100 g (calculated, not analytical)."),
     row("DZ-LOCAL-105", "Pickled vegetables", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("sour cucumber pickles", "pickles")], "pickled, drained", "Other pickled vegetables vary; this is the cucumber record only."),
     row("DZ-LOCAL-110", "Preserved fruit", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("fruit cocktail, canned, extra heavy syrup", "fruit_cocktail")], "canned in syrup, solids and liquids", "A canned fruit record stands in for preserved fruit; the syrup strength varies."),
     row("DZ-LOCAL-123", "Salt", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("table salt", "salt")], "dry", "No energy; salt is a preservative and a seasoning, not a ration."),
     row("DZ-LOCAL-124", "Salted fish", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("cod, dried and salted", "cod_dried_salted")], "dried and salted, uncooked", "Shares the Dried fish record."),
     row("DZ-LOCAL-140", "Shellfish (seasonal)", "lb", LB_G, "standard catalogue sale unit: one pound of shucked edible shellfish meat (453.59237 g)", [("clams, raw, edible meat", "clam")], "raw shucked meat", "Clams stand in for shellfish. Shellfish sold in the shell needs a separately established edible-yield conversion; the shucked-meat value must not be applied to gross in-shell weight."),
     row("DZ-LOCAL-142", "Smoked fish", "lb", LB_G, "1 avoirdupois lb = 453.59237 g", [("chinook salmon, smoked (lox)", "lox")], "smoked, regular", "Lox is a mild-cure product; hot-smoked dry fish would hold more energy."),
     row("DZ-LOCAL-155", "Vinegar", "US qt", qt_vinegar, "1 US qt = 4 cups of 239 g (FDC portion weight)", [("cider vinegar", "cider_vinegar")], "liquid", "Low energy; a condiment and preservative."),
    ]
    out.append({"id": "DZ-LOCAL-001", "name": "Animal feed", "saleUnit": "lb", "valueKind": "not human food", "variants": [], "status": APPROVED_STATUS, "verification": VERIFICATION_NON_FOOD, "rationUnits": "none",
                "notes": "Fodder is not a human ration, so no human energy value applies. Livestock feeding uses the F20A grain row and the hen feed table, not this conversion."})
    out.append({"id": "DZ-LOCAL-075", "name": "Hay", "saleUnit": "lb", "valueKind": "not human food", "variants": [], "status": APPROVED_STATUS, "verification": VERIFICATION_NON_FOOD, "rationUnits": "none",
                "notes": "Hay is livestock fodder. F20A counts it as forage acres and winter stored feed, not as human rations."})
    out.sort(key=lambda r: r["id"])
    for r in out:
        if r["id"] in APPROVED:
            r["approvedInterpretation"] = APPROVED[r["id"]]
    return out


APPROVED_STATUS = "Approved (author 2026-12-10, C5)"
VERIFICATION = "Verified 2026-12-10: identity, edible quantity, energy source (USDA FDC SR Legacy or second mirror), units, package quantity, arithmetic (kcal per sale unit = g x kcal/100 g /100; rations = kcal / 2000) and edible/non-edible treatment"
VERIFICATION_NON_FOOD = "Verified 2026-12-10: not human food; gives no ration units"
APPROVED = {
    "DZ-LOCAL-042": "beef jerky is the default reference (410 kcal per 100 g, 1 lb); cured dried beef is a documented alternative variant; the two are not interchangeable",
    "DZ-LOCAL-083": "the standard catalogue jar is 16 oz (1 lb, 453.59237 g) of net edible contents, 278 kcal per 100 g; container weight is excluded from nutrition and counted in inventory weight where applicable; a catalogue sale-unit definition, not a USDA packaging specification",
    "DZ-LOCAL-073": "1.7 oz (48.1941893125 g) per cracker with the USDA matzo analog; a standardized catalogue reference, not a universal historical weight",
    "DZ-LOCAL-140": "the standard sale unit is one pound of shucked edible shellfish meat; shellfish sold in the shell needs a separately established edible-yield conversion and the shucked value is never applied to gross in-shell weight"}


def build():
    rs = rows()
    ok = lambda r: any(v["rationsPerSaleUnit"] for v in r["variants"])
    return {"decision": "DR-01 Option B with safeguards, 2026-12-08; follow-up interpretations approved 2026-12-08",
            "approvedInterpretations": APPROVED, "decisionNote": "C5 (author, 2026-12-10): approval conditional on individual verification; all records passed: 23 with verified energy values, 2 not human food (no ration units), the remainder convert by identified contents. The four earlier interpretations are preserved.",
             "status": "Approved (author, 2026-12-10, C5) after individual verification; salt carries no caloric value; animal feed and hay give no ration units",
            "method": "rations per sale unit = kcal per sale unit / 2,000; energy equivalence only, not nutritional adequacy; values unrounded",
            "noPriceChange": True, "foods": rs,
            "counts": {"records": len(rs), "withEnergyValue": sum(1 for r in rs if ok(r)), "byIdentifiedContents": sum(1 for r in rs if r["valueKind"] == "by identified contents"),
                       "notHumanFood": sum(1 for r in rs if r["valueKind"] == "not human food"), "saleUnitUndefined": sum(1 for r in rs if r["valueKind"] == "sale unit weight undefined")}}


if __name__ == "__main__":
    out = build()
    if "--write" in sys.argv:
        OUT.write_text(json.dumps(out, indent=1) + "\n")
    else:
        print(json.dumps(out, indent=1))
