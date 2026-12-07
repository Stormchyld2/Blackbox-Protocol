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
    "grain":    {"kcalLb": 1500, "yieldLb": 900,  "hoursHand": 56,  "seed": D("0.10"), "process": D("0.05"), "storage": D("0.05"), "shares": (D("0.30"), D("0.20"), D("0.50")),
                 "harvestQuarter": 3, "src": "wheat about 1800: 56 man-hours and 15 bu (60 lb) per acre [USDA SB 346 Table 1]"},
    "potatoes": {"kcalLb": 350,  "yieldLb": 5980, "hoursHand": 190, "seed": D("0.15"), "process": D("0.00"), "storage": D("0.15"), "shares": (D("0.30"), D("0.30"), D("0.40")),
                 "harvestQuarter": 4, "src": "1910-14: 76 man-hours, 59.8 cwt per acre [USDA SB 346 Table 2]; hours x2.5 for hand power (ratio of 1800 to 1910 corn, 86/35.2)"},
    "beans":    {"kcalLb": 1550, "yieldLb": 712,  "hoursHand": 118, "seed": D("0.08"), "process": D("0.02"), "storage": D("0.03"), "shares": (D("0.30"), D("0.30"), D("0.40")),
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


def loss_total(crop):
    """Processing (threshing, winnowing, grinding, cleaning) and storage or spoilage losses as one combined fraction: 1 - (1-p)(1-s) is NOT used; the two
    are additive so the previously reviewed combined loss (grain 0.10, potatoes 0.15, beans 0.05) is unchanged."""
    c = CROPS[crop]
    return c["process"] + c["storage"]


def gross_rations_per_acre(crop, cond="normal"):
    c = CROPS[crop]
    return D(c["yieldLb"]) * D(c["kcalLb"]) / KCAL_PER_RATION * CONDITION[cond]


def net_rations_per_acre(crop, cond="normal"):
    c = CROPS[crop]
    return gross_rations_per_acre(crop, cond) * (1 - c["seed"]) * (1 - loss_total(crop))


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


def recovery():
    """After one poor year (409 rations unmet): how many normal years rebuild a store that covers a repeat poor year, and the effect of a repeat after one normal year."""
    rows = run_sequence("PNNNN")
    need_cover = D(rows[0]["shortfallRations"])
    yrs = next((i for i, r in enumerate(rows[1:], 1) if D(r["storeAfter"]) >= need_cover), None)
    one = run_sequence("PNP")
    return {"shortfallAfterPoorYear": rows[0]["shortfallRations"], "storeAfterOneNormalYear": rows[1]["storeAfter"], "normalYearsToCoverRepeatPoorYear": str(yrs),
            "repeatPoorAfterOneNormalYearShortfall": one[2]["shortfallRations"]}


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
    # 6 recovery: store model (shortfall is unmet need, not debt; the store loses CARRY_LOSS a year). See sequences() for the full set
    out["s6_recovery"] = recovery()
    cow_rations = D(DAIRY["lactationDays"]) * DAIRY["kcalPerDay"] / KCAL_PER_RATION
    forage_grain_equiv = DAIRY["forageAcres"] * net_rations_per_acre("grain")
    out["dairyAnimal"] = {"rationsPerYear": str(cow_rations.quantize(D("1"))), "forageAcres": str(DAIRY["forageAcres"]), "careDaysYear": str((DAIRY["careHoursPerDay"] * 365 / HOURS_PER_WORKDAY).quantize(D("1"))),
                          "grainRationsGivenUpForForage": str(forage_grain_equiv.quantize(D("1"))), "calorieNetPositive": cow_rations > forage_grain_equiv}
    out["methodLaborMultipliers"] = {k: str(v) for k, v in METHOD_LABOR.items()}
    out["conditions"] = {k: str(v) for k, v in CONDITION.items()}
    return out



CARRY_LOSS = D("0.10")  # ASSUMPTION: share of a stored surplus lost to spoilage, pests and spillage between harvests (beyond the first-year storage loss in CROPS)
SEQUENCES = {"NNNN": "normal x4", "NNPP": "two normal, two poor", "NPNP": "alternating", "PNNN": "poor then recovery", "PP": "two poor in a row",
             "NNNPP": "three normal then two poor", "FNNN": "total potato failure then recovery", "UUU": "three unfavorable"}
SEQ_COND = {"N": {}, "P": {k: "unfavorable" for k in CROPS}, "U": {k: "unfavorable" for k in CROPS}, "F": {"potatoes": "failure"}}


def run_sequence(code, people=4, workers=2, scale=D("1.2")):
    """Years of production with a store that cannot go negative. Unmet need is a recorded shortfall (rations), never debt; the store loses CARRY_LOSS each year."""
    a = acres_for(D(people) * 365 * scale)
    store = D(0)
    rows = []
    for ch in code:
        f = farm(people, workers, a["byCrop"], "human", SEQ_COND[ch])
        avail = store + f["production"]
        need = D(people) * 365
        short = max(D(0), need - avail)
        store = max(D(0), avail - need) * (1 - CARRY_LOSS)
        rows.append({"year": ch, "production": str(f["production"]), "shortfallRations": str(short.quantize(D("1"))), "storeAfter": str(store.quantize(D("1")))})
    return rows


def sequences():
    out = {}
    for code, desc in SEQUENCES.items():
        rows = run_sequence(code)
        out[code] = {"description": desc, "years": rows, "totalShortfallRations": str(sum(D(r["shortfallRations"]) for r in rows)),
                     "shortfallPersonDays": str(sum(D(r["shortfallRations"]) for r in rows)), "yearsWithShortfall": sum(1 for r in rows if D(r["shortfallRations"]) > 0)}
    return out


def gross_vs_usable():
    out = {}
    for k, c in CROPS.items():
        g = gross_rations_per_acre(k)
        after_seed = g * (1 - c["seed"])
        out[k] = {"grossRationsPerAcre": str(g.quantize(D("1"))), "seedRetained": str((g * c["seed"]).quantize(D("1"))), "processingLoss": str((after_seed * c["process"]).quantize(D("1"))),
                  "storageSpoilageLoss": str((after_seed * c["storage"]).quantize(D("1"))), "usableRationsPerAcre": str(net_rations_per_acre(k).quantize(D("1"))),
                  "usableShareOfGross": str((net_rations_per_acre(k) / g).quantize(D("0.01")))}
    return out


def _scenario_metrics():
    a, f = scenario(4, 2, D("1.2"))
    poor = farm(4, 2, a["byCrop"], "human", SEQ_COND["P"])
    rows = run_sequence("NNPP")
    return {"cultivatedAcres": str(a["cultivated"].quantize(D("0.01"))), "spareDaysYear": str(f["spareDaysYear"]), "poorYearBalance": str(poor["balance"]),
            "NNPPshortfall": str(sum(D(r["shortfallRations"]) for r in rows).quantize(D("1")))}


def sensitivity():
    """Each parameter is moved low and high with all others at baseline; household of four, 20% margin."""
    global KCAL_PER_RATION, FALLOW, HOUSEHOLD_SHARE, MAINTENANCE_DAYS, CARRY_LOSS
    base = _scenario_metrics()
    out = {"baseline": base}
    def with_(name, lo, hi, get, setv):
        old = get()
        res = {}
        for tag, v in (("low", lo), ("high", hi)):
            setv(v)
            res[tag] = {"value": str(v), **_scenario_metrics()}
        setv(old)
        out[name] = res
    def setg(n):
        def f(v):
            globals()[n] = v
        return f
    with_("rationKcal", 1800, 2400, lambda: KCAL_PER_RATION, setg("KCAL_PER_RATION"))
    with_("fallowFactor", D("1.25"), D("2.0"), lambda: FALLOW, setg("FALLOW"))
    with_("householdShare", D("0.30"), D("0.50"), lambda: HOUSEHOLD_SHARE, setg("HOUSEHOLD_SHARE"))
    with_("carryLoss", D("0.05"), D("0.20"), lambda: CARRY_LOSS, setg("CARRY_LOSS"))
    old = CONDITION["unfavorable"]
    for tag, v in (("low", D("0.45")), ("high", D("0.75"))):
        CONDITION["unfavorable"] = v
        out.setdefault("unfavorableMultiplier", {})[tag] = {"value": str(v), **_scenario_metrics()}
    CONDITION["unfavorable"] = old
    oldy = CROPS["grain"]["yieldLb"]
    for tag, v in (("low", int(oldy * 0.8)), ("high", int(oldy * 1.2))):
        CROPS["grain"]["yieldLb"] = v
        out.setdefault("grainYieldLb", {})[tag] = {"value": str(v), **_scenario_metrics()}
    CROPS["grain"]["yieldLb"] = oldy
    oldl = {k: (c["process"], c["storage"]) for k, c in CROPS.items()}
    for tag, m in (("low", D("0.5")), ("high", D("1.5"))):
        for k, (p_, s_) in oldl.items():
            CROPS[k]["process"], CROPS[k]["storage"] = p_ * m, s_ * m
        out.setdefault("lossMultiplier", {})[tag] = {"value": str(m), **_scenario_metrics()}
    for k, (p_, s_) in oldl.items():
        CROPS[k]["process"], CROPS[k]["storage"] = p_, s_
    return out


def full():
    return {"summary": summary(), "grossVsUsable": gross_vs_usable(), "sequences": sequences(), "sensitivity": sensitivity(), "carryLoss": str(CARRY_LOSS)}


if __name__ == "__main__":
    print(json.dumps(full() if "--full" in sys.argv else summary(), indent=1))
