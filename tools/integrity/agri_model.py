#!/usr/bin/env python3
"""Reference model for F20A (PROPOSED agricultural production procedure), revision 2 (2026-12-07).

Replaces the first abstract model (rejected by the creator: a two-worker household of four consumed 364 of 365 labor days). Parameters come
from cited historical labor and yield data for human-powered farming where the sources give them, and from stated planning assumptions where
they do not; every parameter is tagged SOURCE or ASSUMPTION so the creator can approve or change each one. It checks structural and
mechanical consistency of six scenarios; it does not prove balance, fun or historical accuracy of any Dead Zone settlement.
Usage: python3 -I tools/integrity/agri_model.py [--summary | --tables]
"""
import json, math, sys
from decimal import Decimal as D

KCAL_PER_RATION = 2000  # ASSUMPTION: one ration unit (F20: one person-day of food) = 2,000 kcal
# crop: kcal per lb (ASSUMPTION: typical USDA FoodData values), gross yield lb per acre, hand-powered man-hours per acre,
# seed fraction kept back for next planting, storage and handling loss, and the labor shares by activity
CROPS = {
    "grain":    {"kcalLb": 1500, "yieldLb": 900,  "hoursHand": 56,  "seed": D("0.10"), "loss": D("0.10"), "shares": (D("0.30"), D("0.20"), D("0.50")),
                 "harvestQuarter": 3, "src": "wheat about 1800: 56 man-hours and 15 bu (60 lb) per acre [USDA SB 346 Table 1]"},
    "potatoes": {"kcalLb": 350,  "yieldLb": 5980, "hoursHand": 190, "seed": D("0.15"), "loss": D("0.15"), "shares": (D("0.30"), D("0.30"), D("0.40")),
                 "harvestQuarter": 4, "src": "1910-14: 76 man-hours, 59.8 cwt per acre [USDA SB 346 Table 2]; hours x2.5 for hand power (ratio of 1800 to 1910 corn, 86/35.2)"},
    "beans":    {"kcalLb": 1550, "yieldLb": 712,  "hoursHand": 118, "seed": D("0.08"), "loss": D("0.05"), "shares": (D("0.30"), D("0.30"), D("0.40")),
                 "harvestQuarter": 4, "src": "1910-14: 47.2 man-hours, 712 lb per acre [USDA SB 346 Table 2]; hours x2.5 for hand power"},
}
MIX = {"grain": D("0.60"), "potatoes": D("0.20"), "beans": D("0.20")}  # ASSUMPTION: share of rations from each crop in the balanced diet
METHOD_LABOR = {"human": D("1.00"), "animal": D("0.65"), "machine": D("0.33")}  # human: 1800; animal: wheat 35/56 about 1840; machine: wheat 18.2/56 (1910-14). SOURCE: USDA SB 346
CONDITION = {"favorable": D("1.25"), "normal": D("1.00"), "unfavorable": D("0.60"), "failure": D("0.20")}  # ASSUMPTION
FALLOW = D("1.5")  # ASSUMPTION: holding acres per cultivated acre (three-field rotation: one field in two... fallow share)
HOURS_PER_WORKDAY = 8
USABLE_FRACTION = D(6) / 7 * D("0.85")  # ASSUMPTION: six working days in seven, 15% lost to weather, illness and travel
HOUSEHOLD_SHARE = D("0.40")  # ASSUMPTION: share of usable days spent on cooking, water, fuel, childcare and repair (not field work)
MAINTENANCE_DAYS = D(60)  # ASSUMPTION: worker-days per household per year for building, tool and fence repair, firewood beyond daily needs, trade trips
ANIMAL_CARE_DAYS_PER_DAY = D("0.25")  # ASSUMPTION: worker-days per day for one draft animal's care when animal-assisted
DAIRY = {"forageAcres": D(2), "careHoursPerDay": D("1.5"), "lactationDays": 300, "kcalPerDay": 5200}  # ASSUMPTION
DAYS_PER_QUARTER = 91
QUARTER_FIELD = {1: D(0), 2: D(1), 3: D(1), 4: D(1)}  # no field work in the winter quarter


def net_rations_per_acre(crop, cond="normal"):
    c = CROPS[crop]
    gross = D(c["yieldLb"]) * D(c["kcalLb"]) / KCAL_PER_RATION * CONDITION[cond]
    return gross * (1 - c["seed"]) * (1 - c["loss"])


def field_days_per_acre(crop, method="human"):
    return D(CROPS[crop]["hoursHand"]) * METHOD_LABOR[method] / HOURS_PER_WORKDAY


def acres_for(rations, cond="normal", fallow=True):
    cultivated = {k: rations * MIX[k] / net_rations_per_acre(k, cond) for k in MIX}
    tot = sum(cultivated.values())
    return {"cultivated": tot, "holding": tot * (FALLOW if fallow else 1), "byCrop": cultivated}


def labor_by_quarter(cultivated_by_crop, method="human"):
    q = {1: D(0), 2: D(0), 3: D(0), 4: D(0)}
    for crop, acres in cultivated_by_crop.items():
        days = field_days_per_acre(crop, method) * acres
        plant, tend, harv = CROPS[crop]["shares"]
        q[2] += days * plant + days * tend / 2
        q[3] += days * tend / 2
        q[CROPS[crop]["harvestQuarter"]] += days * harv
    return q


def annual_usable_days():
    return D(365) * USABLE_FRACTION


def quarter_field_days_per_worker():
    return D(DAYS_PER_QUARTER) * USABLE_FRACTION * (1 - HOUSEHOLD_SHARE)


ACRES_PER_DRAFT_ANIMAL = D(8)  # ASSUMPTION: cultivated acres one working draft animal can serve


def farm(people, workers, acres_by_crop, method="human", cond=None, carryover=D(0), households=1):
    """One growing year. cond maps crop to a condition (default normal). Returns production, balance, peak-quarter labor and spare labor."""
    cond = cond or {}
    prod = sum(net_rations_per_acre(c, cond.get(c, "normal")) * a for c, a in acres_by_crop.items())
    need = D(people) * 365
    q = labor_by_quarter(acres_by_crop, method)
    cap = quarter_field_days_per_worker() * workers
    productive = annual_usable_days() * workers * (1 - HOUSEHOLD_SHARE)
    field_total = sum(q.values())
    animals = math.ceil(sum(acres_by_crop.values()) / ACRES_PER_DRAFT_ANIMAL) if method == "animal" else 0
    obligations = MAINTENANCE_DAYS * households + ANIMAL_CARE_DAYS_PER_DAY * 365 * animals
    return {"production": prod.quantize(D("1")), "need": need, "balance": (prod + carryover - need).quantize(D("1")), "peakQuarterDays": max(q.values()).quantize(D("0.1")),
            "peakQuarterCapacity": cap.quantize(D("0.1")), "peakFits": max(q.values()) <= cap, "fieldDaysYear": field_total.quantize(D("0.1")),
            "productiveDaysYear": productive.quantize(D("1")), "obligationsDaysYear": obligations.quantize(D("1")), "spareDaysYear": (productive - field_total - obligations).quantize(D("1")),
            "draftAnimals": animals, "fieldShareOfProductive": (field_total / productive).quantize(D("0.01"))}


def scenario(people, workers, scale=D("1.0"), method="human", cond=None, carryover=D(0), households=1):
    need = D(people) * 365 * scale
    a = acres_for(need)
    return a, farm(people, workers, a["byCrop"], method, cond, carryover, households)


def summary():
    out = {"rationKcal": KCAL_PER_RATION, "usableDaysPerWorkerYear": str(annual_usable_days().quantize(D("1"))), "productiveDaysPerWorkerYear": str((annual_usable_days() * (1 - HOUSEHOLD_SHARE)).quantize(D("1"))),
           "fieldDaysPerWorkerQuarter": str(quarter_field_days_per_worker().quantize(D("0.1"))),
           "netRationsPerAcre": {k: str(net_rations_per_acre(k).quantize(D("1"))) for k in CROPS}, "fieldDaysPerAcreHuman": {k: str(field_days_per_acre(k).quantize(D("0.1"))) for k in CROPS}}
    # 1 individual subsistence farmer
    a, f = scenario(1, 1)
    out["s1_individual"] = {"cultivatedAcres": str(a["cultivated"].quantize(D("0.01"))), "holdingAcres": str(a["holding"].quantize(D("0.01"))), **{k: str(v) for k, v in f.items()}}
    # 2 two-worker household of four (with a 20% margin so a normal year builds a small store)
    a, f = scenario(4, 2, D("1.2"))
    out["s2_household4"] = {"cultivatedAcres": str(a["cultivated"].quantize(D("0.01"))), "holdingAcres": str(a["holding"].quantize(D("0.01"))), **{k: str(v) for k, v in f.items()}}
    # 3 small cooperative: 5 households, 20 people, 10 workers, human-powered, shared draft animals optional
    a, f = scenario(20, 10, D("1.2"), "animal", households=5)
    out["s3_cooperative"] = {"cultivatedAcres": str(a["cultivated"].quantize(D("0.01"))), **{k: str(v) for k, v in f.items()}}
    # 4 commercial settlement farm: 12 workers feed 30 people and sell surplus; animal-assisted, 3x the subsistence area
    area = acres_for(D(30) * 365 * D("3"), fallow=False)
    f4 = farm(30, 12, area["byCrop"], "animal", households=6)
    out["s4_commercial"] = {"cultivatedAcres": str(area["cultivated"].quantize(D("0.1"))), "marketableSurplusRations": str(f4["balance"]), **{k: str(v) for k, v in f4.items()}}
    # 5 poor harvest: household of 4 on its 1.2 margin, all crops unfavorable; and partial failure: potatoes fail only
    a2, _ = scenario(4, 2, D("1.2"))
    poor = farm(4, 2, a2["byCrop"], "human", {k: "unfavorable" for k in CROPS})
    part = farm(4, 2, a2["byCrop"], "human", {"potatoes": "failure"})
    out["s5_poor"] = {"allUnfavorableBalance": str(poor["balance"]), "potatoFailureBalance": str(part["balance"])}
    # 6 recovery: starts a year with no store after the all-unfavorable year; years of normal harvest to rebuild one year of need
    deficit = -poor["balance"]
    normal = farm(4, 2, a2["byCrop"], "human")
    surplus = normal["balance"]
    out["s6_recovery"] = {"deficitAfterPoorYear": str(deficit), "normalYearSurplus": str(surplus), "yearsToCoverDeficitFromSurplus": str((deficit / surplus).quantize(D("0.1"))),
                          "carryoverBuffersNextPoorYear": str(farm(4, 2, a2["byCrop"], "human", {k: "unfavorable" for k in CROPS}, carryover=normal["balance"])["balance"])}
    cow_rations = D(DAIRY["lactationDays"]) * DAIRY["kcalPerDay"] / KCAL_PER_RATION
    forage_grain_equiv = DAIRY["forageAcres"] * net_rations_per_acre("grain")
    out["dairyAnimal"] = {"rationsPerYear": str(cow_rations.quantize(D("1"))), "forageAcres": str(DAIRY["forageAcres"]), "careDaysYear": str((DAIRY["careHoursPerDay"] * 365 / HOURS_PER_WORKDAY).quantize(D("1"))),
                          "grainRationsGivenUpForForage": str(forage_grain_equiv.quantize(D("1"))), "calorieNetPositive": cow_rations > forage_grain_equiv}
    out["methodLaborMultipliers"] = {k: str(v) for k, v in METHOD_LABOR.items()}
    out["conditions"] = {k: str(v) for k, v in CONDITION.items()}
    return out


if __name__ == "__main__":
    print(json.dumps(summary(), indent=1))
