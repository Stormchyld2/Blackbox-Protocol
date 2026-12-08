"""Reference arithmetic for the Signal Lost market procedure (F18C, D5; amended 2026-12-07). Dollars only; no BVU.

Five market states with the creator-approved baseline progression (Surplus 0.75, Normal 1.00, Limited 1.25, Shortage 1.50,
Critical 2.00) plus Unavailable (no ordinary purchase). x3 and x10 are exceptional crisis pricing options, not states.
Prices are integer cents; full precision until the final transaction; rounded once, halves up, no minimum.
Usage: python3 tools/integrity/sl_market.py --examples
"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP

FACTOR = {"Surplus": D("0.75"), "Normal": D("1.00"), "Limited": D("1.25"), "Shortage": D("1.50"), "Critical": D("2.00")}  # Unavailable = no ordinary purchase
CRISIS = (D("3"), D("10"))      # exceptional GM-invoked options only; never the result of the state table
ROUTES = ("Open", "Strained", "Disrupted", "Cut")
LOCAL = ("Abundant", "Adequate", "Partial", "None")
STATE = {  # route -> state for each local supply column, in LOCAL order
    "Open": ("Surplus", "Normal", "Normal", "Limited"),
    "Strained": ("Normal", "Normal", "Limited", "Shortage"),
    "Disrupted": ("Normal", "Limited", "Shortage", "Critical"),
    "Cut": ("Limited", "Shortage", "Critical", "Unavailable"),
}
ORDER = ("Surplus", "Normal", "Limited", "Shortage", "Critical", "Unavailable")
HOUSEHOLD_DAYS = {"Surplus": None, "Normal": None, "Limited": 14, "Shortage": 7, "Critical": 3}  # days of the buying group's essential consumption
MERCHANT_BUY = D("0.75")        # adjustable baseline
CONDITION = {"New": D("1.00"), "Good": D("0.85"), "Fair": D("0.65"), "Poor": D("0.40"), "Damaged but Repairable": D("0.20")}


def cents(exact):
    """Round a full-precision cents total once, at the final transaction (halves up, no minimum)."""
    exact = D(exact)
    return 0 if exact <= 0 else int(exact.quantize(D("1"), rounding=ROUND_HALF_UP))


def state(route, local):
    return STATE[route][LOCAL.index(local)]


def buy_exact(base_cents, st, qty=1, crisis=None):
    if st == "Unavailable":
        raise ValueError("Unavailable = no ordinary purchase")
    if crisis is not None:
        if st != "Critical" or D(crisis) not in CRISIS:
            raise ValueError("crisis pricing only from Critical, at x3 or x10")
        return D(base_cents) * D(crisis) * D(qty)
    return D(base_cents) * FACTOR[st] * D(qty)


def merchant_offer_exact(base_cents, st, cond, qty=1, rate=MERCHANT_BUY):
    if st == "Unavailable":
        raise ValueError("Unavailable = no ordinary purchase")
    return D(rate) * D(base_cents) * FACTOR[st] * CONDITION[cond] * D(qty)


def bundle(exacts):
    return cents(sum((D(x) for x in exacts), D("0")))


def household_limit_units(st, group_size, units_per_person_day):
    """Units of an essential household item one buying group may buy per 7-day period, before the seller's actual stock."""
    d = HOUSEHOLD_DAYS[st]
    return None if d is None else int(D(d) * D(group_size) * D(units_per_person_day))


def crisis_rejected():
    """Crisis pricing from a non-Critical state, or at another factor, must be refused."""
    for st, f in (("Normal", 3), ("Shortage", 10), ("Critical", 4)):
        try:
            buy_exact(100, st, crisis=f)
            return False
        except ValueError:
            pass
    return True


def examples():
    return [
        {"id": "E1", "case": "4,999-cent radio pair, Surplus", "result": cents(buy_exact(4999, "Surplus"))},
        {"id": "E2", "case": "4,999-cent radio pair, Normal", "result": cents(buy_exact(4999, "Normal"))},
        {"id": "E3", "case": "4,999-cent radio pair, Limited", "result": cents(buy_exact(4999, "Limited"))},
        {"id": "E4", "case": "4,999-cent radio pair, Shortage", "result": cents(buy_exact(4999, "Shortage"))},
        {"id": "E5", "case": "4,999-cent radio pair, Critical", "result": cents(buy_exact(4999, "Critical"))},
        {"id": "E6", "case": "bundle of 333 and 334 cents, Shortage, rounded once", "result": bundle([buy_exact(333, "Shortage"), buy_exact(334, "Shortage")])},
        {"id": "E7", "case": "merchant offer for a Fair 4,999-cent item, Limited", "result": cents(merchant_offer_exact(4999, "Limited", "Fair"))},
        {"id": "E8", "case": "a half cent rounds up (2.5 cents)", "result": cents("2.5")},
        {"id": "E9", "case": "Cut route with no local supply", "result": state("Cut", "None")},
        {"id": "E10", "case": "crisis x3 on a 4,999-cent item from Critical", "result": cents(buy_exact(4999, "Critical", crisis=3))},
        {"id": "E11", "case": "household limit: group of 4, Shortage, 2 units per person-day", "result": household_limit_units("Shortage", 4, 2)},
    ]


if __name__ == "__main__":
    if "--examples" in sys.argv:
        print(json.dumps({"factors": {k: str(v) for k, v in FACTOR.items()}, "crisis": [str(x) for x in CRISIS],
                          "householdDays": HOUSEHOLD_DAYS, "crisisRejected": crisis_rejected(), "merchantBuy": str(MERCHANT_BUY),
                          "states": {f"{r}/{l}": STATE[r][i] for r in ROUTES for i, l in enumerate(LOCAL)},
                          "monotonic": all(ORDER.index(STATE[r][i]) <= ORDER.index(STATE[r][i + 1]) for r in ROUTES for i in range(3))
                                       and all(ORDER.index(STATE[ROUTES[j]][i]) <= ORDER.index(STATE[ROUTES[j + 1]][i]) for j in range(3) for i in range(4)),
                          "examples": examples()}, indent=1))
