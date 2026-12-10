#!/usr/bin/env python3
"""Dead Zone settlement food price (Group 4, decision A1; Proposed data, DR-04 provisional).

settlement price = catalogue BVU price x (settlement food factor / 100), applied once.
Rounding: full precision until the final transaction, one quarter-BVU step, halves up (D4 rule).
No scarcity, seasonal, Signal Lost crisis, buyback or merchant-limit term exists here.
"""
import json
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROFILES = os.path.join(ROOT, "data", "dead-zone", "settlement-pricing.proposed.json")
ERAS = ("Dead Zone",)


def food_factors():
    with open(PROFILES, encoding="utf-8") as f:
        d = json.load(f)
    return {p["settlementId"]: p["factors"]["food"] for p in d["settlementProfiles"]}


def quarter_round(value):
    return (Decimal(value) * 4).quantize(Decimal(1), rounding=ROUND_HALF_UP) / 4


def settlement_price(base_bvu, factor, era="Dead Zone", quantity=1, category="food"):
    """Unrounded and final (quarter-BVU) price of `quantity` units; bundle rounded once."""
    applies = era in ERAS and category == "food"
    if not applies:
        factor = 100  # factor not applicable: catalogue price stands
    exact = Decimal(str(base_bvu)) * Decimal(factor) / Decimal(100) * Decimal(quantity)
    return {"exact": str(exact), "final": str(quarter_round(exact)), "factorApplications": 1 if applies else 0}


if __name__ == "__main__":
    fs = food_factors()
    out = {"settlements": len(fs), "factor85": sum(1 for v in fs.values() if v == 85), "factor115": sum(1 for v in fs.values() if v == 115),
           "examples": {"85": settlement_price(10, 85), "115": settlement_price(10, 115)}}
    json.dump(out, sys.stdout, sort_keys=True)
    print()
