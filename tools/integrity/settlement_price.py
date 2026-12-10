#!/usr/bin/env python3
"""Dead Zone settlement price (F18 Dead Zone settlement price; Group 4 A1 + RF-106 P1-P4, 2026-12-10).

line price = reference BVU x (settlement factor of the item's pricingClass / 100), applied once.
Reference BVU = basePoints / 4 (K=4) for conditional_reference items; explicit BVU prices are never overwritten.
Merchant-quoted items (exceptional_gm_quote, defined_lot_gm_quote) carry the merchant's price: no factor.
A purchase adds its lines at full precision and rounds ONCE to a quarter-BVU, halves up (D4).
No scarcity, seasonal, Signal Lost crisis, buyback or merchant-limit term exists here. Dead Zone only.
"""
import json
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "data", "dead-zone", "settlement-pricing.proposed.json")
K = Decimal(4)
ERAS = ("Dead Zone",)


def _data():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def items():
    return {i["itemId"]: i for i in _data()["items"]}


def profiles():
    return {p["settlementId"]: p["factors"] for p in _data()["settlementProfiles"]}


def quarter_round(value):
    return (Decimal(value) * 4).quantize(Decimal(1), rounding=ROUND_HALF_UP) / 4


def line(item_id=None, settlement_id=None, quantity=1, era="Dead Zone", explicit_bvu=None, merchant_price=None,
         _items=None, _profiles=None):
    """Exact (unrounded) price of one line and how it was priced. Rounding belongs to the purchase."""
    q = Decimal(str(quantity))
    if explicit_bvu is not None:  # established BVU price (not a pricing record): never multiplied
        return {"exact": Decimal(str(explicit_bvu)) * q, "basis": "explicit BVU", "factorApplications": 0}
    rec = (_items or items()).get(item_id)
    if era not in ERAS or rec is None:
        raise ValueError("no Dead Zone pricing record: use the catalogue price")
    if rec["quoteMode"] != "conditional_reference":
        if merchant_price is None:
            raise ValueError("merchant-quoted item needs the merchant's price")
        return {"exact": Decimal(str(merchant_price)) * q, "basis": "merchant quote", "factorApplications": 0}
    factors = (_profiles or profiles()).get(settlement_id)
    reference = Decimal(rec["basePoints"]) / K
    if factors is None:  # no profile: the catalogue price stands
        return {"exact": reference * q, "basis": "no profile", "factorApplications": 0, "pricingClass": rec["pricingClass"]}
    factor = Decimal(factors[rec["pricingClass"]])
    return {"exact": reference * factor / 100 * q, "basis": "K=4 x class factor", "factorApplications": 1,
            "pricingClass": rec["pricingClass"], "factor": int(factor)}


def purchase(lines, settlement_id, era="Dead Zone"):
    """lines: list of dicts accepted by line() (item_id, quantity, ...). Rounds once."""
    it, pf = items(), profiles()
    priced = [line(settlement_id=settlement_id, era=era, _items=it, _profiles=pf, **l) for l in lines]
    exact = sum((p["exact"] for p in priced), Decimal(0))
    return {"exact": str(exact), "final": str(quarter_round(exact)), "lines": [{k: (str(v) if k == "exact" else v) for k, v in p.items()} for p in priced]}


if __name__ == "__main__":
    json.dump(purchase([{"item_id": "DZ-LOCAL-027", "quantity": 4}], "DZ-SET-001"), sys.stdout, sort_keys=True)
    print()
