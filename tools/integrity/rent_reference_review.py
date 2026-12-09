#!/usr/bin/env python3
"""DR-11: review of the F22G rent reference procedure. Reproduces the existing examples and analyses the productive-value ceiling, materials, upkeep versus
depreciation and Dead Zone affordability. Creates no value and changes no formula: every input comes from property_valuation.py, construction_material_families.py,
facility_capacity.py and food_affordability.py. Usage: python3 -I tools/integrity/rent_reference_review.py"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import property_valuation as PV
import construction_material_families as CMF
import facility_capacity as FC
import food_affordability as FA

ERAS = ("Core", "Dead Zone")


def q1(x):
    return str(D(x).quantize(D("0.1")))


def q2(x):
    return str(D(x).quantize(D("0.01")))


def examples():
    out = {}
    for kind, name in PV.EXAMPLES.items():
        row = {"facility": name}
        for era in ERAS:
            r = PV.rent(era, name)
            pv = PV.productive_value(era, name)
            cost = D(r["costRentPerYear"])
            e = {"costRent": str(cost), "productiveValueDefined": pv is not None}
            if pv is not None:
                cap = (pv * PV.INCOME_CEILING_SHARE).quantize(D("1"))
                e.update({"productiveValue": str(pv), "cap": str(cap), "referenceRent": str(min(cost, cap)), "binds": cap < cost, "margin": str(cap - cost),
                          "capToCostRatio": q1(cap / cost), "capToCostRatioAtMarket2": q1(cap / (cost * PV.MARKET_STATE["x2"]))})
            else:
                e.update({"productiveValue": None, "cap": None, "referenceRent": str(cost), "binds": False, "margin": None, "capToCostRatio": None, "capToCostRatioAtMarket2": None})
            row[era] = e
        out[kind] = row
    return out


def cap_analysis():
    ex = examples()
    with_pv = {k: [era for era in ERAS if v[era]["productiveValueDefined"]] for k, v in ex.items()}
    facilities = [n for n, f in FC.facility_table().items() if "workshop" in f["functions"]]
    ratios = {}
    for n in facilities:
        for era in ERAS:
            r = PV.rent(era, n)
            cap = PV.productive_value(era, n) * PV.INCOME_CEILING_SHARE
            ratios[f"{n} / {era}"] = q1(cap / D(r["costRentPerYear"]))
    return {"examplesWithProductiveValue": sorted(k for k, v in with_pv.items() if v), "examplesWithout": sorted(k for k, v in with_pv.items() if not v),
            "facilitiesWithWorkshopFunction": facilities, "capToCostRatioByFacility": ratios, "anyBinds": any(v[e]["binds"] for v in ex.values() for e in ERAS),
            "smallestRatio": str(min(D(x) for x in ratios.values())), "smallestRatioAtMarket2": q1(min(D(x) for x in ratios.values()) / PV.MARKET_STATE["x2"])}


def materials():
    t = CMF.build()["familyHouseTakeoff"]
    name = "family house"
    base = PV.rent("Dead Zone", name)
    labor = D(base["replacementLaborOnly"])
    out = {"labor": str(labor), "laborOnlyCostRent": base["costRentPerYear"], "sensitivityShare": str(PV.MATERIALS_SENSITIVITY), "f22hMaterialsWithoutWiring": t["withoutWiringBVU"], "f22hMaterialsTotal": t["totalBVU"]}
    for label, m in (("sensitivity50", labor * PV.MATERIALS_SENSITIVITY), ("f22hWithoutWiring", D(t["withoutWiringBVU"])), ("f22hTotal", D(t["totalBVU"]))):
        r = PV.rent("Dead Zone", name, materials=m)
        out[label] = {"materials": str(m.quantize(D("1"))), "materialsShareOfLabor": q2(m / labor), "costRent": r["costRentPerYear"],
                      "increaseOverLaborOnly": q1((D(r["costRentPerYear"]) / D(base["costRentPerYear"]) - 1) * 100)}
    out["otherFacilitiesAvailable"] = False
    out["coreDollarMaterialPricesAvailable"] = False
    return out


def overlap():
    out = {}
    for kind, name in PV.EXAMPLES.items():
        row = {}
        for era in ERAS:
            r = PV.rent(era, name)
            val = D(r["valueAfterCondition"])
            life = r["serviceLifeYears"]
            dep = val / life
            ret = val * PV.OWNER_RETURN
            upk = D(r["annualUpkeepF22C"])
            tot = dep + ret + upk
            row[era] = {"serviceLifeYears": life, "depreciation": q1(dep), "ownerReturn": q1(ret), "upkeep": str(upk),
                        "shareDepreciation": q1(dep / tot * 100), "shareUpkeep": q1(upk / tot * 100),
                        "sumBeforeRounding": q1(tot), "costRentTool": r["costRentPerYear"],
                        "ifDepreciationOverlapped": q1(ret + upk), "reductionIfOverlapped": q1(dep / tot * 100)}
        out[kind] = row
    return out


def affordability():
    rent = D(PV.rent("Dead Zone", "family house")["costRentPerYear"])
    grain = FA.basket_costs()["B1 grain only"]
    earn = lambda lvl: FA.WAGE[lvl] * FA.PAID_DAYS
    grain_year = FA.YEAR * grain
    levels = {}
    for lvl in range(1, 6):
        e = earn(lvl)
        levels[str(lvl)] = {"earnings": str(e), "rentShare": q1(rent / e * 100), "grainShare": q1(grain_year / e * 100), "combinedShare": q1((rent + grain_year) / e * 100),
                            "residual": q2(e - rent - grain_year)}
    h4 = FA.feed_case("household of 4", 4, (1,), grain, D(1), D(1))
    persons_housed = D(FC.facility_table()["family house"]["functions"]["residential"]["installedUnits"])
    return {"rentBVUPerYear": str(rent), "rentFacility": "family house", "personsHoused": str(persons_housed),
            "grainBVUPerRation": q2(grain), "grainRationsPerPersonYear": str(FA.YEAR), "grainBVUPerPersonYear": q2(grain_year),
            "usablePaidDays": str(FA.PAID_DAYS), "levels": levels,
            "level1Shortfall": q1((rent + grain_year) / earn(1) * 100 - 100),
            "householdOf4OneEarnerLevel1": {"earnings": h4["annualEarnings"], "foodCost": h4["annualFoodCost"], "foodShare": q1(D(h4["annualFoodCost"]) / D(h4["annualEarnings"]) * 100),
                                            "foodPlusRentShare": q1((D(h4["annualFoodCost"]) + rent) / D(h4["annualEarnings"]) * 100)},
            "periods": {"earnings": "one year: 159.6 paid days (266 usable days less the 40% household share, RF-86) at the level wage", "rent": "one year", "grain": "one year: 365 rations per person"},
            "sameWorker": True, "householdBasisMatches": False,
            "note": "rent is for the family house (5 persons housed) while grain is for one person; both are annual"}


def build():
    return {"examples": examples(), "capAnalysis": cap_analysis(), "materials": materials(), "overlap": overlap(), "affordability": affordability(),
            "formulaUnchanged": "reference rent = min(cost rent, 25% of productive value); cost rent = (value x (1/life + 2%) + upkeep) x market state"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
