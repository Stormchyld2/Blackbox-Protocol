#!/usr/bin/env python3
"""RF-08 land quote and RF-01 starting assets (author decisions 2026-12-09, Option A). Reads no new values.

Land: price = recorded land quote + improvements replacement value x condition (F22G 11). A quote is either recorded (an amount,
including a recorded 0, with a source) or absent; absent never becomes 0. Starting assets: starting funds, F18B financing where
executable, or a starting-resource configuration entry (F07.1 7.1.13). F18B limits are reused unchanged (10% down, flat 10% charge
rounded half up once, installment = floor(total/term), debt at most 25% of net income, income covers lifestyle + debts).
Real property has no F18B category: financing it is not executable. Dead Zone: 100 BVU, no financing, no dollar conversion.
Usage: python3 -I tools/integrity/starting_assets.py
"""
import json, math, sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import property_valuation as PV

ABSENT = None   # an absent land quote; D("0") is a recorded zero and is different
FUNDS = {"Core": D(2500), "Signal Lost": D(1500), "Dead Zone": D(100)}
F18B_TERMS = {"personal": (6, 12, 24), "professional": (12, 24, 36), "vehicle": (24, 36, 48, 60), "commercial": (24, 36, 48, 60), "agricultural": (24, 36, 48, 60)}   # F18B 2; "real property" is deliberately absent
DEBT_CAP = D("0.25")


def land_price(land_in_sale, quote, improvements_value, condition=D("1.00")):
    """Return the price case. quote: None = absent, Decimal = recorded (0 allowed)."""
    imp = (D(improvements_value) * D(condition)).quantize(D("0.01"), rounding=ROUND_HALF_UP) if improvements_value is not None else None
    if not land_in_sale:
        if imp is None:
            return {"status": "invalid", "reason": "no land and no improvements"}
        return {"status": "ok", "case": "improvements only", "price": imp}
    if quote is ABSENT:
        return {"status": "blocked", "reason": "land quote absent: the land cannot be sold or leased", "price": None}
    q = D(quote)
    if q < 0:
        return {"status": "invalid", "reason": "land quote cannot be negative"}
    if imp is None:
        return {"status": "ok", "case": "land only", "price": q}
    return {"status": "ok", "case": "combined", "price": q + imp}


def financing(era, price, category, net_income, active_employment, lifestyle, existing_debt, term, sl_enabled=False, funds=None):
    """F18B creation-time financing check. Returns status and the figures used."""
    if era == "Dead Zone":
        return {"status": "prohibited", "reason": "Dead Zone: financing disabled by default; 100 BVU, no dollar conversion"}
    if era == "Signal Lost" and not sl_enabled:
        return {"status": "prohibited", "reason": "Signal Lost creation-time financing is disabled unless the campaign configuration enables it"}
    if category not in F18B_TERMS:
        return {"status": "blocked", "reason": "no approved F18B category for '%s': not executable (F22B 6, RF-95)" % category}
    if not active_employment:
        return {"status": "prohibited", "reason": "documented active employment required: occupation selection alone is not established income"}
    if term not in F18B_TERMS[category]:
        return {"status": "invalid", "reason": "term not in the F18B set for %s" % category}
    price = D(price); funds = FUNDS[era] if funds is None else D(funds)
    cents = price * 100                                   # F18B works in integer minor currency units
    down_c = D(math.ceil(cents * D("0.10")))
    down = down_c / 100
    if down > funds:
        return {"status": "prohibited", "reason": "down payment %s exceeds starting funds %s" % (down, funds), "down": down}
    principal_c = cents - down_c
    charge_c = (principal_c * D("0.10")).quantize(D(1), rounding=ROUND_HALF_UP)
    total_c = principal_c + charge_c
    regular_c = D(math.floor(total_c / term)); last_c = total_c - regular_c * (term - 1)
    principal, charge, total, regular, last = principal_c / 100, charge_c / 100, total_c / 100, regular_c / 100, last_c / 100
    top = max(regular, last)
    cap = (D(net_income) * DEBT_CAP)
    if existing_debt + top > cap:
        return {"status": "prohibited", "reason": "debt payments %s exceed 25%% of net income (%s)" % (existing_debt + top, cap), "down": down, "installment": regular}
    remainder = D(net_income) - D(lifestyle) - D(existing_debt) - top
    if remainder < 0:
        return {"status": "prohibited", "reason": "income does not cover lifestyle and debt (remainder %s)" % remainder, "down": down, "installment": regular}
    return {"status": "ok", "down": down, "principal": principal, "charge": charge, "total": total, "installment": regular, "last": last, "remainder": remainder}


def starting_asset(era, price, route, config_entry=None, kind="vehicle", **fin):
    """Route: 'funds', 'financing' or 'configuration'. A starting asset is never free."""
    price = D(price)
    funds = FUNDS[era]
    if kind == "title property" and route != "configuration":
        return {"status": "prohibited", "reason": "title-owned starting property is excluded unless a campaign configuration entry authorizes it"}
    if route == "funds":
        return {"status": "ok", "paid": price} if price <= funds else {"status": "prohibited", "reason": "price %s exceeds starting funds %s" % (price, funds)}
    if route == "financing":
        return financing(era, price, kind if kind != "title property" else "real property", **fin)
    if route == "configuration":
        if not config_entry or not config_entry.get("acquisitionBasis") or "financialObligation" not in config_entry:
            return {"status": "prohibited", "reason": "configuration entry must name the acquisition basis and any financial obligation"}
        inner = config_entry.get("route")
        if inner == "financing":
            return financing(era, price, "real property" if kind == "title property" else kind, **fin)
        if inner == "funds":
            return {"status": "ok", "paid": price} if price <= funds else {"status": "prohibited", "reason": "configuration cannot bypass starting funds"}
        return {"status": "prohibited", "reason": "an exception must still be paid from funds or an executable F18B category; no free property"}
    return {"status": "prohibited", "reason": "no route"}


def scenarios():
    pv = PV.example_rows()["residential"]["Core"]
    house = D(pv["replacementLaborOnly"])
    out = []
    def add(i, name, got, expect_status, cls):
        out.append({"id": i, "scenario": name, "status": got["status"], "expected": expect_status, "class": cls, "detail": {k: str(v) for k, v in got.items() if k != "status"}})
    add(1, "Core affordable starting vehicle (bicycle $400 from funds)", starting_asset("Core", 400, "funds"), "ok", "executable")
    add(2, "Core pickup $12,400 financed, documented employment, Skilled net $3,750, Modest $2,600", financing("Core", 12400, "vehicle", 3750, True, 2600, 0, 48), "ok", "executable")
    add(3, "Occupation but no active employment attempts financing", financing("Core", 12400, "vehicle", 3750, False, 2600, 0, 48), "prohibited", "intentionally prohibited")
    add(4, "Unaffordable asset ($160,000 from funds)", starting_asset("Core", 160000, "funds"), "prohibited", "intentionally prohibited")
    add(5, "Signal Lost financing, option disabled", financing("Signal Lost", 12400, "vehicle", 3750, True, 2600, 0, 48, sl_enabled=False), "prohibited", "intentionally prohibited")
    add(6, "Signal Lost financing, option enabled", financing("Signal Lost", 12400, "vehicle", 3750, True, 2600, 0, 48, sl_enabled=True, funds=1500), "ok", "executable (lender availability not guaranteed)")
    add(7, "Affordable title-owned plot ($2,000) without a configuration exception", starting_asset("Core", 2000, "funds", kind="title property"), "prohibited", "intentionally prohibited")
    add(8, "Property exception: named basis, paid from funds (small plot improvements $2,000)", starting_asset("Core", 2000, "configuration", config_entry={"acquisitionBasis": "purchase", "financialObligation": "none, paid from starting funds", "route": "funds"}, kind="title property"), "ok", "executable")
    add(9, "Land-only purchase, recorded quote $5,000", land_price(True, D(5000), None), "ok", "executable")
    add(10, "Improved property: house improvements %s + land quote $5,000" % house, land_price(True, D(5000), house), "ok", "executable")
    add(11, "Land sale with a missing quote", land_price(True, ABSENT, house), "blocked", "blocked until a quote is recorded")
    add(12, "Explicit recorded $0 land quote", land_price(True, D(0), house), "ok", "executable")
    add(13, "Real-property financing, no approved category", financing("Core", house, "real property", 3750, True, 2600, 0, 48), "blocked", "blocked by a separate unresolved dependency (RF-95)")
    add(14, "Dead Zone creation: 100 BVU, no financing, no dollar conversion", financing("Dead Zone", 100, "vehicle", 3750, True, 2600, 0, 48), "prohibited", "unchanged existing rules")
    return out


if __name__ == "__main__":
    json.dump({"funds": {k: str(v) for k, v in FUNDS.items()}, "scenarios": scenarios()}, sys.stdout, indent=1)
    print()
