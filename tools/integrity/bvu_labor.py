"""Dead Zone labor-day valuation (D13, 2026-12-06). Dead Zone only; Signal Lost labor stays in its dollar economy.

Rates are creator-approved labor-only baselines in BVU per labor day. One labor day = 8 labor hours of active work,
the accounting unit F21 recipes already use (labor_minutes); it is NOT a daily entitlement to work (F11 section 6).
Level mapping reuses the canonical competency levels I-V. Materials, consumables, equipment, facility use and transport
are always separate charges. Pay for one engagement is one transaction: summed at full precision and rounded once.
Usage: python3 tools/integrity/bvu_labor.py --rates | --validate | --exploits
"""
import json, sys
from decimal import Decimal as D
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from bvu import transaction, bundle, fmt  # noqa: E402

HOURS_PER_LABOR_DAY = 8
RATES = {  # competency level of the work performed -> (tier name, BVU per labor day)
    1: ("Unskilled labor", D("2")), 2: ("General experienced labor", D("3")), 3: ("Skilled trade", D("5")),
    4: ("Advanced technical", D("8")), 5: ("Specialist professional", D("12")),
}


def labor_exact(level, hours):
    """Exact value of `hours` of labor-only work at a level (full precision, fractional hours allowed)."""
    return RATES[level][1] * D(str(hours)) / D(HOURS_PER_LABOR_DAY)


def pay(level, hours):
    return transaction(labor_exact(level, hours))


def rates_table():
    rows = []
    for lv, (name, r) in RATES.items():
        rows.append({"level": lv, "tier": name, "perDay": fmt(r), "perHourExact": str((r / HOURS_PER_LABOR_DAY).normalize())})
    return rows


def validate():
    import importlib
    ladder = {r["item"]: D(r["bvu"]) for r in json.loads(__import__("subprocess").check_output([sys.executable, "-I", __file__.rsplit("/", 1)[0] + "/bvu_anchors.py"], text=True))}
    out = {"subsistence": {}, "affordabilityDays": {}, "merchantCapacityInLaborDays": {}}
    ration = ladder["Hard bread"]  # one abstract ration at the staple anchor, 1 BVU
    for lv, (name, r) in RATES.items():
        out["subsistence"][name] = {"perDay": fmt(r), "daysOfFoodPerLaborDay": str((r / ration).normalize())}
    for item in ("Claw hammer", "First aid kit", "Handgun", "Long gun (hunting)", "Riding horse and tack", "Farm tractor"):
        out["affordabilityDays"][item] = {name: str((ladder[item] / r).quantize(D("0.1"))) for _, (name, r) in RATES.items()}
    for cap in (40, 80, 120):
        out["merchantCapacityInLaborDays"][str(cap)] = {name: str((D(cap) / r).quantize(D("0.1"))) for _, (name, r) in RATES.items()}
    out["startingFunds100"] = {name: str((D(100) / r).quantize(D("0.1"))) for _, (name, r) in RATES.items()}
    return out


def exploits():
    r = {}
    # hourly sub-transactions round up each hour; one engagement is one transaction
    r["hourlyGeneralPerHourTransactions"] = fmt(8 * pay(2, 1))
    r["hourlyGeneralOneEngagement"] = fmt(pay(2, 8))
    r["skilledHourlyPerHourTransactions"] = fmt(8 * pay(3, 1))
    r["skilledOneEngagement"] = fmt(pay(3, 8))
    r["bundleOfThreeTiersOneTransaction"] = fmt(bundle([labor_exact(1, 3), labor_exact(3, 2), labor_exact(5, 1)]))
    # double counting: price of a made item must not add labor on top of a reference that already contains it
    r["laborIncludedInReference"] = "the anchor ladder prices finished goods; labor is added only for services, never on top of a catalogue item price"
    # one labor day cannot pay for itself through merchant arbitrage: weekly merchant capacity is a hard bound
    r["sixSkilledDaysWeek"] = fmt(pay(3, 48))
    return r


if __name__ == "__main__":
    print(json.dumps(exploits() if "--exploits" in sys.argv else validate() if "--validate" in sys.argv else rates_table(), indent=1))
