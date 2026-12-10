#!/usr/bin/env python3
"""Verification of the held F22H valuations (noncanonical, 2026-12-09). Creates no price, quantity or rule and activates nothing: it re-derives every held
Dead Zone unit value and the family-house takeoff from the recorded hours, wages, catalogue points and quantities, and reports the gaps.
Usage: python3 -I tools/integrity/f22h_valuation_verification.py
"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import construction_material_families as C
import property_valuation as PV

EARNINGS_LEVEL1 = D("319.2")   # RF-86: 159.6 paid days x 2 BVU
LIFE = D(40)


def line_check():
    forms = {r["id"]: r for r in C.form_rows()}
    existing = {r["materialId"]: r for r in C.existing_rows()}
    pts = C.dz_points()
    labor_inputs = {f[0]: (f[10], f[11], f[12]) for f in C.FORMS}          # hours, level, catalogue reuse id
    existing_inputs = {e[0]: (e[7], e[8]) for e in C.EXISTING_UNITS}       # hours, level
    rows = []
    total = D(0)
    for mid, qty in C.TAKEOFF_FAMILY_HOUSE.items():
        rec = forms.get(mid) or existing[mid]
        stated = D(rec["dzBVUPerTradeUnit"])
        if mid in labor_inputs:
            hrs, lvl, reuse = labor_inputs[mid]
        else:
            (hrs, lvl), reuse = existing_inputs[mid], None
        if reuse:
            recomputed = D(pts[reuse]["basePoints"]) / 4
            method = f"catalogue valuation {reuse}: {pts[reuse]['basePoints']} points per {pts[reuse]['saleUnit']} / 4"
            if mid == "MAT-092":
                recomputed /= D(6)
                method += " / 6 sq ft per approved pane"
            source = "existing catalogue valuation (quote mode conditional_reference, GM review flagged)"
        else:
            recomputed = (D(hrs) / 8 * C.WAGE[lvl])
            method = f"labor content: {hrs} h / 8 x {C.WAGE[lvl]} BVU (level {lvl})"
            source = "proposed labor-content value (hours are ASSUMPTION)"
        ext = stated * qty
        total += ext
        rows.append({"id": mid, "name": rec["name"], "quantity": qty, "tradeUnit": rec["tradeUnit"], "unitBVUHeld": str(stated), "unitBVURecomputed": str(recomputed.quantize(D("0.001"))),
                     "unitMatches": abs(recomputed - stated) <= D("0.005"), "extendedBVU": str(ext.quantize(D("0.01"))), "method": method, "source": source, "approved": False})
    return rows, total


def build():
    rows, total = line_check()
    wire = [r for r in rows if r["id"] == "MAT-095"][0]
    glass = [r for r in rows if r["id"] == "MAT-092"][0]
    labor = D(PV.replacement_labor("Dead Zone", "family house")[2])
    no_wire = total - D(wire["extendedBVU"])
    rent = lambda mat: (labor + mat) * (D(1) / LIFE + PV.OWNER_RETURN)
    pane_sizes = {"1 sq ft pane (the takeoff's implicit size)": D(1), "6 sq ft pane (2 ft x 3 ft)": D(6), "12 sq ft pane (3 ft x 4 ft)": D(12)}
    panes = {k: {"panes": str((D(80) / v).quantize(D("0.1"))), "glassBVU": str((D(80) / v * D("3.75")).quantize(D("0.01")))} for k, v in pane_sizes.items()}
    return {
        "lines": rows,
        "totals": {"takeoffTotal": str(total.quantize(D("0.01"))), "withoutWire": str(no_wire.quantize(D("0.01"))), "wireShareOfTotal": str((D(wire["extendedBVU"]) / total * 100).quantize(D("0.1"))) + "%",
                   "glassShareOfTotal": str((D(glass["extendedBVU"]) / total * 100).quantize(D("0.1"))) + "%", "laborValue": str(labor), "materialsPerLabor": str((total / labor).quantize(D("0.01"))), "withoutWirePerLabor": str((no_wire / labor).quantize(D("0.01")))},
        "allUnitValuesRecompute": all(r["unitMatches"] for r in rows),
        "approvedLines": sum(1 for r in rows if r["approved"]),
        "glassPaneSensitivity": panes,
        "implications": {"floor": {"value": str(labor), "costRentPerYear": str(rent(D(0)).quantize(D("0.01")))},
                         "withoutWire": {"value": str((labor + no_wire).quantize(D("1"))), "costRentPerYear": str(rent(no_wire).quantize(D("0.01"))), "shareOfLevel1Earnings": str((rent(no_wire) / EARNINGS_LEVEL1 * 100).quantize(D("0.1"))) + "%"},
                         "complete": {"value": str((labor + total).quantize(D("1"))), "costRentPerYear": str(rent(total).quantize(D("0.01"))), "shareOfLevel1Earnings": str((rent(total) / EARNINGS_LEVEL1 * 100).quantize(D("0.1"))) + "%"},
                         "floorShareOfLevel1Earnings": str((rent(D(0)) / EARNINGS_LEVEL1 * 100).quantize(D("0.1"))) + "%"},
        "notInTakeoff": ["nails and fasteners (MAT-016 exists)", "paint (MAT-035 exists)", "doors and door hardware", "interior wall and ceiling finish", "flooring", "mortar for masonry (MAT-049 exists)", "drain, waste and vent pipe",
                         "electrical boxes, devices and fixtures", "heating", "structural steel (MAT-102 exists)", "hydrated lime (MAT-101)", "footing and slab quantities are not stated separately (cement 20 bags, sand 8 and gravel 12 cubic yards)"],
        "notice": "verification only: no price activated, no rent or value changed",
    }


if __name__ == "__main__":
    json.dump(build(), sys.stdout, indent=1)
    print()
