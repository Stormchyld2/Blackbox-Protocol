"""Block 6 paper-play scenarios (2026-12-09): one executed record per era, using only printed-rule procedures, sheet fields and a seeded D100.
Rules used: F18A section 0, F18/F18C (market states), F20 Block 5 with the DESIGN-NOTES 7.3 Standard lookup, F21 Block 4 and the approved roll-under workmanship thresholds,
F22D 7, F22F 9, the encumbrance rule bands. Nothing here sets a rule or value; every input that is not a rule is labelled ASSUMED. Usage: python3 -I tools/integrity/block6_scenarios.py [--markdown]"""
import json, math, random, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import sl_market as SM, facility_capacity as FC, construction_ladder as CL
ROOT = Path(__file__).resolve().parents[2]
CAT = {p["id"]: p for p in json.load(open(ROOT / "World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json"))["products"]}
SEED = 20261209


def roll(rng, target, level):
    """D100 roll-under with the approved workmanship thresholds (F21). Returns r and the outcome."""
    r = rng.randint(1, 100)
    if r == 100:
        return r, "critical failure"
    if r > target:
        return r, "failure"
    m = target - r
    ex = {3: 6, 4: 11, 5: 16}.get(level)
    if ex and r <= ex:
        q = "Exceptional"
    elif level >= 2 and m >= math.ceil(0.35 * target):
        q = "Superior"
    elif m >= math.ceil(0.15 * target):
        q = "Standard"
    else:
        q = "Basic"
    q = {1: ("Basic", "Standard"), 2: ("Basic", "Standard", "Superior")}.get(level, ("Basic", "Standard", "Superior", "Exceptional"))[min(("Basic", "Standard", "Superior", "Exceptional").index(q), {1: 1, 2: 2}.get(level, 3))]
    return r, ("critical success, " if r == 1 else "success, ") + q


def deprivation(days_unsupplied, supplied_streak=0):
    """DESIGN-NOTES 7.3 Standard lookup: counter = whole unsupplied days less 1 per 4 consecutive supplied days; stamina 5 per unmet day; thresholds water 2/3/5, food 4/7/21."""
    return days_unsupplied - supplied_streak // 4


def band(counter, thresholds):
    out = "none"
    for name, t in zip(("Deprived", "Severely deprived", "Critical deprivation"), thresholds):
        if counter >= t:
            out = name
    return out


def core():
    rng = random.Random(SEED); log = []
    income, life, debt = 3800, 2600, 300
    disc = income - life - debt
    cash, bank = 500, 2000
    bank += disc; log.append(("Month 1 (F18A 0)", "discretionary = %d - %d - %d = %d; bank 2000 + %d = %d" % (income, life, debt, disc, disc, bank)))
    sku = CAT["SKU-0155"]; price = sku["price_cents"]
    cash_c = cash * 100 - price
    log.append(("Buy a soldering iron (F18, code C in Core)", "posted price $%.2f, no roll; cash $500.00 -> $%.2f; inventory +1 record (SKU-0155, %d oz)" % (price / 100, cash_c / 100, sku["weight_oz"])))
    log.append(("Routine repair (F21 Block 4)", "qualified, has the iron and parts, no uncertainty: no roll, Standard quality, parts spent"))
    r, res = roll(rng, 55, 2)
    log.append(("Consequential repair of the patrol radio (F21 Block 4)", "ASSUMED target 55, competency level 2; D100 = %d: %s" % (r, res)))
    log.append(("Emergency: power outage, days 1-3 (F20 Block 5, F22F 9)", "power state Unavailable by event; supply days now tracked: water 3 days, food 5 days; each day subtract 1 from each"))
    water_days, food_days = 3, 5
    for d in range(1, 5):
        water_days = max(0, water_days - 1) if water_days else 0
    unsup = 1  # day 4 water unmet
    c = deprivation(unsup)
    log.append(("Day 4", "water 0 left: demand 0 of 1 (below half), unmet day; water counter %d (%s); stamina -5; food days left %d" % (c, band(c, (2, 3, 5)), food_days - 4)))
    clinic = FC.operational(D(10), D(6), D(4), utility_ok=False)
    log.append(("Clinic that needs power (F22F 9, declared)", "power Unavailable: operational capacity %s (it is 4 with power)" % clinic))
    return {"era": "Core", "rolls": 1, "calcs": 10, "lookups": 5, "records_n": 6, "gm_decisions": 3, "software": False, "log": log,
            "state": {"cash": "$%.2f" % (cash_c / 100), "bank": "$%d" % bank, "water counter": c}}


def signal_lost():
    rng = random.Random(SEED + 1); log = []
    funds = 1500
    log.append(("Start (F18, D1)", "$1,500 in the accepted currency, ASSUMED split cash $400, bank $1,100"))
    sku = CAT["SKU-0155"]
    st = "Limited"; exact = SM.buy_exact(sku["price_cents"], st, 1); paid = SM.cents(exact)
    log.append(("Restricted market (the availability rule code R, F18C)", "ASSUMED one recorded seller contact satisfies code R; market state Limited x1.25; durable equipment limit = number the group can document using (1)"))
    log.append(("Buy 1 soldering iron (F18C 2)", "%d cents x 1.25 = %s, rounded once = %d cents ($%.2f); cash $400.00 -> $%.2f" % (sku["price_cents"], exact, paid, paid / 100, 400 - paid / 100)))
    log.append(("Barter (F18)", "trade 2 spare batteries for 1 day of water from a neighbor, both legs agreed, no valuation; inventory -2 batteries, supply +1 water day"))
    clinic = FC.operational(D(10), D(6), D(4), utility_ok=False)
    log.append(("Utility outage (F22F 9, F22B 4)", "recorded event: water Unavailable at the clinic; operational capacity %s (4 when water is Available)" % clinic))
    r, res = roll(rng, 45, 1)
    log.append(("Scavenging (F18 Block 4)", "uncertain, one PER check, ASSUMED target 45: D100 = %d: %s; the GM decided once the site holds 1 battery and 2 days of water" % (r, "success" if "success" in res else res)))
    r2, res2 = roll(rng, 50, 2)
    log.append(("Repair the radio (F21 Block 4, important work)", "ASSUMED target 50, level 2: D100 = %d: %s" % (r2, res2)))
    log.append(("Shortages (F20 Block 5)", "party of 3, food 2 days, water 4 days; day 3 food unmet for all: food counter 1, stamina -5 each (3 characters); water covered; nothing rolled"))
    return {"era": "Signal Lost", "rolls": 2, "calcs": 6, "lookups": 6, "records_n": 6, "gm_decisions": 5, "software": False, "log": log,
            "state": {"cash": "$%.2f" % (400 - paid / 100), "food counter": 1}}


def dead_zone():
    rng = random.Random(SEED + 2); log = []
    str_, ath = 30, 45
    C = D(str_) * D("1.10231")
    Cp = (C * D("1.05"))
    gear_oz = CAT["SKU-0155"]["weight_oz"] + CAT["SKU-0001"]["weight_oz"]
    ratio = D(gear_oz) / D(16) / Cp
    log.append(("Expedition plan (F20 Block 5)", "4 characters, 6 days: food 24 rations, water 24 rations = 6 days each; the line to carry is days of supply"))
    log.append(("Carrying capacity (the encumbrance rule)", "STR %d: C = %s lb; Athletics %d (+5%%): C' = %s lb; carried gear %d oz (iron + radio pair) = %.0f%% of C' = %s; ration and water mass is not defined by any rule" % (str_, C.quantize(D("0.01")), ath, Cp.quantize(D("0.01")), gear_oz, ratio * 100, "Unencumbered")))
    r, res = roll(rng, 45, 1)
    log.append(("Scavenging (F18 Block 4)", "uncertain: one check, ASSUMED target 45: D100 = %d: %s; the GM set the site's contents once (6 rations of food)" % (r, "success" if "success" in res else res)))
    log.append(("Supply shortage (F20 Block 5)", "a water container is lost on day 3: water 8 rations for 4 characters covers 2 days; days 3 and 4 unmet"))
    cw = deprivation(2)
    log.append(("Deprivation lookup (DESIGN-NOTES 7.3 Standard)", "two unmet water days: counter %d (%s); stamina -5 per unmet day per character (-10 total each)" % (cw, band(cw, (2, 3, 5)))))
    r2, res2 = roll(rng, 50, 2)
    log.append(("Repair equipment (F21 Block 4)", "important work, ASSUMED target 50, level 2: D100 = %d: %s" % (r2, res2)))
    fh = [row for row in CL.rows().items() if row[0] == "family house"][0][1]
    hrs, crew = int(fh["laborHours"]), int(fh["maxWorkers"])
    days = D(hrs) / (D(crew) * 8)
    log.append(("Staged construction (F22D 7): family house, Dead Zone", "lookup: %d hours, scale %s, crew %d, %.1f days at full crew; stages: site and foundation, structure, enclosure, services, finish; competency lead level V" % (hrs, fh["scale"], crew, days)))
    rolls = []
    for stg in ("site and foundation", "structure", "enclosure", "services", "finish"):
        rr, rs = roll(rng, 55, 5); rolls.append("%s D100 %d %s" % (stg, rr, rs))
    log.append(("Stage checks (ASSUMED target 55, level 5)", "; ".join(rolls)))
    return {"era": "Dead Zone", "rolls": 7, "calcs": 6, "lookups": 5, "records_n": 8, "gm_decisions": 5, "software": False, "log": log, "state": {"water counter": cw, "house days": "%.1f" % days}}


def markdown():
    out = []
    for f in (core, signal_lost, dead_zone):
        s = f()
        out.append("### %s scenario\n| Step | Execution |\n|---|---|" % s["era"])
        for a, b in s["log"]:
            out.append("| %s | %s |" % (a, b))
        out.append("Final state: " + ", ".join("%s %s" % kv for kv in s["state"].items()) + ".\n")
    return "\n".join(out)


def build():
    return {"core": core(), "signalLost": signal_lost(), "deadZone": dead_zone()}


if __name__ == "__main__":
    print(markdown() if "--markdown" in sys.argv else json.dumps(build(), indent=1, default=str))
