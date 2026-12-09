#!/usr/bin/env python3
"""F22B lease formula validation (2026-12-07). Author deferred approval until construction costs, annual upkeep, valuation and material availability reconcile.
Applies the PROPOSED F22B formula (monthly lease = monthly upkeep + purchase price / 120 months) to four examples using the PROPOSED F22D hours, the PROPOSED
F22C annual upkeep and the approved Dead Zone labor wages. Materials have no BVU value and land has no valuation, so every price here is a labor-only
LOWER bound on replacement cost; nothing is a price anchor. Core and Signal Lost cannot be computed: no approved dollar wage or material quote exists.
Usage: python3 -I tools/integrity/lease_validation.py
"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import construction_ladder as CL
WAGES = CL.WAGES
CONDITION = [D("1.00"), D("0.85"), D("0.65"), D("0.40"), D("0.20")]
LEASE_MONTHS = 120
UPKEEP_ANNUAL = D("0.10")
EXAMPLES = {"residential": "family house", "commercial": "kitchen or restaurant", "agricultural": "barn", "industrial": "industrial hall"}
USABLE_DAYS_PER_MONTH = D(6) / 7 * D("0.85") * 365 / 12   # F20A (Proposed) usable worker-days per month: 266 a year
TENANT_LEVEL = 3   # a competency-III tenant earns the approved 5 BVU per 8-hour day (illustrative reader level, not a rule)


def lease(hours, level, condition_index=0):
    wage = WAGES[level]
    replacement = D(hours) / 8 * wage                       # labor only: materials and land are unpriced
    price = replacement * CONDITION[condition_index]
    upkeep_month = D(hours) * UPKEEP_ANNUAL / 12 / 8 * wage
    monthly = upkeep_month + price / LEASE_MONTHS
    return replacement, price, upkeep_month, monthly


def rows():
    f = CL.rows()
    out = {}
    for kind, name in EXAMPLES.items():
        r = f[name]
        level = CL.LEVEL_NUM[r["requiredLevel"]]
        hours = D(r["laborHours"])
        rep, price, up, mo = lease(hours, level)
        _, price_worn, up_w, mo_worn = lease(hours, level, 2)
        tenant_day = WAGES[TENANT_LEVEL]
        out[kind] = {"facility": name, "laborHours": str(hours), "requiredLevel": r["requiredLevel"], "wageBVUPerDay": str(WAGES[level]), "replacementLaborOnlyBVU": str(rep.quantize(D("1"))),
                     "monthlyUpkeepBVU": str(up.quantize(D("0.01"))), "monthlyLeaseNewBVU": str(mo.quantize(D("0.01"))), "monthlyLeaseWorn065BVU": str(mo_worn.quantize(D("0.01"))),
                     "upkeepShareOfLease": str((up / mo).quantize(D("0.01"))), "annualLeaseShareOfReplacement": str((mo * 12 / rep).quantize(D("0.001"))),
                     "tenantLaborDaysPerMonthAtLevel3": str((mo / tenant_day).quantize(D("0.1"))), "tenantShareOfThirtyDayMonth": str((mo / tenant_day / 30).quantize(D("0.01"))), "tenantShareOfUsableDays": str((mo / tenant_day / USABLE_DAYS_PER_MONTH).quantize(D("0.01"))), "tenantShareOfProductiveDays": str((mo / tenant_day / (USABLE_DAYS_PER_MONTH * D("0.6"))).quantize(D("0.01"))),
                     "monthsToRecoverPriceFromLeaseNet": str((price / (mo - up)).quantize(D("1"))), "workersNeededToStaffAtOneFacility": r["maxWorkers"]}
    return out


def checks():
    r = rows()
    return {"leaseAnnualShareIsConstant": len({v["annualLeaseShareOfReplacement"] for v in r.values()}) == 1,
            "upkeepShareIsConstant": len({v["upkeepShareOfLease"] for v in r.values()}) == 1,
            "leaseMonthsAreTenYears": LEASE_MONTHS == 120,
            "residentialShareOfUsableDaysAbove40Percent": D(r["residential"]["tenantShareOfUsableDays"]) > D("0.40"),
            "residentialShareOfProductiveDaysAbove40Percent": D(r["residential"]["tenantShareOfProductiveDays"]) > D("0.40"),
            "materialsPriced": False, "landPriced": False, "coreAndSignalLostComputable": False}


def build():
    return {"examples": rows(), "checks": checks(), "findings": {
        "formulaIsIndependentOfFacilityKind": "lease is a constant fraction of replacement cost, so it cannot distinguish residential, commercial, agricultural or industrial use; demand and income do not enter it",
        "annualLeaseShare": "20% of labor-only replacement a year: 10% price recovery over 10 years plus 10% upkeep",
        "materialsAndLandUnpriced": "replacement cost is a lower bound: no BVU for materials or land exists",
        "commercialAndIndustrialIncome": "no income side: F22A demand table gives revenue only after prices and operating costs are agreed, so a lease cannot be checked against operating margin"}, "priceAnchorsCreated": 0}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
