#!/usr/bin/env python3
"""RF-86 and RF-70: one shared annual labor budget per working member, and the reassessment of the agricultural return comparison. Reads only approved F20A
parameters (266 usable worker-days, 40% household work, 60 maintenance days, field labor by quarter, ration-share sizing), the approved wage scale, the F18 grain
reference price and the 25% landlord share. Creates no value, rate or mechanic.
Usage: python3 -I tools/integrity/labor_budget.py"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import agri_model as AM
import food_affordability as FA
import property_valuation as PV
import household_cycle as HC

ROOT = Path(__file__).resolve().parents[2]
F20A = (ROOT / "Rules/World-Systems/F20A-Agricultural-Production-Procedure.md").read_text()
USABLE = D(266)
CHORES = AM.HOUSEHOLD_SHARE * USABLE
MAINT = AM.MAINTENANCE_DAYS
W1 = FA.WAGE[1]
PRICE = FA.basket_costs()["B1 grain only"]
SHARE = PV.LANDLORD_SHARE
QCAP = AM.quarter_field_days_per_worker()
SEASONS = 3                                   # F20A: no field work in the winter quarter


def q(x, p="0.1"):
    return str(D(x).quantize(D(p)))


def per_acre():
    """Ration-share sizing (F20A, the single approved method): net rations, gross rations and field-days for one cultivated acre."""
    sp = HC.crop_split()
    net = sum(sp[k] * AM.net_rations_per_acre(k) for k in sp)
    gross = sum(sp[k] * AM.gross_rations_per_acre(k) for k in sp)
    byq = AM.labor_by_quarter({k: sp[k] for k in sp})
    return {"gross": gross, "net": net, "fieldDays": sum(byq.values()), "byQuarter": byq, "split": sp}


def meaning():
    a = per_acre()
    sourced = all(s in F20A for s in ("266 usable worker-days", "40% go to household work", "160 productive worker-days", "40 field-days in each of the three growing quarters"))
    return {"sourceF20ASection1": "a worker has about 266 usable worker-days; about 40% go to household work (cooking, water, fuel, childcare, repair); about 160 productive worker-days a year; about 40 field-days in each of the three growing quarters",
            "sourceTextPresent": sourced, "usableDays": str(USABLE), "householdWorkDays": q(CHORES), "productiveDays": q(USABLE - CHORES), "fieldDaysPerGrowingQuarter": q(QCAP), "maxFieldDaysPerWorkerYear": q(QCAP * SEASONS),
            "meaning": "159.6 is worker availability left after household work, for all productive work (field, paid, crafting, construction, livestock, trade); it is not a seasonal limit and not a paid-work allowance. The seasonal limit is separate: at most 39.8 field-days in each of three quarters, 119.4 a year.",
            "paidWorkDaysDefinedInF20A": False, "note266AsPaidDays": "the affordability analyses (DR-04, DR-13, DR-26) read the 266 usable days as the paid-day upper bound; no source says paid work may use days that household work and maintenance need"}


def worker(name, field=0, paid=0, household=None, maintenance=0, other=0):
    hh = CHORES if household is None else D(household)
    total = hh + D(maintenance) + D(field) + D(paid) + D(other)
    return {"worker": name, "available": USABLE, "household": hh, "maintenance": D(maintenance), "field": D(field), "paid": D(paid), "other": D(other), "allocated": total,
            "unallocated": USABLE - total, "withinBudget": total <= USABLE}


def fraction(acres, field_workers, completed):
    a = per_acre()
    if acres <= 0:
        return D(0), D(0)
    req_by = {k: v * acres for k, v in a["byQuarter"].items()}
    required = sum(req_by.values())
    cap = QCAP * field_workers
    peak = max(req_by.values())
    f = min(D(1), completed / required, cap / peak if peak > 0 else D(1))
    return f, required


def household(label, workers, acres, persons=4, wage=W1, tenant=False, opening=D(0), note=""):
    """workers: list of worker() rows. Wage income is paid days x wage; purchases at the grain reference; production from completed field days."""
    a = per_acre()
    paid = sum(w["paid"] for w in workers)
    field = sum(w["field"] for w in workers)
    fw = len([w for w in workers if w["field"] > 0])
    frac, required = fraction(D(acres), fw, field)
    prod = D(acres) * a["net"] * frac
    obligation = prod * SHARE if tenant else D(0)
    wages = paid * D(wage)
    bought = wages / PRICE
    need = D(persons) * 365
    food = D(opening) + prod - obligation + bought
    return {"label": label, "note": note, "persons": persons, "workers": [{k: (q(v) if isinstance(v, D) else v) for k, v in w.items()} for w in workers],
            "availableDays": q(sum(w["available"] for w in workers)), "paidDays": q(paid), "fieldDays": q(field), "otherRequiredDays": q(sum(w["household"] + w["maintenance"] + w["other"] for w in workers)),
            "allocatedDays": q(sum(w["allocated"] for w in workers)), "unallocatedDays": q(sum(w["unallocated"] for w in workers)), "allWithinBudget": all(w["withinBudget"] for w in workers),
            "wageIncomeBVU": q(wages), "purchasedRations": q(bought), "acres": q(acres, "0.01"), "requiredFieldDays": q(required), "workedFraction": q(frac, "0.001"), "production": q(prod),
            "tenantObligation": q(obligation), "need": q(need), "foodAvailable": q(food), "surplusOrDeficit": q(food - need)}


def acres_for_deficit(deficit):
    return max(D(0), D(deficit)) / per_acre()["net"]


def reproduce_existing():
    """The DR-26B/DR-26C example: earner paid 266 days at level 1, grain at the catalogue reference, one farmer, 1.88 cultivated acres."""
    a = per_acre()
    bought = USABLE * W1 / PRICE
    deficit = D(1460) - bought
    acres = acres_for_deficit(deficit)
    field = acres * a["fieldDays"]
    required_total = 2 * CHORES + MAINT + field + USABLE
    return {"paidDaysAssumed": str(USABLE), "purchasedRations": q(bought, "1"), "deficit": q(deficit, "1"), "acresRationShare": q(acres, "0.01"), "fieldDays": q(field),
            "daysRequiredHouseholdWork": q(2 * CHORES), "maintenanceDays": str(MAINT), "totalDaysRequired": q(required_total), "totalDaysAvailable": q(2 * USABLE),
            "shortfallDays": q(required_total - 2 * USABLE), "earnerAlonePaid266PlusHouseholdWork": q(USABLE + CHORES),
            "earnerOverBy": q(USABLE + CHORES - USABLE), "feasible": required_total <= 2 * USABLE,
            "ifAllHouseholdWorkWereCarriedByTheOtherWorker": {"otherWorkerDays": q(2 * CHORES + MAINT + field), "overBy": q(2 * CHORES + MAINT + field - USABLE), "feasible": 2 * CHORES + MAINT + field <= USABLE}}


def scenarios():
    a = per_acre()
    out = {}
    # 1 full paid employment, no agriculture: both workers paid with everything else they owe
    out["1 full paid employment, no agriculture"] = household("1", [worker("A", paid=USABLE - CHORES), worker("B", maintenance=MAINT, paid=USABLE - CHORES - MAINT)], 0,
                                                              note="each worker keeps the household work F20A charges; the household's 60 maintenance days sit with B")
    # 2 full agricultural participation, no paid work: land required for the food, both workers available to farm
    acres2 = acres_for_deficit(D(1460))
    out["2 full agricultural participation, no paid work"] = household("2", [worker("A", field=acres2 * a["fieldDays"] / 2), worker("B", maintenance=MAINT, field=acres2 * a["fieldDays"] / 2)], acres2,
                                                                       note="acreage that covers 1,460 rations; the maximum worked area is larger (seasonal capacity)")
    # 3 mixed, non-overlapping: A paid for all the time household work leaves, B farms the area that covers the rest
    paid3 = USABLE - CHORES
    deficit3 = D(1460) - paid3 * W1 / PRICE
    acres3 = acres_for_deficit(deficit3)
    out["3 mixed employment and agriculture, non-overlapping"] = household("3", [worker("A", paid=paid3), worker("B", maintenance=MAINT, field=acres3 * a["fieldDays"])], acres3,
                                                                           note="A paid 159.6 days; B farms the acreage that covers the remaining deficit")
    # 4 multiple eligible workers: three working members, household of five
    paid4 = USABLE - CHORES
    deficit4 = D(5 * 365) - 2 * paid4 * W1 / PRICE
    acres4 = acres_for_deficit(deficit4)
    out["4 household with three eligible workers (five persons)"] = household("4", [worker("A", paid=paid4), worker("B", paid=paid4), worker("C", maintenance=MAINT, field=acres4 * a["fieldDays"])], acres4, persons=5,
                                                                              note="A and B paid 159.6 days each; C farms the acreage that covers the remaining deficit")
    # 5 seasonally restricted: six tenant acres with one farmer, then with two
    one = household("5a", [worker("A", paid=D(0)), worker("B", maintenance=MAINT, field=D(6) * a["fieldDays"])], D(6), tenant=True, note="one farmer, six tenant acres, field work limited to three quarters")
    two = household("5b", [worker("A", field=D(6) * a["fieldDays"] / 2), worker("B", maintenance=MAINT, field=D(6) * a["fieldDays"] / 2)], D(6), tenant=True, note="two farmers, same six acres")
    peak_per_acre = max(a["byQuarter"].values())
    out["5 seasonally restricted agricultural labor"] = {"oneFarmer": one, "twoFarmers": two, "peakQuarterFieldDaysPerAcre": q(peak_per_acre, "0.01"), "maxAcresOneFarmerBySeason": q(QCAP / peak_per_acre, "0.01"),
                                                         "quarterRequirementOneAcre": {str(k): q(v, "0.01") for k, v in a["byQuarter"].items()}}
    return out


def recalc_188():
    a = per_acre()
    rows = []
    for paid in (D(0), D(50), D(100), D(150), USABLE - CHORES):
        bought = paid * W1 / PRICE
        deficit = D(1460) - bought
        acres = acres_for_deficit(deficit)
        field = acres * a["fieldDays"]
        need_days = 2 * CHORES + MAINT + paid + field
        rows.append({"paidDays": q(paid), "purchasedRations": q(bought, "1"), "acresNeeded": q(acres, "0.01"), "fieldDays": q(field), "totalDays": q(need_days), "of": q(2 * USABLE), "feasible": need_days <= 2 * USABLE})
    # only 1.88 acres available with the earner at the most paid days household work leaves
    paid = USABLE - CHORES
    avail = D("1.88")
    farm = avail * a["net"]
    food = farm + paid * W1 / PRICE
    labor_acres = (USABLE - CHORES - MAINT) / a["fieldDays"]
    season_acres = QCAP / max(a["byQuarter"].values())
    return {"requiredAcresByPaidDays": rows, "acresRequiredFor1460WhenEarnerPaid159_6": rows[-1]["acresNeeded"],
            "acresActuallyAvailable": "1.88 (the earlier example)", "foodWith188AcresAndPaid159_6": q(food, "1"), "deficitWith188Acres": q(D(1460) - food, "1"),
            "acresOneFarmerCanWorkByBudget": q(labor_acres, "0.01"), "acresOneFarmerCanWorkBySeason": q(season_acres, "0.01"), "bindingSeasonalLimit": "peak quarter (second): 4.87 field-days an acre against 39.8 a worker a quarter",
            "statement": "1.88 acres is the food-based requirement only if the earner is paid 266 days, which the budget does not allow; with the earner paid the 159.6 days household work leaves, the requirement is 2.17 acres; with only 1.88 acres available the household is short"}


def rf70():
    a = per_acre()
    net_day = a["net"] / a["fieldDays"]
    gross_day = a["gross"] / a["fieldDays"]
    labor_cost_acre = a["fieldDays"] * W1
    prod_days = USABLE - CHORES
    season_days = QCAP * SEASONS
    # DR-13 acre-share basis (reproduction)
    sp_net = sum(w * AM.net_rations_per_acre(k) for k, w in AM.MIX.items())
    sp_fd = sum(w * AM.field_days_per_acre(k) for k, w in AM.MIX.items())
    dr13_worker_year = prod_days / sp_fd * sp_net
    return {"reproduction": {"netRationsPerWorkerYear": q(dr13_worker_year, "1"), "dividedBy266Wage": q(dr13_worker_year / (USABLE * W1)), "dividedBySameDaysWage": q(dr13_worker_year / (prod_days * W1)),
                             "whatItMeasured": "net rations of the whole farm made in 159.6 field-days (acre-share mix, 575.7 a field-day basis 48.4) over a wage for 266 paid days; the two periods are different numbers of days"},
            "perAcre": {"gross": q(a["gross"]), "seedAndLosses": q(a["gross"] - a["net"]), "net": q(a["net"]), "landlord25": q(a["net"] * SHARE), "tenantKeeps": q(a["net"] * (1 - SHARE)), "fieldDays": q(a["fieldDays"], "0.01"),
                        "laborCostAtLevel1": q(labor_cost_acre), "laborCostShareOfNet": q(labor_cost_acre / a["net"] * 100)},
            "perFieldDay": {"gross": q(gross_day), "net": q(net_day), "landlord": q(net_day * SHARE), "tenant": q(net_day * (1 - SHARE)), "wage": str(W1), "netOverWage": q(net_day / W1), "tenantOverWage": q(net_day * (1 - SHARE) / W1),
                            "landlordOverWage": q(net_day * SHARE / W1)},
            "sameBudgetYear": {"productiveDays": q(prod_days), "paidAtWage": q(prod_days * W1), "farmNetOwner": q(season_days * net_day, "1"), "farmNetOwnerOverWageBudget": q(season_days * net_day / (prod_days * W1)),
                               "farmTenantRetained": q(season_days * net_day * (1 - SHARE), "1"), "tenantOverWageBudget": q(season_days * net_day * (1 - SHARE) / (prod_days * W1)),
                               "fieldDaysCappedBySeason": q(season_days), "acresSupportedBySeason": q(season_days / a["fieldDays"], "0.01")},
            "household": {"rationsFourPersons": "1460", "fieldDaysToProduceThem": q(1460 / net_day), "shareOfOneWorkersProductiveDays": q(1460 / net_day / prod_days * 100), "rationsOneFieldDayFeedsPersonDays": q(net_day),
                          "rationsOneWageDayBuys": q(W1 / PRICE)},
            "marketableSurplusPerAcreBeyondNeed": "none until a household's own need is met; a 3.0-acre owner's surplus is 228.7 rations and has no stated market value or buyer in the F20A procedure",
            "equivalentMeasures": [f"net rations a field-day against the wage for the same day ({q(net_day / W1)} times at level 1)", f"tenant-retained rations a field-day against the same wage ({q(net_day * (1 - SHARE) / W1)} times)", f"landlord receipts a field-day against the wage ({q(net_day * SHARE / W1)} times)"],
            "notEquivalent": ["net output of a whole farm against a wage (output pays land, tools, seed beyond the deduction, risk and labor together)", "159.6 field-days against 266 paid days (different periods)", "rations (food) against BVU (a price unit) without a market for the surplus"],
            "conclusion": "the 14.5 times figure compared different numbers of days; with equal days the per-day ratio is 24.2 times on the DR-13 acre-share basis and 24.9 times on the F20A ration-share basis (tenant 18.1 and 18.7), and a same-budget year gives 18.6 times (owner) and 14.0 times (tenant) on the ration-share basis; the disparity is not removed by the labor correction; it remains until the model allocates the net product among labor, land, tools, capital and risk (it prices none of the last three)"}


def conditional_table():
    """The conditional example in the instruction: 159.6 read as agricultural days consumed. F20A does not support that reading, so this shows the example and what the sources give."""
    a = per_acre()
    ag188 = D("1.88") * a["fieldDays"]
    return {"conditional": {"annualBudget": "266", "agricultural": "159.6", "remainingForPaid": q(USABLE - D("159.6")), "totalAllocated": "266", "previousPaid": "266", "previousCombined": q(USABLE + D("159.6")),
                            "excessOverBudget": q(D("159.6"))},
            "supported": False,
            "why": ["159.6 is the productive days left after household work (266 less the 40% household share), not agricultural days consumed", "the days left over after 159.6 (106.4) are the household work F20A charges, not remaining paid employment",
                    f"the field work F20A requires for 1.88 acres is {q(ag188)} days (7.0, 23.8 and 14.8 field worker-days an acre by crop, section 2), not 159.6"],
            "sourceBased": {"fieldDays188": q(ag188), "oneWorkerPaid266PlusFieldWork": q(USABLE + ag188), "excessOverBudgetOneWorkerNoHouseholdWork": q(ag188), "withHouseholdWork": q(USABLE + ag188 + CHORES), "excessWithHouseholdWork": q(ag188 + CHORES)}}


def single_worker():
    """One working member against one budget: household work and maintenance first, then field days for an area, the rest paid. Jobs are assumed to exist only to show the arithmetic (RF-76)."""
    a = per_acre()
    rows = {}
    s1 = worker("A", paid=USABLE)
    rows["1 one worker, 266 paid days"] = {"paid": "266", "field": "0", "householdWork": "0 (nobody does it)", "allocated": "266", "unallocated": "0", "agriculturePossible": False, "householdWorkLeftUndone": q(CHORES), "wageBVU": q(USABLE * W1), "note": "no field day fits; household work (106.4) is not done by this worker"}
    for label, acres in (("2 one worker, field work for 1.88 acres", D("1.88")), ("2 one worker, field work for 2.59 acres (covers 1,460 rations)", acres_for_deficit(D(1460)))):
        field = acres * a["fieldDays"]
        left = USABLE - CHORES - field
        rows[label] = {"acres": q(acres, "0.01"), "field": q(field), "householdWork": q(CHORES), "available": "266", "remainingForMaintenanceAndPaid": q(left), "ifMaintenance60Charged": q(left - MAINT), "paidJobsAssumed": False,
                       "production": q(acres * a["net"], "1")}
    for acres in (D("1.88"), D("2.59"), D(4), D(8)):
        field = acres * a["fieldDays"]
        paid = USABLE - CHORES - MAINT - field
        fr, req = fraction(acres, 1, field)
        prod = acres * a["net"] * fr
        wage = max(D(0), paid) * W1
        food = prod + wage / PRICE
        rows[f"3 one worker, {q(acres, '0.01')} acres and the rest paid"] = {"acres": q(acres, "0.01"), "field": q(field), "paid": q(max(D(0), paid)), "householdWork": q(CHORES), "maintenance": str(MAINT),
                                                                          "allocated": q(CHORES + MAINT + field + max(D(0), paid)), "unallocated": "0.0", "wageBVU": q(wage), "workedFraction": q(fr, "0.001"), "production": q(prod, "1"),
                                                                          "foodRations": q(food, "1"), "surplusOrDeficitFourPersons": q(food - 1460, "1"), "peakQuarterFieldDays": q(max(a["byQuarter"].values()) * acres, "0.1"), "peakFits": max(a["byQuarter"].values()) * acres <= QCAP}
    return rows


def household_basis():
    """RF-93 (approved 2026-12-09): the 40% household work applies once per working member to that member's own 266 days; a household's capacity is the sum of independent member budgets."""
    rows = []
    for n in (1, 2, 3, 4):
        members = [worker(chr(65 + i)) for i in range(n)]
        avail = sum(m["available"] for m in members)
        hh = sum(m["household"] for m in members)
        rows.append({"workingMembers": n, "available": q(avail), "householdWork": q(hh), "productive": q(avail - hh), "householdShareOfAvailable": q(hh / avail * 100, "0.1"),
                     "appliedOncePerMember": hh == AM.HOUSEHOLD_SHARE * avail and all(m["household"] == CHORES for m in members)})
    return rows


def build():
    return {"householdBasis": household_basis(), "meaning": meaning(), "conditionalTable": conditional_table(), "singleWorker": single_worker(), "existing": reproduce_existing(), "scenarios": scenarios(), "recalc188": recalc_188(), "rf70": rf70(),
            "procedure": ["each working member has 266 usable days a year (F20A)", "household work (F20A 40%, 106.4 days a working member) and the household's 60 maintenance days are charged first",
                          "field days, paid days and any other required labor draw from what remains; no member's total exceeds 266", "field days are also limited by season to 39.8 in each of three quarters (119.4 a year)",
                          "wage income is only for paid days actually assigned inside the budget", "production is the yield of the area completed field days support"],
            "unchanged": "no yield, ration, wage, price, share, rent, kit or day-reference value is altered; 266 stays the usable-day reference"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
