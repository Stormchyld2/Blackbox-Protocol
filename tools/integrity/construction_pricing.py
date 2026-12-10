#!/usr/bin/env python3
"""Construction material pricing authority (RF-05 and RF-07, author directive 2026-12-10). Dead Zone BVU and Core/Signal Lost dollars stay separate; no dollar is converted to BVU.

Dead Zone reference BVU per trade unit comes from, in order:
  1. a catalogue valuation (DZ-LOCAL basePoints / K=4) times the stated unit conversion, class "materials" (authority-derived, applied);
  2. a labor-content value (hours / 8 x the approved wage of the work's level 2/3/5/8/12): hours are creator-approved valuation assumptions for the fourteen labor-content forms only, not production durations.
A settlement price applies the settlement's "materials" factor once to the exact reference and rounds once to a quarter-BVU (D4).
A catalogue item priced by merchant quote carries the merchant's price with no factor. Lots: whole packages are paid in full; the bulk and small package sizes come from the form record.
"""
import json
import os
import sys
from decimal import Decimal as D, ROUND_CEILING

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import settlement_price as SP  # noqa: E402
import construction_material_families as CM  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WAGE = {1: D(2), 2: D(3), 3: D(5), 4: D(8), 5: D(12)}
# authority-derived conversions: form -> (catalogue item, catalogue units per trade unit)
AUTHORITY = {
    "MAT-095": ("DZ-LOCAL-031", D(1)),          # copper wire per ft; one foot of cable is one foot of wire
    "MAT-102": ("DZ-LOCAL-134", D("3.19")),     # scrap steel per lb; 3.19 lb per foot of 2x2x1/4 angle (AISC shape table)
}


def forms():
    with open(os.path.join(ROOT, "Mechanics/Crafting-and-Construction/CONSTRUCTION-MATERIALS-FAMILIES.proposed.json"), encoding="utf-8") as f:
        return {x["id"]: x for x in json.load(f)["forms"]}


def approved_labor_reference(form_id):
    """Exact economic reference from the approved assumed hours; not a crafting duration."""
    for row in CM.FORMS:
        if row[0] == form_id and row[10] is not None and row[12] is None:
            return row[10] / D(8) * WAGE[row[11]]
    return None


def reference_bvu(form_id):
    """(exact reference BVU per trade unit, basis, applied) for a form; applied is True for catalogue and approved labor valuations."""
    f = forms()[form_id]
    if form_id == "MAT-092":
        rec = SP.items()["DZ-LOCAL-064"]
        return D(rec["basePoints"]) / SP.K / PANE_SQUARE_FEET, "catalogue DZ-LOCAL-064 15 points / K=4 = 3.75 BVU a pane, divided by 6 sq ft (approved)", True
    if form_id in AUTHORITY:
        item, per = AUTHORITY[form_id]
        rec = SP.items()[item]
        return D(rec["basePoints"]) / SP.K * per, f"catalogue {item} {rec['basePoints']} points / K=4 x {per}", True
    labor = approved_labor_reference(form_id)
    if labor is not None:
        return labor, "labor content (hours assumed): " + f["dzBVUMethod"], True
    return D(f["dzBVUPerTradeUnit"]), "labor content (hours assumed): " + f["dzBVUMethod"], False


def whole_packages(trade_units, package_units):
    """Whole packages needed to cover trade_units; paid in full, the rest is stock."""
    return int((D(str(trade_units)) / D(package_units)).to_integral_value(rounding=ROUND_CEILING))


def price(form_id, trade_units, settlement_id, package="exact"):
    """Settlement price of a purchase of trade_units of a form: materials factor once, rounded once to a quarter BVU.
    package: 'exact' prices the trade units; 'bulk' or 'small' buys whole packages and pays in full."""
    f = forms()[form_id]
    units = D(str(trade_units))
    if package in ("bulk", "small"):
        size = f["bulkPackageTradeUnits"] if package == "bulk" else f["smallCraftingPackageTradeUnits"]
        units = D(whole_packages(units, size) * size)
    if form_id == "MAT-092":
        units = D(whole_packages(units, PANE_SQUARE_FEET)) * PANE_SQUARE_FEET
    ref, basis, applied = reference_bvu(form_id)
    factor = SP.profiles()[settlement_id]["materials"]
    exact = ref * units * D(factor) / 100
    return {"form": form_id, "tradeUnitsPaid": str(units), "referencePerUnit": str(ref), "basis": basis, "authorityApplied": applied,
            "factor": int(factor), "exact": str(exact), "final": str(SP.quarter_round(exact)), "status": "applied" if applied else "provisional (Proposed hours)"}


def merchant_quote(price_bvu, units):
    """GM or merchant quoted item: the quote is the price; no reference, no factor."""
    return {"final": str(SP.quarter_round(D(str(price_bvu)) * D(str(units)))), "basis": "merchant quote, no factor"}


# Approved Core and Signal Lost derived material reference valuations, one existing Core package record per row (same material only). Dollars never come from BVU.
CORE_ANALOG = {
    "MAT-093": ("MAT-010", "copper stock", "same material"),
    "MAT-095": ("MAT-010", "copper stock (conductor content only; insulation not priced)", "same material, partial"),
    "MAT-098": ("MAT-007", "steel sheet stock", "same material"),
    "MAT-099": ("MAT-007", "steel sheet stock", "same material"),
    "MAT-102": ("MAT-006", "mild steel stock", "same material"),
}
PANE_SQUARE_FEET = D(6)  # creator-approved 2 x 3 ft reference pane
PANE_OPTIONS = (D(1), D(6), D(12))  # historical sensitivity only


def _packages():
    with open(os.path.join(ROOT, "Mechanics/Crafting-and-Construction/CRAFTING-PURCHASE-REFERENCES.json"), encoding="utf-8") as f:
        return {p["material_id"]: p for p in json.load(f)["material_packages"]}


def core_reference_cents(form_id):
    """Approved Core/Signal Lost derived material valuation per trade unit, cents, from an existing same-material package: price per oz x net oz per trade unit. None when no same-material analog exists."""
    if form_id not in CORE_ANALOG:
        return None
    pk = _packages()[CORE_ANALOG[form_id][0]]
    per_oz = D(pk["price_cents"]) / D(pk["net_quantity"])
    net = D(forms()[form_id]["netOzPerTradeUnit"])
    return per_oz * net


def core_estimate(form_id, trade_units, quote_cents=None):
    """Material valuation in cents, not a retail offer. A merchant quote overrides the reference; missing quotes stay visible."""
    units = D(str(trade_units))
    if form_id == "MAT-092":
        units = D(whole_packages(units, PANE_SQUARE_FEET)) * PANE_SQUARE_FEET
    ref = core_reference_cents(form_id)
    if quote_cents is not None:
        return {"status": "merchant quote", "exactCents": str(D(str(quote_cents)) * units)}
    if ref is None:
        return {"status": "GM quote required", "exactCents": None}
    return {"status": "derived reference", "exactCents": str(ref * units)}


def table_rows():
    rows = []
    for fid, f in forms().items():
        ref, basis, applied = reference_bvu(fid)
        core = core_reference_cents(fid)
        rows.append({"id": fid, "name": f["name"], "unit": f"{f['tradeUnit']}; bulk {f['bulkPackageTradeUnits']}, small {f['smallCraftingPackageTradeUnits']}",
                     "bvu": ref, "applied": applied, "basis": basis, "core": core,
                     "coreAnalog": CORE_ANALOG.get(fid)})
    return rows


def table_markdown():
    out = ["| Item | Material | Unit or lot | Existing reference authority | Recommended DZ BVU per unit | Recommended Core dollar reference per unit | Derivation | Dependencies | Mechanical consequence |", "|---|---|---|---|---:|---:|---|---|---|"]
    for r in table_rows():
        auth = "catalogue (applied)" if r["id"] in AUTHORITY else ("creator-approved wage scale x assumed hours" if r["applied"] else "approved wage scale x assumed hours")
        if r["id"] == "MAT-092":
            auth = "catalogue DZ-LOCAL-064 (6 sq ft pane approved)"
        bvu_txt = f"{r['bvu'].normalize():f}"
        basis = r["basis"].replace("labor content (hours assumed): labor content:", "labor content (hours assumed):")
        if r["id"] == "MAT-092":
            bvu_txt = "0.625"
            basis = "catalogue DZ-LOCAL-064 15 points / K=4 = 3.75 BVU a pane, divided by 6 sq ft (approved)"
        core = "none: GM-quoted, no same-material analog" if r["core"] is None else "$%.2f" % (float(r["core"]) / 100)
        dep = "F22H take-off; F22G materials term; F22D infrastructure" if r["id"] in ("MAT-093", "MAT-094", "MAT-095", "MAT-096") else "F22H take-off; F22G materials term"
        cons = "applied: settlement-adjusted pricing works now" if r["applied"] else "provisional until approved: valued in take-off, rent materials term stays a floor"
        out.append(f"| {r['id']} | {r['name']} | {r['unit']} | {auth} | {bvu_txt} | {core} | {basis} | {dep} | {cons} |")
    out.append("")
    out.append("Glass pane size (MAT-092): approved 6 sq ft (2 x 3 ft), 3.75 BVU per pane, 0.625 BVU per sq ft. Whole-pane purchases are rounded up before settlement adjustment.")
    return "\n".join(out)


def validate():
    errs = []
    fm = forms()
    for fid in AUTHORITY:
        ref, _, ok = reference_bvu(fid)
        if not ok:
            errs.append(fid)
    glass = fm["MAT-092"]
    if (glass["smallCraftingPackageTradeUnits"], glass["bulkPackageTradeUnits"]) != (6, 102) or D(glass["dzBVUPerTradeUnit"]) != reference_bvu("MAT-092")[0]:
        errs.append("glass package or reference mismatch")
    if reference_bvu("MAT-095")[0] != D(1):
        errs.append("wire reference")
    return {"errors": errs, "forms": len(fm)}


if __name__ == "__main__":
    if "--table" in sys.argv:
        print(table_markdown())
    else:
        json.dump(validate(), sys.stdout)
        print()
