"""Reference arithmetic for the Signal Lost market procedure (F18B, D5, 2026-12-07). Dollars only; no BVU.

All numbers are Proposed (P) defaults inside the existing F18 Signal Lost ranges (plentiful x1, short x2-5,
scarce x5-20, unavailable = no sale). Prices are integer cents; full precision until the final transaction;
rounded once, halves up.
Usage: python3 tools/integrity/sl_market.py --examples
"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP

FACTOR = {"Plentiful": D("1"), "Short": D("3"), "Scarce": D("10")}   # Unavailable = no sale
F18_RANGE = {"Plentiful": (D("1"), D("1")), "Short": (D("2"), D("5")), "Scarce": (D("5"), D("20"))}
WEEKLY_CAP = {"Plentiful": None, "Short": 4, "Scarce": 1}            # units per item per customer group per 7-day cycle
STATE = {  # (route, local supply) -> state
    ("Open", "Yes"): "Plentiful", ("Open", "Partial"): "Plentiful", ("Open", "None"): "Short",
    ("Disrupted", "Yes"): "Short", ("Disrupted", "Partial"): "Short", ("Disrupted", "None"): "Scarce",
    ("Cut", "Yes"): "Short", ("Cut", "Partial"): "Scarce", ("Cut", "None"): "Unavailable",
}
MERCHANT_BUY = D("0.75")
CONDITION = {"New": D("1.00"), "Good": D("0.85"), "Fair": D("0.65"), "Poor": D("0.40"), "Damaged but Repairable": D("0.20")}


def cents(exact):
    """Round a full-precision cents total once, at the final transaction (halves up, no minimum)."""
    exact = D(exact)
    return 0 if exact <= 0 else int(exact.quantize(D("1"), rounding=ROUND_HALF_UP))


def state(route, local):
    return STATE[(route, local)]


def buy_exact(base_cents, st, qty=1):
    if st == "Unavailable":
        raise ValueError("Unavailable = no sale")
    return D(base_cents) * FACTOR[st] * D(qty)


def merchant_offer_exact(base_cents, st, cond, qty=1):
    if st == "Unavailable":
        raise ValueError("Unavailable = no sale")
    return MERCHANT_BUY * D(base_cents) * FACTOR[st] * CONDITION[cond] * D(qty)


def bundle(exacts):
    return cents(sum((D(x) for x in exacts), D("0")))


def examples():
    return [
        {"id": "E1", "case": "4,999-cent radio pair, Plentiful", "result": cents(buy_exact(4999, "Plentiful"))},
        {"id": "E2", "case": "4,999-cent radio pair, Short", "result": cents(buy_exact(4999, "Short"))},
        {"id": "E3", "case": "4,999-cent radio pair, Scarce", "result": cents(buy_exact(4999, "Scarce"))},
        {"id": "E4", "case": "bundle of 333 and 334 cents, Short, rounded once", "result": bundle([buy_exact(333, "Short"), buy_exact(334, "Short")])},
        {"id": "E5", "case": "merchant offer for a Fair 4,999-cent item, Short", "result": cents(merchant_offer_exact(4999, "Short", "Fair"))},
        {"id": "E6", "case": "a half cent rounds up (2.5 cents)", "result": cents("2.5")},
        {"id": "E7", "case": "Cut route with no local supply", "result": state("Cut", "None")},
    ]


if __name__ == "__main__":
    if "--examples" in sys.argv:
        print(json.dumps({"factors": {k: str(v) for k, v in FACTOR.items()}, "weeklyCap": WEEKLY_CAP,
                          "states": {f"{a}/{b}": s for (a, b), s in STATE.items()},
                          "withinF18Ranges": all(lo <= FACTOR[k] <= hi for k, (lo, hi) in F18_RANGE.items()),
                          "examples": examples()}, indent=1))
