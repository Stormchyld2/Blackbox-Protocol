#!/usr/bin/env python3
"""F20A reconciliation (2026-12-07, author decisions): livestock procedure, F20 deprivation link and explicit unit conversions.
Parameters tagged SOURCE (cited) or ASSUMPTION (adjustable reference default). The 2,000 kcal ration is for production modeling only; ordinary play
tracks abstract rations, never calories. Conversions use the approved D13 framework (BVU = catalogue points / K, K = 4) and never a dollar price.
Usage: python3 -I tools/integrity/agri_reconcile.py
"""
import json, math, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import agri_model as AM
import animal_water as AW  # RF-104: one authoritative daily water table shared with F19A
ROOT = Path(__file__).resolve().parents[2]
K = D(4)  # approved D13 scale constant
QUARTERS = (1, 2, 3, 4)
# Per animal (hen: per hen) per year. SOURCE: USU Extension small-farm forage page (hay and AUM), Univ. of Delaware backyard layer fact sheet (feed, eggs). Rest ASSUMPTION.
LIVESTOCK = {
    "draft animal":  {"forageAcres": D(1), "careHoursPerDay": D(2), "waterUnitsPerDay": AW.quarts_per_day("draft animal"), "mortality": D("0.02"), "birthsPerFemale": D("0.5"), "weanSurvival": D("0.85"), "foodKcalYear": 0, "quarterShare": None,
                      "src": "forage: USU Extension, horse up to 1 head per fertile non-irrigated acre, hay 0.5 ton a month; care 2 h/day is ASSUMPTION (0.25 worker-day)"},
    "dairy cow":     {"forageAcres": D(2), "careHoursPerDay": D("1.5"), "waterUnitsPerDay": AW.quarts_per_day("dairy cow"), "mortality": D("0.03"), "birthsPerFemale": D(1), "weanSurvival": D("0.85"), "foodKcalYear": 300 * 5200,
                      "quarterShare": (D("0.15"), D("0.35"), D("0.30"), D("0.20")), "src": "forage: USU Extension cattle 1 head per acre only on fertile land, hay 0.4 ton a month; 2 acres is the reference default; milk 5,200 kcal x 300 days ASSUMPTION"},
    "goat":          {"forageAcres": D("0.2"), "careHoursPerDay": D("0.5"), "waterUnitsPerDay": AW.quarts_per_day("goat"), "mortality": D("0.05"), "birthsPerFemale": D("1.5"), "weanSurvival": D("0.80"), "foodKcalYear": 250 * 1500,
                      "quarterShare": (D("0.20"), D("0.35"), D("0.30"), D("0.15")), "src": "forage: USU Extension goats 5 to 10 head per acre on fertile non-irrigated land, hay 0.1 ton a month; milk 1,500 kcal x 250 days ASSUMPTION"},
    "sheep":         {"forageAcres": D("0.2"), "careHoursPerDay": D("0.25"), "waterUnitsPerDay": AW.quarts_per_day("sheep"), "mortality": D("0.05"), "birthsPerFemale": D("1.2"), "weanSurvival": D("0.85"), "foodKcalYear": 50000,
                      "quarterShare": (D("0"), D("0.20"), D("0.30"), D("0.50")), "src": "forage: USU Extension sheep 5 to 10 head per acre, hay 0.1 ton a month; about one 50,000 kcal lamb per ewe-year is ASSUMPTION; wool has no value here (open)"},
    "laying hen":    {"forageAcres": D(0), "careHoursPerDay": D("0.04"), "waterUnitsPerDay": AW.quarts_per_day("laying hen"), "mortality": D("0.20"), "birthsPerFemale": D(0), "weanSurvival": D(0), "foodKcalYear": 209 * 70,
                      "quarterShare": (D("0.15"), D("0.30"), D("0.30"), D("0.25")), "feedLbYear": D(80), "src": "SOURCE Univ. of Delaware: about 209 eggs and 78 to 83 lb of feed per hen-year, 4.5 lb feed per dozen; 70 kcal per egg ASSUMPTION"},
}
FRESH_SPOILAGE = D("0.10")   # ASSUMPTION: share of fresh milk, eggs and meat lost before use unless preserved
FED_THRESHOLD = D("0.5")     # ASSUMPTION: below half feed no reproduction and doubled mortality
FOOD_COUNTERS = {"deprived": 4, "severelyDeprived": 7, "critical": 21}  # DESIGN-NOTES 7.3 food counters
RECOVER_PER_FULL_DAY = D("0.25")


def per_animal(name):
    s = LIVESTOCK[name]
    gross = D(s["foodKcalYear"]) / AM.KCAL_PER_RATION
    usable = gross * (1 - FRESH_SPOILAGE) * (1 - s["mortality"] / 2)
    forage_given_up = s["forageAcres"] * AM.net_rations_per_acre("grain")
    feed_rations = D(s.get("feedLbYear", 0)) * D(AM.CROPS["grain"]["kcalLb"]) / AM.KCAL_PER_RATION
    care_days = s["careHoursPerDay"] * 365 / AM.HOURS_PER_WORKDAY
    return {"grossRationsYear": str(gross.quantize(D("1"))), "usableRationsYear": str(usable.quantize(D("1"))), "forageAcres": str(s["forageAcres"]), "grainRationsGivenUpIfForageWereGrain": str(forage_given_up.quantize(D("1"))),
            "grainFeedRations": str(feed_rations.quantize(D("1"))), "careWorkerDaysYear": str(care_days.quantize(D("1"))), "waterUnitsYear": str(s["waterUnitsPerDay"] * 365),
            "calorieNetPositive": usable > forage_given_up + feed_rations, "mortality": str(s["mortality"]), "weanedOffspringPerFemaleYear": str((s["birthsPerFemale"] * s["weanSurvival"]).quantize(D("0.01"))),
            "quarterShare": None if s["quarterShare"] is None else [str(q) for q in s["quarterShare"]]}


FULL_FED_FROM = D("0.75")    # written rule (F20A 6): fed at least three quarters, full output
PARTIAL_OUTPUT = D("0.75")   # written rule: between half and three quarters, output 75%
UNDERFED_OUTPUT = D("0.40")  # written rule: below half, output 40%


def fed_effects(fed_fraction):
    """Usable output, reproduction and mortality when feed or water meets only part of need. Follows the written step rule exactly:
    at least three quarters fed: full output; from one half up to three quarters: 75%; below one half: 40%, no births that year, mortality doubled."""
    f = D(fed_fraction)
    out = D(1) if f >= FULL_FED_FROM else (PARTIAL_OUTPUT if f >= FED_THRESHOLD else UNDERFED_OUTPUT)
    return {"fedFraction": str(f), "outputFactor": str(out.quantize(D("0.01"))), "reproduction": "none this year" if f < FED_THRESHOLD else "normal", "mortalityFactor": "x2" if f < FED_THRESHOLD else "x1"}


def hen_imbalance():
    """Energy the hen eats against the energy she returns (both from the F20A tables; no new number)."""
    a = per_animal("laying hen")
    feed, usable = D(a["grainFeedRations"]), D(a["usableRationsYear"])
    return {"feedRationsYear": str(feed), "usableRationsYear": str(usable), "netRationsYear": str(usable - feed), "feedToOutputRatio": str((feed / usable).quantize(D("0.1"))), "calorieNetPositive": a["calorieNetPositive"]}


def draft_forage(cultivated_acres):
    """Draft animals needed (one per ACRES_PER_DRAFT_ANIMAL cultivated acres) and the forage they require (LIVESTOCK forage acres each)."""
    animals = math.ceil(D(cultivated_acres) / AM.ACRES_PER_DRAFT_ANIMAL)
    forage = animals * LIVESTOCK["draft animal"]["forageAcres"]
    return {"cultivatedAcres": str(D(cultivated_acres).quantize(D("0.01"))), "draftAnimals": animals, "forageAcres": str(forage), "totalAcres": str((D(cultivated_acres) + forage).quantize(D("0.01"))),
            "cultivatedShareOfTotal": str((D(cultivated_acres) / (D(cultivated_acres) + forage)).quantize(D("0.001")))}


def herd(species, females, years):
    """Female herd without sales or culls: next = females x (1 - mortality) + females x births x 0.5 (female share) x weaning survival. Capped by forage in the doc, not here."""
    s = LIVESTOCK[species]
    f, out = D(females), []
    for _ in range(years):
        f = f * (1 - s["mortality"]) + f * s["birthsPerFemale"] * D("0.5") * s["weanSurvival"]
        out.append(str(f.quantize(D("0.01"))))
    return out


def deprivation(missing_fraction):
    """Days of shortage at a steady missing fraction of the daily food ration before each F20 food counter threshold (counter adds the missing fraction a day)."""
    m = D(missing_fraction)
    return {k: str(math.ceil(D(v) / m)) for k, v in FOOD_COUNTERS.items()} | {"fullDaysToClearCriticalCounter": str(math.ceil(D(FOOD_COUNTERS["critical"]) / RECOVER_PER_FULL_DAY))}


def shortage_link():
    household = AM.summary()["s2_household4"]
    unmet = D(AM.run_sequence("P")[0]["shortfallRations"])
    need = D(4) * 365
    frac = unmet / need
    return {"unmetRationsPoorYear": str(unmet), "needRations": str(need), "averageMissingFraction": str(frac.quantize(D("0.01"))), "ifSpreadEvenly": deprivation(frac.quantize(D("0.01"))),
            "note": "an even spread makes the household critically deprived within 75 days, so a poor-year shortfall is met by rationing choices, trade, foraging, preservation and recovery under F20, never by a new hunger system"}


def catalogue():
    d = json.loads((ROOT / "data/dead-zone/DEAD-ZONE-CATALOGUE.json").read_text())
    return {o["id"]: o for o in d["localItems"]}


KCAL_BASIS = {  # catalogue id -> (kcal per sale unit, basis)   per lb values reuse the F20A crop table (ASSUMPTION densities)
    "DZ-LOCAL-066": (D(AM.CROPS["grain"]["kcalLb"]), "cereal grain, kcal per lb as the F20A grain row"),
    "DZ-LOCAL-162": (D(AM.CROPS["grain"]["kcalLb"]), "wheat grain, as grain"),
    "DZ-LOCAL-033": (D(AM.CROPS["grain"]["kcalLb"]), "cornmeal, as grain"),
    "DZ-LOCAL-058": (D(AM.CROPS["grain"]["kcalLb"]), "flour, as grain"),
    "DZ-LOCAL-099": (D(AM.CROPS["grain"]["kcalLb"]), "oats, as grain"),
    "DZ-LOCAL-109": (D(AM.CROPS["potatoes"]["kcalLb"]), "potatoes, as the F20A potato row"),
    "DZ-LOCAL-037": (D(AM.CROPS["beans"]["kcalLb"]), "dried beans, as the F20A beans row"),
    "DZ-LOCAL-043": (D(AM.CROPS["beans"]["kcalLb"]), "dried peas, as beans"),
    "DZ-LOCAL-046": (D(70) * 12, "eggs, 70 kcal each (ASSUMPTION), per dozen"),
}


def conversions():
    cat = catalogue()
    rows = {}
    for cid, (kcal, basis) in KCAL_BASIS.items():
        o = cat[cid]
        pts = D(o["pricing"]["basePoints"])
        bvu = pts / K
        rations = kcal / AM.KCAL_PER_RATION
        rows[o["name"]] = {"id": cid, "saleUnit": o["pricing"]["saleUnit"], "basePoints": int(pts), "referenceBVUPerUnit": str(bvu.quantize(D("0.01"))), "kcalPerUnit": str(kcal), "rationEquivalentsPerUnit": str(rations.quantize(D("0.001"))),
                           "unitsPerRation": str((1 / rations).quantize(D("0.01"))), "bvuPerRationEquivalent": str((bvu / rations).quantize(D("0.01"))), "basis": basis, "completeRation": bool(rations >= 1)}
    return rows


def unconverted():
    cat = catalogue()
    return sorted(o["name"] for o in cat.values() if (o.get("pricing") or {}).get("category") == "food" and o["id"] not in KCAL_BASIS and not any(t in o["name"].lower() for t in ("seed", "cheesecloth", "fishing", "float", "net", "hook", "seed sack", "seed tray")))


STANDARD_SUPPLIED_FROM = D("0.5")   # DESIGN-NOTES 4.2C approved 2026-11-30: half a ration or more counts as supplied (Standard whole-day lookup)
STANDARD_CLEAR_DAYS = 4             # every 4 consecutive supplied days remove 1 counted day


def food_counter(daily_supply, mode):
    """Food shortage counter for a character, day by day. daily_supply: fractions of a day's food ration actually eaten (0 to 1).
    Standard: whole-day lookup (a day below half a ration is one counted day; 4 consecutive supplied days remove 1).
    Advanced and Simulation: add the missing fraction; a fully supplied day removes 0.25 (minimum 0); partial intake removes nothing.
    Returns the final counter, the day each food threshold (4, 7, 21) was first reached (or None), and the peak."""
    c = D(0)
    streak = 0
    reached = {k: None for k in FOOD_COUNTERS}
    peak = D(0)
    for day, raw in enumerate(daily_supply, 1):
        sup = min(D(1), max(D(0), D(raw)))
        if mode == "standard":
            if sup < STANDARD_SUPPLIED_FROM:
                c += 1
                streak = 0
            else:
                streak += 1
                if streak == STANDARD_CLEAR_DAYS:
                    c = max(D(0), c - 1)
                    streak = 0
        else:
            if sup < 1:
                c += 1 - sup
            else:
                c = max(D(0), c - RECOVER_PER_FULL_DAY)
        peak = max(peak, c)
        for k, v in FOOD_COUNTERS.items():
            if reached[k] is None and c >= v:
                reached[k] = day
    plain = lambda v: format(v.normalize(), "f") if v else "0"
    return {"finalCounter": plain(c), "peakCounter": plain(peak), "dayReached": reached}


def household_year(opening_store, production, acquired, need, carry_loss=None):
    """One-year ledger. Food is consumed from what exists; the shortage is need not met, never negative stock, never debt."""
    loss = AM.CARRY_LOSS if carry_loss is None else D(carry_loss)
    opening_store, production, acquired, need = D(opening_store), D(production), D(acquired), D(need)
    available = opening_store + production + acquired
    consumed = min(need, available)
    unmet = need - consumed
    closing = (available - consumed) * (1 - loss)
    return {"available": str(available), "consumed": str(consumed), "unmet": str(unmet), "closingStore": format(closing.normalize(), "f") if closing else "0",
            "invariants": {"storeNeverNegative": closing >= 0, "consumedNeverMoreThanAvailable": consumed <= available, "consumedNeverMoreThanNeed": consumed <= need,
                           "unmetNeverNegative": unmet >= 0, "noFoodCreated": closing <= available - consumed, "shortageIsNotDebt": True}}


def shortage_scenarios():
    need = D(4) * 365
    poor = D(AM.run_sequence("P")[0]["production"])
    even = D(1) - (D(AM.run_sequence("P")[0]["shortfallRations"]) / need).quantize(D("0.01"))   # 0.72 of a ration a day
    sc = {}
    for name, supply in (("fullRation", [1] * 365), ("partialDaily0.60For30Days", [D("0.6")] * 30), ("evenShortage0.72For365Days", [even] * 365), ("belowHalfEveryDay0.40For30Days", [D("0.4")] * 30)):
        sc[name] = {"standard": food_counter(supply, "standard"), "advanced": food_counter(supply, "advanced")}
    sc["eightUnsuppliedDaysThen32FullDays"] = {"standard": food_counter([D(0)] * 8 + [D(1)] * 32, "standard"), "advanced": food_counter([D(0)] * 8 + [D(1)] * 32, "advanced")}
    sc["eightUnsuppliedDaysThen16FullDays"] = {"standard": food_counter([D(0)] * 8 + [D(1)] * 16, "standard"), "advanced": food_counter([D(0)] * 8 + [D(1)] * 16, "advanced")}
    sc["criticalThen84FullDays"] = {"advanced": food_counter([even] * 75 + [D(1)] * 84, "advanced")}
    seq = AM.run_sequence("PP")
    sc["consecutivePoorYears"] = {"years": seq, "unmetEachYear": [r["shortfallRations"] for r in seq], "eachYearIsSeparate": "no repayment: the second year's shortfall is not increased by the first",
                                  "evenSpreadAllYear": {"standard": food_counter([even] * 365, "standard"), "advanced": food_counter([even] * 365, "advanced")}}
    sc["reservesBridgePoorYear"] = household_year(800, poor, 0, need)
    sc["legitimateAcquisitionBridgePoorYear"] = household_year(0, poor, need - poor, need)
    sc["zeroStock"] = household_year(0, 0, 0, need)
    sc["zeroStockPartialAcquisition"] = household_year(0, 0, 500, need)
    sc["surplusYear"] = household_year(0, 1752, 0, need)
    return sc


def build():
    return {"livestock": {k: per_animal(k) for k in LIVESTOCK}, "fedEffects": {"full": fed_effects(1), "threeQuarters": fed_effects("0.75"), "justBelowThreeQuarters": fed_effects("0.74"), "half": fed_effects("0.5"), "justBelowHalf": fed_effects("0.49"), "belowHalf": fed_effects("0.4")},
            "henImbalance": hen_imbalance(), "draftForage": {"cooperativeFarm": draft_forage(AM.scenario(20, 10, D("1.2"), "animal", households=5)[0]["cultivated"]), "eightAcres": draft_forage(8), "nineAcres": draft_forage(9)},
            "herdGoat": herd("goat", 10, 3), "herdCow": herd("dairy cow", 2, 3), "deprivationSteady": {"0.10": deprivation("0.10"), "0.25": deprivation("0.25"), "0.50": deprivation("0.50")},
            "shortageLink": shortage_link(), "shortageScenarios": shortage_scenarios(), "conversions": conversions(), "unconvertedFoodItems": unconverted(), "anchor": "1 BVU = reference value of a standard adult daily food ration (approved); K = 4"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
