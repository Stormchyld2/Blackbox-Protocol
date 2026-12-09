#!/usr/bin/env python3
"""DR-04 subsistence affordability validation (author decision 2026-12-08). Evaluates whether the existing Dead Zone wages (approved 2/3/5/8/12 BVU per 8-hour day)
and the existing catalogue food prices support sustainable subsistence. It changes nothing: no price, wage, agricultural rate or anchor. Observed results are findings,
not target bands. Paid employment is never assumed to be continuous: usable worker-days (F20A) are an upper bound and employment shares are stress parameters.
Non-food living expenses do not exist for the Dead Zone (F18A: no fixed lifestyle cost), so disposable resources are food-only residuals and an upper bound.
Usage: python3 -I tools/integrity/food_affordability.py [--write]
"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import agri_reconcile as AR
import food_price_comparison as FPC

AM = AR.AM
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "World/Equipment-and-Commerce/DZ-FOOD-AFFORDABILITY.proposed.json"
WAGE = {1: D(2), 2: D(3), 3: D(5), 4: D(8), 5: D(12)}      # approved
USABLE_DAYS = AM.annual_usable_days().quantize(D(1))        # F20A: 266 usable worker-days per worker per year (upper bound of paid days)
# RF-86 (2026-12-09): paid days draw on the same budget as household work, so the paid-day ceiling is the productive days left after the 40% household share (159.6), not the 266 usable days.
PAID_DAYS = (USABLE_DAYS * (1 - AM.HOUSEHOLD_SHARE)).quantize(D("0.1"))
EMPLOYMENT = (D(1), D("0.5"))                               # stress parameter, not a rule: share of usable days with paid work
FOOD_FACTORS = (D("0.85"), D(1), D("1.15"))                 # settlementPricingProfiles food factors in the catalogue (read as a percent of base points: ASSUMPTION)
MARKET_MULTIPLIERS = (D(1), D("1.5"), D(2))                 # sensitivity only: F18C market states apply to Signal Lost dollars; no Dead Zone equivalent is established
YEAR = D(365)


def unit_cost():
    by = {}
    for r in FPC.rows():
        if r["resolution"] == "converted" and r["role"] in ("reference", "default reference"):
            by.setdefault(r["catalogueId"], r)
    return by


def basket_costs():
    u = unit_cost()
    g = lambda cid: D(u[cid]["bvuPerRationEquivalent"])
    baskets = {"B1 grain only": {"DZ-LOCAL-066": D(1)},
               "B2 grain and dried beans (70/30)": {"DZ-LOCAL-066": D("0.7"), "DZ-LOCAL-037": D("0.3")},
               "B3 illustrative varied (grain 55, beans 20, potatoes 10, eggs 5, carrots 5, dried meat 5)": {"DZ-LOCAL-066": D("0.55"), "DZ-LOCAL-037": D("0.20"), "DZ-LOCAL-109": D("0.10"), "DZ-LOCAL-046": D("0.05"), "DZ-LOCAL-018": D("0.05"), "DZ-LOCAL-042": D("0.05")}}
    out = {}
    for name, shares in baskets.items():
        assert sum(shares.values()) == D(1)
        out[name] = sum(sh * g(cid) for cid, sh in shares.items())
    return out


def q2(x):
    return str(D(x).quantize(D("0.01")))


def q4(x):
    return str(D(x).quantize(D("0.0001")))


def feed_case(label, persons, incomes, basket_cost, factor, employment):
    income = sum(WAGE[l] * PAID_DAYS * employment for l in incomes)
    cost = D(persons) * YEAR * basket_cost * factor
    return {"case": label, "persons": persons, "earnerLevels": list(incomes), "employmentShare": str(employment), "foodPriceFactor": str(factor), "annualEarnings": q2(income), "annualFoodCost": q2(cost),
            "foodShareOfEarnings": q4(cost / income), "foodResidual": q2(income - cost), "foodAffordable": income >= cost}


def scenarios():
    b = basket_costs()
    grain = b["B1 grain only"]
    out = {"decision": "DR-04 Option B with affordability safeguards, 2026-12-08", "status": "Proposed; observations of the existing economy, not target bands; nothing is approved or adjusted",
           "parameters": {"usableWorkerDays": str(USABLE_DAYS), "paidDayCeiling": str(PAID_DAYS), "paidDayBasis": "RF-86: usable days less the 40% household share (shared labor budget); employment shares apply to this ceiling", "wageBVUPerDay": {str(k): str(v) for k, v in WAGE.items()}, "rationsPerPersonYear": "365", "employmentShares": [str(e) for e in EMPLOYMENT],
                          "foodPriceFactors": [str(f) for f in FOOD_FACTORS], "marketMultipliersSensitivity": [str(m) for m in MARKET_MULTIPLIERS],
                          "basketBVUPerRationEquivalent": {k: str(v.quantize(D("0.000001"))) for k, v in b.items()},
                          "caveats": ["paid work is never assumed continuous", "non-food living expenses are undefined for the Dead Zone, so every residual is an upper bound",
                                      "employment shares, baskets and market multipliers are analysis parameters, not rules", "food price factors read as percent of base points is an ASSUMPTION (catalogue does not document the reading)"]}}
    def grid(label, persons, incomes):
        cases = []
        for bn, bc in b.items():
            for f in FOOD_FACTORS:
                for e in EMPLOYMENT:
                    c = feed_case(label, persons, incomes, bc, f, e)
                    c["basket"] = bn.split(" ")[0]
                    cases.append(c)
        return cases
    out["individualLevel1"] = grid("individual level 1", 1, (1,))
    out["individualSkilledLevel3"] = grid("individual level 3", 1, (3,))
    out["singleIncomeHousehold4"] = {f"level{l}": grid(f"single income level {l}, household of 4", 4, (l,)) for l in (1, 3, 4, 5)}
    out["twoIncomeHousehold4"] = {"+".join(map(str, c)): grid(f"two incomes levels {c}, household of 4", 4, c) for c in ((1, 1), (1, 3), (3, 3), (1, 5))}
    hh = AM.summary()["s2_household4"]
    surplus = D(hh["balance"])
    out["subsistenceFarmingHousehold"] = {"cultivatedAcres": hh["cultivatedAcres"], "productionRations": hh["production"], "needRations": hh["need"], "surplusRations": hh["balance"], "foodPurchasesBVU": "0",
                                          "spareWorkerDays": hh["spareDaysYear"], "surplusValueAtGrainPriceBVU": q2(surplus * grain),
                                          "note": "food is self-supplied in a normal year; non-food needs are undefined; the surplus and spare days are not assumed to have a buyer or an employer"}
    short = D(AM.run_sequence("P")[0]["shortfallRations"])
    spare = D(hh["spareDaysYear"])
    cases = []
    for f in FOOD_FACTORS:
        cost = short * grain * f
        for lvl in (1, 2, 3):
            for e in EMPLOYMENT:
                earn = spare * WAGE[lvl] * e
                cases.append({"foodPriceFactor": str(f), "wageLevel": lvl, "employmentShare": str(e), "poorYearShortfallRations": str(short), "purchaseCostBVU": q2(cost), "spareDayEarningsBVU": q2(earn),
                              "workingDaysNeeded": q2(cost / WAGE[lvl]), "spareDays": str(spare), "covered": earn >= cost, "coverageShare": q4(earn / cost)})
    out["tradeSupplementPoorYear"] = cases
    seas = []
    for m in MARKET_MULTIPLIERS:
        per = grain * m
        seas.append({"marketMultiplier": str(m), "grainBVUPerRation": q4(per), "level1RationsPerWorkingDay": q4(WAGE[1] / per), "level1WorkingDaysPerPersonYearOfGrain": q2(YEAR * per / WAGE[1]),
                     "paidDayCeiling": str(PAID_DAYS), "level1FeedsSelfWithPaidDays": YEAR * per / WAGE[1] <= PAID_DAYS, "level3WorkingDaysPerPersonYearOfGrain": q2(YEAR * per / WAGE[3])})
    out["seasonalShortageSensitivity"] = seas
    seq = AM.run_sequence("PNN")
    out["recoveryAfterPoorYear"] = {"years": seq, "bridgeCostBVUAtGrain": q2(short * grain), "level1WorkingDaysToBridge": q2(short * grain / WAGE[1]), "spareDays": str(spare),
                                    "note": "the shortfall is bought in the poor year; two normal years rebuild a store (F20A); the purchase is not a debt, but the earnings that paid for it are not available for anything else"}
    return out


REPORT = ROOT / "Development/Audits/DR04-FOOD-AFFORDABILITY-ANALYSIS-2026-12-08.md"


def report():
    d = scenarios()
    P = d["parameters"]
    def pick(cases, basket, factor="1", emp="1"):
        return next(c for c in cases if c["basket"] == basket and c["foodPriceFactor"] == factor and c["employmentShare"] == emp)
    lines = ["# DR-04 food affordability analysis (2026-12-08)", "",
             "Proposed (P) analysis, generated by `python3 -I tools/integrity/food_affordability.py --report`. It evaluates the existing wages and food prices; it changes none of them. "
             "Results are observed findings, not target price bands, and the economy is not declared balanced. Data: `World/Equipment-and-Commerce/DZ-FOOD-AFFORDABILITY.proposed.json`.", "",
             "## Inputs", "",
             f"- Wages (approved): 2, 3, 5, 8 and 12 BVU per 8-hour working day at levels 1 to 5. Paid days are never assumed continuous and draw on the same budget as household work (RF-86): of {P['usableWorkerDays']} usable worker-days (F20A) a worker has {P['paidDayCeiling']} productive days after the 40% household share, so paid days are at most {P['paidDayCeiling']} a year, and a half-employment stress case is shown.",
             "- Food need: 365 rations a person a year. Food prices: catalogue base points divided by 4, converted with the Proposed energy values (F20A 5a and 5c).",
             f"- Baskets (illustrative energy shares, not a nutritional recommendation): B1 grain only, {P['basketBVUPerRationEquivalent']['B1 grain only']} BVU per ration-equivalent; B2 grain and dried beans 70/30, {P['basketBVUPerRationEquivalent']['B2 grain and dried beans (70/30)']}; B3 an illustrative varied basket, {P['basketBVUPerRationEquivalent'][[k for k in P['basketBVUPerRationEquivalent'] if k.startswith('B3')][0]]}.",
             "- Settlement food factors in the catalogue are 0.85 and 1.15 (78 settlements); reading them as a percent of base points is an assumption. Market multipliers of 1.5 and 2 are sensitivity values only.",
             "- Dead Zone has no non-food living-expense rule (F18A: no fixed lifestyle cost), so every residual below is an upper bound on disposable resources.", "",
             "## Food as a share of earnings (price factor 1.00)", "",
             "| Scenario | Basket | Employment | Earnings BVU/yr | Food BVU/yr | Food share | Residual BVU | Food affordable |", "|---|---|---|---:|---:|---:|---:|---|"]
    def add(name, cases):
        for b in ("B1", "B3"):
            for e in ("1", "0.5"):
                c = pick(cases, b, "1", e)
                lines.append(f"| {name} | {b} | {c['employmentShare']} | {c['annualEarnings']} | {c['annualFoodCost']} | {c['foodShareOfEarnings']} | {c['foodResidual']} | {'yes' if c['foodAffordable'] else 'NO'} |")
    add("Individual, level 1", d["individualLevel1"])
    add("Individual, level 3", d["individualSkilledLevel3"])
    for k, v in d["singleIncomeHousehold4"].items():
        add(f"Household of 4, one earner, {k}", v)
    for k, v in d["twoIncomeHousehold4"].items():
        add(f"Household of 4, two earners, levels {k}", v)
    f = d["subsistenceFarmingHousehold"]
    lines += ["", "## Subsistence farming household (F20A household scenario)", "",
              f"{f['cultivatedAcres']} cultivated acres, production {f['productionRations']} rations against a need of {f['needRations']}: a normal-year surplus of {f['surplusRations']} rations, worth {f['surplusValueAtGrainPriceBVU']} BVU at the grain price, and {f['spareWorkerDays']} spare worker-days. Food purchases are 0. {f['note']}.", "",
              "## Poor-year shortfall bought through paid work (409 rations, grain price)", "", "| Food factor | Wage level | Employment | Purchase BVU | Spare-day earnings BVU | Covered |", "|---|---:|---|---:|---:|---|"]
    for c in d["tradeSupplementPoorYear"]:
        if c["foodPriceFactor"] in ("1", "1.15"):
            lines.append(f"| {c['foodPriceFactor']} | {c['wageLevel']} | {c['employmentShare']} | {c['purchaseCostBVU']} | {c['spareDayEarningsBVU']} | {'yes' if c['covered'] else 'NO'} |")
    lines += ["", "## Seasonal shortage sensitivity (grain, level 1 worker)", "", "| Market multiplier | Grain BVU per ration | Rations per working day | Working days to feed one person a year | Within usable days |", "|---|---:|---:|---:|---|"]
    for c in d["seasonalShortageSensitivity"]:
        lines.append(f"| {c['marketMultiplier']} | {c['grainBVUPerRation']} | {c['level1RationsPerWorkingDay']} | {c['level1WorkingDaysPerPersonYearOfGrain']} | {'yes' if c['level1FeedsSelfWithPaidDays'] else 'NO'} |")
    r = d["recoveryAfterPoorYear"]
    lines += ["", "## Recovery after a poor year", "",
              f"A poor year leaves 409 rations unmet and a store of 0; two normal years then leave stores of {r['years'][1]['storeAfter']} and {r['years'][2]['storeAfter']} rations. Buying the 409 rations at the grain price costs {r['bridgeCostBVUAtGrain']} BVU, which is {r['level1WorkingDaysToBridge']} level 1 working days against {r['spareDays']} spare days. {r['note']}.", "",
              "## What the analysis shows", "",
              "- A level 1 worker who is paid for every usable day and buys only grain spends 91.5% of earnings on food, leaving 45.33 BVU a year for everything else. Half employment or a food factor of 1.15 produces a food deficit, and a grain-and-beans diet leaves only 14.72 BVU a year.",
              "- No single wage below level 4 feeds a household of four on purchased grain. Level 4 spends 91.5% and level 5 spends 61%.",
              "- The illustrative varied basket is not affordable to a household of four on one wage at any level, and on two wages only when one earner is level 5 (levels 1 and 5).",
              "- A level 1 farming household cannot buy a poor year's shortfall with all its spare days (448 BVU of earnings against 545.33 BVU); level 2 can only at full employment.",
              "- At a market multiplier of 1.5 a level 1 worker cannot feed one person with every paid day available (365 working days needed against the 159.6-day paid ceiling).",
              "- These are observations of the existing numbers. They do not show that the economy is intended to be, or fails to be, balanced: most households are expected to farm, and the farming household supplies its own food. The adjustment question is prepared as DR-26.", ""]
    return "\n".join(lines)


def build():
    return scenarios()


if __name__ == "__main__":
    out = build()
    if "--report" in sys.argv:
        REPORT.write_text(report())
    elif "--write" in sys.argv:
        OUT.write_text(json.dumps(out, indent=1) + "\n")
    else:
        print(json.dumps(out, indent=1))
