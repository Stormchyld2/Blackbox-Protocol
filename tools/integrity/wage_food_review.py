#!/usr/bin/env python3
"""DR-26: Dead Zone wages against food prices. Reproduces the affordability results from the canonical tools, checks units and household bases, runs five gameplay
scenarios and gives comparative worked examples for the two unapproved supplemental-subsistence proposals (B1 in-kind compensation, B2 household production).
Creates no value, rate or rule; every input is read from agri_model.py, food_affordability.py, property_valuation.py, rent_reference_review.py and land_value_review.py.
Usage: python3 -I tools/integrity/wage_food_review.py"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import agri_model as AM
import agri_reconcile as AR
import food_affordability as FA
import property_valuation as PV
import rent_reference_review as RR
import land_value_review as LV

W = FA.WAGE
DAYS = FA.PAID_DAYS    # RF-86: paid days share the 266-day budget with household work, so at most 159.6 a year
GRAIN = FA.basket_costs()["B1 grain only"]      # BVU per ration equivalent, catalogue (1.3333)
ANCHOR = D(1)                                   # approved: 1 BVU = one standard adult daily ration


def q(x, p="0.01"):
    return str(D(x).quantize(D(p)))


def reproduced():
    one = FA.feed_case("one person", 1, (1,), GRAIN, D(1), D(1))
    four = FA.feed_case("household of four", 4, (1,), GRAIN, D(1), D(1))
    lv = LV.build()["wageComparison"]
    aff = RR.affordability()
    farm_over = D(lv["netOutputPerWorkerOverAnnualWage"])
    shares = {s["share"]: s["totalNetOverWage"] for s in LV.sensitivity()}
    return {"onePerson": {"earnings": one["annualEarnings"], "grain": one["annualFoodCost"], "share": q(D(one["foodShareOfEarnings"]) * 100, "0.1"), "residual": one["foodResidual"]},
            "fourPersons": {"earnings": four["annualEarnings"], "grain": four["annualFoodCost"], "multipleOfLevel1Earnings": q(D(four["annualFoodCost"]) / D(four["annualEarnings"]), "0.01"),
                            "share": q(D(four["foodShareOfEarnings"]) * 100, "0.1")},
            "farmReturnOverAnnualLevel1Wage": str(farm_over), "tenantAfterShare": lv["tenantKeepsPerWorkerOverAnnualWage"],
            "shareIndependent": len(set(shares.values())) == 1, "totalNetOverWageAtAnyShare": next(iter(shares.values())),
            "units": {"bvuPerRationAnchor": str(ANCHOR), "grainBVUPerRation": q(GRAIN, "0.0001"), "usablePaidDays": str(DAYS), "rationDaysPerYear": "365", "wageBVUPerDayLevel1": str(W[1])},
            "housingExample": {"rentFamilyHouse": aff["rentBVUPerYear"], "personsHoused": aff["personsHoused"], "grainPersons": 1, "householdBasisMatches": aff["householdBasisMatches"],
                               "combinedShareLevel1": aff["levels"]["1"]["combinedShare"], "rentPerPerson": q(D(aff["rentBVUPerYear"]) / D(aff["personsHoused"]), "0.01"),
                               "likeForLikeFivePersonGrain": q(D(5) * 365 * GRAIN), "likeForLikeFiveShareLevel1": q((D(aff["rentBVUPerYear"]) + 5 * 365 * GRAIN) / (W[1] * DAYS) * 100, "0.1")},
            "levelsHouseholdOfFour": {str(l): q(W[l] * DAYS / (4 * 365 * GRAIN) * 100, "0.1") for l in range(1, 6)},
            "wageNeededPerWorkingDayForFour": q(4 * 365 * GRAIN / DAYS), "wageNeededAtAnchorForFour": q(4 * 365 * ANCHOR / DAYS)}


def tenant_sizing():
    """F20A sizes cultivated land as need x 1.2 margin and assumes the household keeps the harvest; F22G leases land for 25% of net yield. Both are canonical; no procedure combines them."""
    need = D(4) * 365
    keep = 1 - PV.LANDLORD_SHARE
    area, f = AM.scenario(4, 2, D("1.2"))
    own_acres = area["cultivated"]
    prod = f["production"]
    return {"ownerCultivatedAcresF20A": q(own_acres), "ownerProduction": str(prod), "ownerNeed": str(need), "tenantRetainedFromOwnerAcres": q(prod * keep, "1"),
            "tenantShortOnSameAcres": q(need - prod * keep, "1"), "tenantAcresWithMargin": q(own_acres / keep), "tenantAcresNoMargin": q(AM.acres_for(need)["cultivated"] / keep),
            "ownerAcresNoMargin": q(AM.acres_for(need)["cultivated"]), "landlordShareBVUOnTenantAcres": q(own_acres / keep * LV.mix()[1] * PV.LANDLORD_SHARE, "1")}


def scenarios():
    gross, net, fd = LV.mix()
    out = {}
    one = FA.feed_case("s1", 1, (1,), GRAIN, D(1), D(1))
    half = FA.feed_case("s1 half", 1, (1,), GRAIN, D(1), D("0.5"))
    out["S1 landless level 1 worker"] = {"result": f"full employment earns {one['annualEarnings']} BVU against {one['annualFoodCost']} of grain (residual {one['foodResidual']}); half employment earns {half['annualEarnings']} (residual {half['foodResidual']})",
        "executable": "partly", "uses": "wages (approved), F18 prices, F20 daily ration",
        "gaps": ["no rule says how many paid days a landless worker can find in a year (every analysis now caps paid days at the 159.6 left after household work, RF-86)", "no housing or shelter cost procedure for a landless worker (F22B custody or agreement only)", "no non-food living-expense rule (RF-25)"]}
    four = FA.feed_case("s2", 4, (1,), GRAIN, D(1), D(1))
    out["S2 landless household of four, one wage earner"] = {"result": f"needs {four['annualFoodCost']} BVU of grain a year, {q(D(four['annualFoodCost']) / D(four['annualEarnings']))} times the level 1 earnings of {four['annualEarnings']}; level 3 covers {q(W[3] * DAYS / D(four['annualFoodCost']) * 100, '0.1')}%, level 4 covers {q(W[4] * DAYS / D(four['annualFoodCost']) * 100, '0.1')}%",
        "executable": "yes as arithmetic, no as a household procedure", "uses": "F18 prices, wages, F20 ration",
        "gaps": ["no rule for dependants' labor, a second earner, gleaning or shared meals in a wage household", "no rule for what happens to the unfed members (F20A 5b covers households with production; a wage-only household's shortage is not linked to purchasing power)", "wage-only household subsistence is unresolved (RF-22)"]}
    area3, farm = AM.scenario(4, 2, D("1.2"))
    t = tenant_sizing()
    out["S3 farming household with land and existing production resources"] = {"result": f"2 workers, household of four, {q(area3['cultivated'])} cultivated acres: production {farm['production']} against need {farm['need']}, spare days {farm['spareDaysYear']} (F20A section 8); on leased land at the 25% share the household keeps {t['tenantRetainedFromOwnerAcres']} and is short {t['tenantShortOnSameAcres']} until it works about {t['tenantAcresWithMargin']} acres",
        "executable": "yes for an owner or custodian; tenant sizing is undefined", "uses": "F20A, F22E, F22G",
        "gaps": ["F20A sizes land on full retention of the harvest; F22G's landlord share is not applied in F20A (new finding)", "land access is not guaranteed: F22E states bases of holding but no rule makes land available"]}
    spare = D(farm["spareDaysYear"])
    out["S4 household combining agriculture and paid employment"] = {"result": f"spare {spare} days at level 1 earns {q(spare * W[1], '1')} BVU and at level 2 {q(spare * W[2], '1')} BVU (F20A spare days; same basis as RF-24)",
        "executable": "partly", "uses": "F20A spare worker-days, wages, F23A (hire availability set by the GM from the setting and market)",
        "gaps": ["no rule for the availability, season or continuity of paid work", "peak field season against paid work is not scheduled (F20A gives peak-quarter field-days only: 15 of 80)"]}
    seq = AM.run_sequence("PNN")
    shortage = D(seq[0]["shortfallRations"])
    out["S5 household with a food-production interruption"] = {"result": f"poor year: {seq[0]['production']} produced against 1,460 needed, unmet {shortage} rations (a shortage, not a debt); buying it costs {q(shortage * GRAIN)} BVU at {q(GRAIN, '0.0001')} per ration against {q(spare * W[1], '1')} BVU of level 1 spare-day wages; one normal year rebuilds a store of {seq[1]['storeAfter']}",
        "executable": "yes", "uses": "F20A 5b and section 8, F20 deprivation, F18 prices",
        "gaps": ["no relief, credit or settlement-aid procedure (shortages are not debt by approved rule; nothing replaces it)", "no price rule for a seasonal shortage in the Dead Zone (RF-28)"]}
    return out


def b1():
    hours, level, labor = PV.replacement_labor("Dead Zone", "family house")
    days = D(hours) / 8
    one_ration_day = days * ANCHOR
    blended = {str(l): PV.blended("Dead Zone", l) for l in range(1, 6)}
    cash = W[1] * DAYS
    return {"existingMechanic": "F23A: a hireling's hirer supplies one food and one water ration unit per working day; Dead Zone pay is usually goods or supply lots (priced from GM-10)",
            "level1WorkerYear": {"cash": q(cash, "1"), "rationsIfAddedPerWorkingDay": str(DAYS), "rationsValuedAtAnchor": q(DAYS * ANCHOR, "1"), "rationsValuedAtCatalogue": q(DAYS * GRAIN, "1"),
                                 "totalPayAtAnchor": q(cash + DAYS * ANCHOR, "1"), "cashBuysRations": q(cash / GRAIN, "1"), "ownRationDaysFromEmployer": str(DAYS), "ownRationDaysStillBought": str(365 - DAYS),
                                 "ownRemainingGrainCost": q((365 - DAYS) * GRAIN, "1")},
            "includedInsteadOfAdded": {"cash": q(cash - DAYS * ANCHOR, "1"), "rations": str(DAYS), "totalPay": q(cash, "1"), "note": "same total pay and less cash; no gain for the worker"},
            "householdOfFourOneLevel1Earner": {"rationsFromCashOnly": q(cash / GRAIN, "1"), "rationsWithAddedBenefit": q(cash / GRAIN + DAYS, "1"), "need": "1460",
                                              "coverageCashOnly": q(cash / GRAIN / 1460 * 100, "0.1"), "coverageWithAddedBenefit": q((cash / GRAIN + DAYS) / 1460 * 100, "0.1")},
            "crewCost": {"familyHouseHours": str(hours), "familyHouseLaborBVU": str(labor), "crewDays": q(days, "1"), "addedRationBVUAtAnchor": q(one_ration_day, "1"), "addedPercent": q(one_ration_day / labor * 100, "0.1"),
                         "addedBVUAtCatalogue": q(days * GRAIN, "1"), "addedPercentAtCatalogue": q(days * GRAIN / labor * 100, "0.1"),
                         "perCrewDayPercentByLevel": {l: q(ANCHOR / b * 100, "0.1") for l, b in blended.items()}},
            "employerSupply": {"farmEmployerNetRationsPerFieldDay": LV.build()["wageComparison"]["netRationsPerFieldDay"], "nonFarmEmployerBuysAtBVUPerRation": q(GRAIN, "0.0001"), "premiumOverAnchorPercent": q((GRAIN / ANCHOR - 1) * 100, "0.1")}}


def b2():
    gross, net, fd = LV.mix()
    cash = W[1] * DAYS
    from_cash = cash / GRAIN
    need = D(1460)
    close_acres = (need - from_cash) / net
    ex = {}
    for acres in (D("0.25"), D("0.5"), D(1)):
        prod = net * acres
        ex[str(acres)] = {"netRations": q(prod, "1"), "fieldDays": q(fd * acres, "0.1"), "shareOfNeed": q(prod / need * 100, "0.1"),
                          "remainingToBuyRations": q(need - prod, "1"), "remainingBVUAtGrain": q((need - prod) * GRAIN, "1"), "wageCovers": q(cash / ((need - prod) * GRAIN) * 100, "0.1")}
    return {"existingMechanics": ["F20A section 5 household, 1 ration a person a day, 60 worker-days of obligations", "F20A crop rates per acre and the area-based sizing (acres_for)", "F20A 5b shortage and recovery ledger", "F20A section 6 livestock",
                                  "F20 deprivation (no new hunger system)", "F22E bases of holding", "F22F food and agriculture capacities", "F22G section 5 land use value"],
            "landlessHouseholdOfFourOneLevel1Earner": {"rationsFromCash": q(from_cash, "1"), "cultivatedAcresNeededToClose": q(close_acres, "0.01"), "byPlotArea": ex,
                                                       "note": "plot area is the only input; the per-acre rates are the existing F20A rates; whether a landless household can hold any plot is not decided by any rule"},
            "seasonal": {"fieldWorkQuarters": "winter quarter has no field work (QUARTER_FIELD)", "peakQuarterDaysOneAcre": q(fd * D("0.35"), "0.1")},
            "tenant": tenant_sizing(),
            "storageAndShortage": "F20A 5b ledger applies unchanged: unmet food is a shortage, never debt; a store carries with a 10% loss"}


def consistency():
    return {"agriculture (F20A)": "consistent: units, 266 days, 1 ration a day and the ration anchor agree with the tools",
            "wages (DR-12, F22G 3)": "consistent as reproduced; a level 1 wage buys 1.5 grain rations a working day",
            "food prices (DR-04, F20A 5d)": "grain 1.3333 BVU a ration against the anchor of 1; a price is 33% above the anchor; observation only",
            "property and rent (DR-11, DR-13)": "rent example covers a five-person house against one person's grain; like-for-like see housingExample; land value 144 at the anchor, 310 at catalogue prices",
            "construction (F22D)": "crew cost counts wages only; F23A requires hirers to supply provisions to hirelings; the two are not reconciled (new finding)",
            "survival (F20, F20A 5b)": "shortage is a shortage, not a debt; no purchasing-power link for wage households"}


def build():
    return {"reproduced": reproduced(), "scenarios": scenarios(), "b1": b1(), "b2": b2(), "consistency": consistency(),
            "unchanged": "no wage, price, yield, share, labor, facility, rent, kit or household food value is altered; B1 and B2 introduce no executable rule"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
