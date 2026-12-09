#!/usr/bin/env python3
"""DR-13: review of the F22G section 5 Dead Zone land use value. Reproduces 144 BVU per cultivated acre and about 96 BVU per held acre from the
canonical agriculture model, the wage-to-farm-return comparison and a landlord-share sensitivity. Creates no value and changes no formula.
Usage: python3 -I tools/integrity/land_value_review.py"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import agri_model as AM
import property_valuation as PV

ROOT = Path(__file__).resolve().parents[2]
PRICES = json.loads((ROOT / "World/Equipment-and-Commerce/DZ-FOOD-PRICE-COMPARISON.proposed.json").read_text())["rows"]
CAT = {"grain": "DZ-LOCAL-162", "beans": "DZ-LOCAL-037", "potatoes": "DZ-LOCAL-109"}   # catalogue ids of wheat grain, dried beans, potatoes
SCENARIO_SHARES = [D("0.10"), D("0.15"), D("0.20"), D("0.25"), D("0.30"), D("0.40"), D("0.50")]   # analytical scenarios only, never approved values
Q1 = D("0.1")


def q(x, p="0.1"):
    return str(x.quantize(D(p)))


def crop_rows():
    rows = {}
    for k, c in AM.CROPS.items():
        gross = AM.gross_rations_per_acre(k)
        seed = gross * c["seed"]
        after_seed = gross - seed
        loss = after_seed * AM.loss_total(k)
        net = AM.net_rations_per_acre(k)
        fd = AM.field_days_per_acre(k)
        rows[k] = {"grossRations": q(gross), "seedKeptBack": q(seed), "processingStorageLoss": q(loss), "netRations": q(net), "fieldDaysHand": q(fd),
                   "netPerFieldDay": q(net / fd), "landlordShareBVU": q(net * PV.LANDLORD_SHARE), "mixShare": str(AM.MIX[k])}
    return rows


def mix():
    gross = sum(w * AM.gross_rations_per_acre(k) for k, w in AM.MIX.items())
    net = sum(w * AM.net_rations_per_acre(k) for k, w in AM.MIX.items())
    fd = sum(w * AM.field_days_per_acre(k) for k, w in AM.MIX.items())
    return gross, net, fd


def parcel(cultivated):
    cultivated = D(cultivated)
    gross, net, fd = mix()
    held = cultivated * AM.FALLOW
    fallow = held - cultivated
    value = net * PV.LANDLORD_SHARE * cultivated
    return {"category": "reference mix 60/20/20 (grain, potatoes, beans)", "cultivatedAcres": str(cultivated), "heldAcres": str(held), "fallowAcres": str(fallow), "fallowShareOfHeld": q(fallow / held, "0.001"),
            "grossRations": q(gross * cultivated, "1"), "productionCostsRations": q((gross - net) * cultivated, "1"), "netRations": q(net * cultivated, "1"),
            "landlordSharePercent": str(PV.LANDLORD_SHARE * 100), "annualValueBVU": q(value, "1"), "perCultivatedAcre": q(value / cultivated, "1"), "perHeldAcre": q(value / held, "0.1"),
            "fieldDays": q(fd * cultivated)}


def catalogue_value():
    gross, net, fd = mix()
    v = D(0)
    for k, w in AM.MIX.items():
        r = next(x for x in PRICES if x["catalogueId"] == CAT[k])
        v += w * AM.net_rations_per_acre(k) * D(r["bvuPerRationEquivalent"])
    return v, v * PV.LANDLORD_SHARE


def wage_comparison():
    gross, net, fd = mix()
    w1 = D(PV.wage("Dead Zone", 1))
    usable = PV.USABLE_DAYS
    field_days_worker = usable * (1 - AM.HOUSEHOLD_SHARE)
    acres_per_worker = field_days_worker / fd
    annual_wage = w1 * usable
    out_per_worker = acres_per_worker * net
    lab_cost_acre = fd * w1
    keep = 1 - PV.LANDLORD_SHARE
    return {"level1WageBVUPerDay": str(w1), "usableDays": str(usable), "level1WagePerYearBVU": q(annual_wage, "1"),
            "mixGrossRationsPerAcre": q(gross), "mixNetRationsPerAcre": q(net), "mixFieldDaysPerAcre": q(fd),
            "grossRationsPerFieldDay": q(gross / fd), "netRationsPerFieldDay": q(net / fd), "landlordRationsPerFieldDay": q(net * PV.LANDLORD_SHARE / fd),
            "tenantKeepsRationsPerFieldDay": q(net * keep / fd),
            "netOutputOverWagePerDay": q(net / fd / w1), "tenantShareOverWagePerDay": q(net * keep / fd / w1), "landlordShareOverWagePerDay": q(net * PV.LANDLORD_SHARE / fd / w1),
            "fieldDaysPerWorkerYear": q(field_days_worker), "acresPerWorkerYear": q(acres_per_worker), "netOutputPerWorkerYear": q(out_per_worker, "1"),
            "netOutputPerWorkerOverAnnualWage": q(out_per_worker / annual_wage), "tenantKeepsPerWorkerOverAnnualWage": q(out_per_worker * keep / annual_wage),
            "laborCostPerAcreAtLevel1BVU": q(lab_cost_acre), "landValueOverLaborCostPerAcre": q(net * PV.LANDLORD_SHARE / lab_cost_acre),
            "netOutputOverLaborCostPerAcre": q(net / lab_cost_acre),
            "breakEvenTenantRetentionPercent": q(w1 * fd / net * 100),
            "level2Wage": q(D(PV.wage("Dead Zone", 2))), "netOutputOverLevel2WagePerDay": q(net / fd / D(PV.wage("Dead Zone", 2))), "tenantShareOverLevel2WagePerDay": q(net * keep / fd / D(PV.wage("Dead Zone", 2)))}


def sensitivity():
    gross, net, fd = mix()
    w1 = D(PV.wage("Dead Zone", 1))
    rows = []
    for s in SCENARIO_SHARES:
        rows.append({"share": str(s * 100), "isCanonical": s == PV.LANDLORD_SHARE, "landlordPerCultivatedAcre": q(net * s, "1"), "landlordPerHeldAcre": q(net * s / AM.FALLOW),
                     "tenantKeepsPerFieldDay": q(net * (1 - s) / fd), "tenantOverWage": q(net * (1 - s) / fd / w1), "totalNetOverWage": q(net / fd / w1)})
    return rows


def build():
    gross, net, fd = mix()
    land, net_r = PV.land_use_value_dz()
    cat, cat_share = catalogue_value()
    return {"cropRows": crop_rows(), "mix": {"grossRationsPerAcre": q(gross), "netRationsPerAcre": q(net), "fieldDaysPerAcre": q(fd)},
            "parcels": {str(a): parcel(a) for a in (1, 10, 40)}, "canonicalUseValuePerCultivatedAcre": str(land), "canonicalNetRationsRounded": str(net_r),
            "heldPerAcre": q(land / AM.FALLOW), "heldPerAcreFromUnrounded": q(net * PV.LANDLORD_SHARE / AM.FALLOW), "fallowFactor": str(AM.FALLOW), "landlordShare": str(PV.LANDLORD_SHARE),
            "catalogueValue": {"netValuePerCultivatedAcreBVU": q(cat, "1"), "landlordShareBVU": q(cat_share, "1"), "ratioToAnchorValue": q(cat / net),
                               "pricePerRation": {k: next(x for x in PRICES if x["catalogueId"] == CAT[k])["bvuPerRationEquivalent"][:6] for k in CAT}},
            "wageComparison": wage_comparison(), "sensitivity": sensitivity(), "unchanged": "no yield, share, fallow, wage or price value is altered"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
