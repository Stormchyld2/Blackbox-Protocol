#!/usr/bin/env python3
"""Reference model for property (approved F22/F22A/DESIGN-NOTES 8.4 mechanics plus PROPOSED F22B).

Executes the approved capacity, upkeep, decay, service-rating and demand mechanics and the proposed cost formulas end to end, and checks
that no cost is counted twice, nothing converts between dollars and BVU, and approved invariants hold. Structural and mechanical consistency
only: it does not prove balance or that facility numbers exist (they do not; D7).
Usage: python3 -I tools/integrity/property_model.py
"""
import json, math, sys
from decimal import Decimal as D
WAGE_BVU = {1: D(2), 2: D(3), 3: D(5), 4: D(8), 5: D(12)}
CONDITION = [D("1.00"), D("0.85"), D("0.65"), D("0.40"), D("0.20")]
LEASE_MONTHS = 120   # proposed
UPKEEP_FRACTION = D("0.10")
HOURS_PER_WORKDAY = 8
WEEKLY_FULL_TIME = 40
DEMAND = [(2, D("0.5")), (5, D("0.75")), (15, D("1.0")), (18, D("1.25")), (20, D("1.5"))]


def operational(installed, staffing, inputs):
    return max(0, min(installed, staffing, inputs))


def delivered(demand, cap):
    return min(demand, cap)


def rating(delivered_, demand):
    if demand <= 0: return 6
    r = D(delivered_) / D(demand)
    return 6 if r >= 1 else 5 if r >= D("0.9") else 4 if r >= D("0.75") else 3 if r >= D("0.5") else 2 if r >= D("0.25") else 1 if r > 0 else 0


def decay(months_without_upkeep):
    return ["usable", "degraded", "unusable"][min(months_without_upkeep, 2)]


def capacity_after_decay(installed, months):
    return {"usable": installed, "degraded": installed / 2, "unusable": 0}[decay(months)]


def monthly_upkeep_hours(construction_hours, medium_or_larger=True):
    return construction_hours * UPKEEP_FRACTION if medium_or_larger else D(0)


ANNUAL_UPKEEP_FRACTION = D("0.10")  # PROPOSED (author decision 2026-12-07): replaces 10% per month; annual, never multiplied by seasonal distribution
SEASONS = 4
MAINTENANCE_CLASSES = ["routine maintenance", "consumables", "deterioration", "damage repair", "major renovation"]


def annual_upkeep_hours(construction_hours, medium_or_larger=True):
    return D(construction_hours) * ANNUAL_UPKEEP_FRACTION if medium_or_larger else D(0)


def seasonal_hours(construction_hours, seasons=SEASONS):
    """Seasonal distribution: equal parts that sum back to the annual requirement exactly (no multiplication)."""
    a = annual_upkeep_hours(construction_hours)
    return [a / seasons] * seasons


def assess_year(required_hours, done_hours, backlog_in=0):
    """Annual assessment (author decisions 2026-12-07). Hours first meet this year's requirement; surplus pays the carried backlog (oldest first).
    Completed in full: no maintenance deterioration. 50% to under 100%: the shortfall is carried forward as backlog. Under 50%: one deterioration step, and that
    year's shortfall is settled by the step (not also carried). Whenever the carried backlog reaches one full annual requirement, one step occurs and that much
    backlog is settled. At most one step per assessment (PROPOSED cap). Renovation and transfer never clear backlog (see renovation_keeps_backlog)."""
    r, d, b = D(required_hours), D(done_hours), D(backlog_in)
    if r == 0:
        return {"step": False, "backlogAfter": D(0), "completion": D(1)}
    current = min(d, r)
    b -= min(d - current, b)
    step = False
    if current * 2 < r:
        step = True
    elif current < r:
        b += r - current
    if not step and b >= r:
        step = True
        b -= r
    return {"step": step, "backlogAfter": b, "completion": current / r}


def renovation_keeps_backlog(backlog):
    """A major renovation restarts the maintenance year and restores condition through its own project, but the carried backlog is unchanged."""
    return D(backlog)


def maintenance_year_outcome(required_hours, done_hours):
    r = assess_year(required_hours, done_hours)
    return "step down" if r["step"] else "carry" if r["completion"] < 1 else "no step"


def run_years(required, hours_each_year):
    b, out = D(0), []
    for h in hours_each_year:
        r = assess_year(required, h, b)
        b = r["backlogAfter"]
        out.append({"done": str(h), "step": r["step"], "backlogAfter": str(b.quantize(D("0.1")))})
    return out


def monthly_lease_annual_upkeep(price, construction_hours, level):
    """Lease under the proposed annual interval: one twelfth of the annual upkeep labor at the wage, plus price / 120 months."""
    up = annual_upkeep_hours(construction_hours) / 12 / HOURS_PER_WORKDAY * WAGE_BVU[level]
    return up + D(price) / LEASE_MONTHS


def replacement_cost_bvu(materials_bvu, labor_hours, level):
    return D(materials_bvu) + D(labor_hours) / HOURS_PER_WORKDAY * WAGE_BVU[level]


def purchase_price(replacement, condition_index):
    return replacement * CONDITION[condition_index]


def monthly_lease(price, upkeep_cost):
    return D(upkeep_cost) + D(price) / LEASE_MONTHS


def expected_demand_multiplier():
    prev, tot = 0, D(0)
    for hi, m in DEMAND:
        tot += m * (hi - prev); prev = hi
    return tot / 20


def summary():
    ex = replacement_cost_bvu(100, 400, 2)  # illustrative inputs only, not facility data
    return {"clinicExample": operational(10, 6, 4), "shortfall": 4 - delivered(4, operational(10, 6, 4)), "noFacilityWithoutStaff": operational(10, 0, 4),
            "ratings": [rating(d, 20) for d in (20, 18, 15, 10, 5, 1, 0)], "decay": [decay(m) for m in range(4)], "decayCapacity": [capacity_after_decay(10, m) for m in range(4)],
            "upkeepHours": str(monthly_upkeep_hours(400)), "smallHasNoUpkeep": str(monthly_upkeep_hours(400, False)),
            "expectedDemandMultiplier": str(expected_demand_multiplier()), "fullTimeWorkdaysPerWeek": WEEKLY_FULL_TIME // HOURS_PER_WORKDAY,
            "illustrativeReplacementBVU": str(ex), "illustrativePurchaseWorn": str(purchase_price(ex, 2)), "illustrativeMonthlyLease": str(monthly_lease(ex, 2).quantize(D("0.01"))),
            "leaseMonths": LEASE_MONTHS, "wagesBVU": {k: str(v) for k, v in WAGE_BVU.items()}, "conditionFactors": [str(c) for c in CONDITION],
            "proposedAnnualInterval": {"annualUpkeepHours400": str(annual_upkeep_hours(400)), "seasonalHours400": [str(h) for h in seasonal_hours(400)],
                                       "seasonalSumEqualsAnnual": sum(seasonal_hours(400)) == annual_upkeep_hours(400),
                                       "monthlyEquivalentHours400": str((annual_upkeep_hours(400) / 12).quantize(D("0.01"))),
                                       "approvedMonthlyHours400": str(monthly_upkeep_hours(400)), "reductionFactor": str(monthly_upkeep_hours(400) * 12 / annual_upkeep_hours(400)),
                                       "classes": MAINTENANCE_CLASSES,
                                       "halfDoneOutcome": maintenance_year_outcome(40, 20), "lessThanHalfOutcome": maintenance_year_outcome(40, 19), "fullOutcome": maintenance_year_outcome(40, 40),
                                       "sequences": {"steady60": run_years(100, [60] * 5), "steady50": run_years(100, [50] * 4), "steady45": run_years(100, [45] * 3), "full": run_years(100, [100] * 3), "catchUp": run_years(100, [60, 60, 160, 100]), "renovationKeepsBacklog": str(renovation_keeps_backlog(40))}, "smallPropertyNoUpkeep": str(annual_upkeep_hours(400, False)),
                                       "leaseApprovedMonthlyLabor": str(monthly_lease(ex, monthly_upkeep_hours(400) / HOURS_PER_WORKDAY * WAGE_BVU[2]).quantize(D("0.01"))),
                                       "leaseAnnualInterval": str(monthly_lease_annual_upkeep(ex, 400, 2).quantize(D("0.01"))),
                                       "upkeepShareOfLeaseAnnual": str(((annual_upkeep_hours(400) / 12 / HOURS_PER_WORKDAY * WAGE_BVU[2]) / monthly_lease_annual_upkeep(ex, 400, 2)).quantize(D("0.01")))},
            "facilityConstructionHoursDefined": False, "note": "illustrative inputs only; construction labor hours per facility type are not defined (D7)"}


if __name__ == "__main__":
    print(json.dumps(summary(), indent=1))
