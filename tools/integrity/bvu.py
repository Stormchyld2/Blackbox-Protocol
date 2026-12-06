"""Reference arithmetic for the creator-approved Dead Zone BVU economy (D4, 2026-12-06).

Implements ONLY what the ruling specifies: market multipliers, merchant purchase at 75%, condition valuation
modifiers, full precision until the final transaction, round halfway values upward to the quarter-BVU. D13
supplement (2026-12-06): bundles are priced at full precision and rounded once; there is no minimum transaction, so
worthless goods can be worth 0.00. Reference prices are not part of this file (anchor table pending creator review).
Usage: python3 tools/integrity/bvu.py --examples | --exploits
"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP

MARKET = {"Surplus": D("0.75"), "Normal": D("1.00"), "Limited Supply": D("1.25"), "Shortage": D("1.50"), "Critical Shortage": D("2.00")}
CONDITION = {"New": D("1.00"), "Good": D("0.85"), "Fair": D("0.65"), "Poor": D("0.40"), "Damaged but Repairable": D("0.20")}
MERCHANT_BUY = D("0.75")
QUARTER = D("0.25")


def transaction(exact):
    """Round a full-precision BVU total once, at the final transaction."""
    exact = D(exact)
    if exact <= 0:
        return D("0.00")
    return (exact / QUARTER).quantize(D("1"), rounding=ROUND_HALF_UP) * QUARTER


def bundle(exacts):
    """A bundle (one transaction, several items) is summed at full precision and rounded once."""
    return transaction(sum((D(x) for x in exacts), D("0")))


def buy_price_exact(ref, market, qty=1):
    return D(ref) * MARKET[market] * D(qty)


def merchant_offer_exact(ref, market, condition, qty=1):
    return MERCHANT_BUY * D(ref) * MARKET[market] * CONDITION[condition] * D(qty)


def fmt(x):
    return f"{x:.2f}"


def examples():
    ex = []
    def add(i, text, exact, rounded): ex.append({"id": i, "case": text, "exact": str(exact.normalize() if exact else exact), "result": fmt(rounded)})
    add("E1", "12 standard daily rations (1 BVU each) bought at Normal", buy_price_exact(1, "Normal", 12), transaction(buy_price_exact(1, "Normal", 12)))
    add("E2", "12 rations bought at Shortage (x1.50)", buy_price_exact(1, "Shortage", 12), transaction(buy_price_exact(1, "Shortage", 12)))
    add("E3", "12 rations bought at Critical Shortage (x2.00)", buy_price_exact(1, "Critical Shortage", 12), transaction(buy_price_exact(1, "Critical Shortage", 12)))
    add("E4", "12 rations bought at Surplus (x0.75)", buy_price_exact(1, "Surplus", 12), transaction(buy_price_exact(1, "Surplus", 12)))
    e = merchant_offer_exact(3, "Limited Supply", "Fair")
    add("E5", "Item with illustrative reference value 3 BVU, Fair condition, sold to a merchant in a Limited Supply market (3 x 1.25 x 0.65 x 0.75)", e, transaction(e))
    add("E6", "Exact value 0.375 BVU (halfway between 0.25 and 0.50)", D("0.375"), transaction(D("0.375")))
    add("E7", "Exact value 0.125 BVU (halfway between 0 and 0.25)", D("0.125"), transaction(D("0.125")))
    add("E8", "Exact value 0.05 BVU (positive but worthless; no minimum under D13)", D("0.05"), transaction(D("0.05")))
    add("E9", "Exact value 0.00 BVU", D("0"), transaction(D("0")))
    return ex


def exploits():
    out = {}
    # (a) same-market round trip: buy one New unit, sell it back; loss ratio by reference value
    worst = []
    for r in [D("0.05"), D("0.10"), D("0.20"), D("0.25"), D("0.30"), D("0.50"), D("1"), D("2"), D("5"), D("20")]:
        for m in MARKET:
            paid = transaction(buy_price_exact(r, m))
            back = transaction(merchant_offer_exact(r, m, "New"))
            worst.append({"ref": str(r), "market": m, "paid": fmt(paid), "sellback": fmt(back), "loss": fmt(paid - back)})
    out["roundTripZeroLoss"] = [w for w in worst if D(w["loss"]) <= 0]
    # (b) splitting: ten items each worth 0.05 BVU, priced one at a time vs as one bundle (D13: bundle rounds once)
    each = D("0.05")
    out["splitting"] = {"individually": fmt(10 * transaction(each)), "bundle": fmt(bundle([each] * 10))}
    # (c) cross-market: buy where Surplus, sell where Critical Shortage (New condition, reference 10)
    cost = buy_price_exact(10, "Surplus"); sale = merchant_offer_exact(10, "Critical Shortage", "New")
    out["crossMarketMargin"] = {"cost": fmt(cost), "sale": fmt(sale), "marginPercent": str(((sale - cost) / cost * 100).quantize(D("1")))}
    # (d) same-market loss floor at ordinary values
    out["sameMarketMinimumLossRatio"] = "0.25 of price before rounding (merchant pays 75%)"
    return out


if __name__ == "__main__":
    if "--exploits" in sys.argv:
        print(json.dumps(exploits(), indent=1))
    else:
        print(json.dumps(examples(), indent=1))
