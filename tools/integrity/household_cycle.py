#!/usr/bin/env python3
"""DR-26C: the ordered Dead Zone household cycle (F20D), executable over exact decimals. Built only from existing mechanics: F20 ration, F20A crop rates, ration-share
sizing, field labor by quarter, household share and maintenance days, 5b shortage ledger and 10% carry loss, F20 food counters, F18 catalogue price, the approved wage
scale and the 25% landlord share. Settlement plots and employment are GM records with zero as the default. Creates no rate, wage, price or entitlement.
Usage: python3 -I tools/integrity/household_cycle.py"""
import json, sys
from decimal import Decimal as D, ROUND_DOWN
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import agri_model as AM
import agri_reconcile as AR
import food_affordability as FA
import property_valuation as PV

YEAR = 365
USABLE = D(266)                       # F20A usable days a worker a year (365 x 6/7 x 85%, 265.93)
CHORES = AM.HOUSEHOLD_SHARE * USABLE  # F20A household share charged to each working member
MAINT = AM.MAINTENANCE_DAYS           # F20A household obligation, worker-days a year
CARRY = AM.CARRY_LOSS
SHARE = PV.LANDLORD_SHARE
WAGE = FA.WAGE
GRAIN_PRICE = FA.basket_costs()["B1 grain only"]   # catalogue grain reference, BVU a ration; used only where a scenario names it
QCAP = AM.quarter_field_days_per_worker()


NINE = D("1e-9")


def fl(x):
    """Numeric hygiene only: exact decimals carried to nine places, rounded down so a residue never creates food. Not a gameplay rounding rule (RF-88)."""
    return D(x).quantize(NINE, rounding=ROUND_DOWN)


def q(x, p="0.1"):
    return str(D(x).quantize(D(p)))


def crop_split():
    """Acre shares of the F20A ration-share mix: acres for one ration, normalised."""
    parts = {k: AM.MIX[k] / AM.net_rations_per_acre(k) for k in AM.MIX}
    tot = sum(parts.values())
    return {k: v / tot for k, v in parts.items()}


def net_per_acre(cond="normal"):
    sp = crop_split()
    return sum(sp[k] * AM.net_rations_per_acre(k, cond) for k in sp)


class PlotRegister:
    """Settlement plot availability. Empty by default: no plot exists unless the GM or campaign data records it."""
    def __init__(self):
        self.plots = {}

    def record(self, pid, settlement, acres, landlord, conditions="none recorded", share=SHARE):
        self.plots[pid] = {"settlement": settlement, "cultivatedAcres": D(acres), "landlord": landlord, "conditions": conditions, "share": D(share), "occupants": {}}

    def free(self, pid):
        p = self.plots[pid]
        return p["cultivatedAcres"] - sum(p["occupants"].values())

    def allocate(self, pid, household, acres, eligible=True):
        acres = D(acres)
        if pid not in self.plots:
            return {"ok": False, "reason": "no such plot is recorded (default available plots: zero)"}
        if not eligible:
            return {"ok": False, "reason": "access conditions not met"}
        if acres <= 0:
            return {"ok": False, "reason": "acreage must be positive"}
        if acres > self.free(pid):
            return {"ok": False, "reason": f"double allocation refused: {q(self.free(pid), '0.01')} acres free of {q(self.plots[pid]['cultivatedAcres'], '0.01')}"}
        self.plots[pid]["occupants"][household] = self.plots[pid]["occupants"].get(household, D(0)) + acres
        return {"ok": True, "acres": str(acres)}


class EmploymentRegister:
    """Paid work. Empty by default: no employment exists unless the GM or campaign data records it."""
    def __init__(self):
        self.positions = {}

    def record(self, pid, source, positions, wage_bvu_day, days, available_from=0, expires=YEAR):
        self.positions[pid] = {"source": source, "positions": int(positions), "wage": D(wage_bvu_day), "days": D(days), "from": int(available_from), "expires": int(expires), "assigned": {}}

    def window_days(self, pid):
        p = self.positions[pid]
        return min(p["days"], D(max(0, p["expires"] - p["from"])) * USABLE / YEAR)

    def take(self, pid, member):
        if pid not in self.positions:
            return {"ok": False, "reason": "no such position is recorded (default paid work: zero)"}
        p = self.positions[pid]
        if len(p["assigned"]) >= p["positions"] and member not in p["assigned"]:
            return {"ok": False, "reason": "no open position"}
        p["assigned"][member] = True
        return {"ok": True}


def equal_allocation(available, requirements):
    """Equal shares capped at each member's requirement; what a capped member leaves over is shared among the others; exact decimals."""
    alloc = {m: D(0) for m in requirements}
    open_ = dict(requirements)
    left = D(available)
    while open_ and left > 0:
        share = left / len(open_)
        capped = {m: r for m, r in open_.items() if r - alloc[m] <= share}
        if not capped:
            for m in open_:
                alloc[m] += share
            left = D(0)
            break
        for m in capped:
            give = open_[m] - alloc[m]
            alloc[m] += give
            left -= give
            del open_[m]
    return {m: fl(v) for m, v in alloc.items()}


def cycle(h, plots=None, jobs=None, owned_acres=D(0), tenant_plot=None, tenant_acres=D(0), assignments=None, cond="normal", price=None, market_stock=D(0),
          opening_store=D(0), opening_money=D(0), distribution=None, reserve_target=D(0)):
    """One year of the ten-step household cycle. Returns every step and the conservation checks."""
    plots = plots or PlotRegister()
    jobs = jobs or EmploymentRegister()
    assignments = assignments or {}
    errors, notes = [], []
    members = h["members"]
    workers = [m for m in members if members[m].get("worker")]
    persons = len(members)
    reqs = {m: D(members[m].get("requirement", YEAR)) for m in members}
    need = sum(reqs.values())
    # 2. land, stock, employment
    own = D(owned_acres)
    ten_acres = D(0)
    obligation_share = D(0)
    if tenant_plot:
        if h["name"] in plots.plots[tenant_plot]["occupants"]:
            ten_acres = plots.plots[tenant_plot]["occupants"][h["name"]]
            obligation_share = plots.plots[tenant_plot]["share"]
        else:
            errors.append(f"{h['name']} holds no allocation on plot {tenant_plot}")
    acres = own + ten_acres
    # 3. non-overlapping labor
    valid = {}
    for m, a in assignments.items():
        total = CHORES + sum(D(v) for k, v in a.items() if k != "job")
        if m not in workers:
            errors.append(f"{m} is not a declared working member")
        elif total > USABLE:
            errors.append(f"{m} assigned {q(total)} days against {USABLE} usable days: overlapping time rejected")
        else:
            valid[m] = {k: (D(v) if k != "job" else v) for k, v in a.items()}
    # 4. production from completed work
    sp = crop_split()
    byCrop = {k: acres * sp[k] for k in sp}
    req_q = AM.labor_by_quarter(byCrop) if acres > 0 else {i: D(0) for i in range(1, 5)}
    required = sum(req_q.values())
    field_members = [m for m, a in valid.items() if D(a.get("field", 0)) > 0]
    completed = sum(D(a.get("field", 0)) for a in valid.values())
    peak_req = max(req_q.values())
    peak_cap = QCAP * len(field_members)
    if required > 0:
        frac = min(D(1), completed / required, (peak_cap / peak_req) if peak_req > 0 else D(1))
    else:
        frac = D(0)
    prod_by = {k: AM.net_rations_per_acre(k, cond) * byCrop[k] * frac for k in byCrop}
    own_share = (own / acres) if acres > 0 else D(0)
    ten_share = (ten_acres / acres) if acres > 0 else D(0)
    production = sum(prod_by.values())
    # 5. tenant obligation: the stated share of the net rations actually harvested on the tenant acres, in kind
    tenant_harvest = production * ten_share
    obligation = tenant_harvest * obligation_share
    # 6. wages
    wages = D(0)
    paid_days = D(0)
    for m, a in valid.items():
        jid = a.get("job")
        days = D(a.get("paid", 0))
        if days > 0:
            if not jid or not jobs.take(jid, m)["ok"]:
                errors.append(f"{m}: paid days assigned with no recorded position: no wage")
                continue
            ok_days = min(days, jobs.window_days(jid))
            if ok_days < days:
                notes.append(f"{m}: {q(days - ok_days)} paid days fall outside the position's days or expiry and earn nothing")
            wages += ok_days * jobs.positions[jid]["wage"]
            paid_days += ok_days
    money = D(opening_money) + wages
    # 7. purchase at the applicable catalogue price
    if price is None:
        purchased, spent = D(0), D(0)
        if money > 0:
            notes.append("no applicable catalogue price: purchase not made (missing value flagged)")
    else:
        purchased = fl(min(money / D(price), D(market_stock)))
        spent = purchased * D(price)
    # 8. allocate food
    available = D(opening_store) + production - obligation + purchased
    if distribution:
        total_decl = sum(D(v) for v in distribution.values())
        if total_decl > available:
            errors.append("declared distribution exceeds the food available: rejected, equal allocation applies")
            alloc = equal_allocation(available, reqs)
        else:
            alloc = {m: min(reqs[m], D(distribution.get(m, 0))) for m in reqs}
    else:
        alloc = equal_allocation(available, reqs)
    eaten = sum(alloc.values())
    remaining = available - eaten
    # 9. existing consequences (F20 counters), food spread evenly through the year
    cons = {}
    for m in members:
        sup = alloc[m] / YEAR
        cons[m] = {"rationsAllocated": q(alloc[m]), "perDay": q(sup, "0.001"), "standard": AR.food_counter([sup] * YEAR, "standard")["dayReached"], "advanced": AR.food_counter([sup] * YEAR, "advanced")["dayReached"]}
    # 10. carry forward
    closing = remaining * (1 - CARRY)
    unmet = need - eaten
    checks = {"foodConserved": D(opening_store) + production - obligation + purchased == eaten + remaining, "productionSplit": production == tenant_harvest + production * own_share or acres == 0,
              "obligationOnNetOnly": obligation == tenant_harvest * obligation_share, "noNegative": min(available, closing, unmet, money - spent) >= 0,
              "unmetNeverDebt": True, "obligationZeroWithoutHarvest": production > 0 or obligation == 0}
    return {"household": h["name"], "persons": persons, "workers": len(workers), "need": q(need), "ownedAcres": q(own, "0.01"), "tenantAcres": q(ten_acres, "0.01"), "heldAcresIfFallow": q(acres * AM.FALLOW, "0.01"),
            "requiredFieldDays": q(required), "completedFieldDays": q(completed), "workedFraction": q(frac, "0.001"), "production": q(production), "tenantHarvest": q(tenant_harvest),
            "tenantObligation": q(obligation), "retained": q(production - obligation), "wagesBVU": q(wages), "paidDays": q(paid_days), "purchasedRations": q(purchased), "spentBVU": q(spent),
            "moneyCarried": q(money - spent), "available": q(available), "eaten": q(eaten), "unmet": q(unmet), "surplusOverNeed": q(max(D(0), available - need)),
            "reservePlanningTarget": str(reserve_target), "reserveMetByStore": D(reserve_target) <= closing, "closingStore": q(closing), "carryLoss": q(remaining * CARRY),
            "members": cons, "errors": errors, "notes": notes, "checks": checks, "_closing": closing, "_money": money - spent}


def household(name, workers=("a", "b"), others=("c", "d")):
    m = {w: {"worker": True} for w in workers}
    m.update({o: {"worker": False} for o in others})
    return {"name": name, "members": m}


def public(r):
    return {k: v for k, v in r.items() if not k.startswith("_")}


def scenarios():
    S = {}
    # 1 owned land
    S["1 owned-land farming household"] = public(cycle(household("H1"), owned_acres=D(3), assignments={"a": {"field": 20, "maintenance": 30}, "b": {"field": 20, "maintenance": 30}}, reserve_target=D(300)))
    # 2 tenant
    reg = PlotRegister(); reg.record("P-T1", "Settlement", 5, "Landlord A")
    reg.allocate("P-T1", "H2", 4)
    S["2 tenant farming household"] = public(cycle(household("H2"), reg, tenant_plot="P-T1", assignments={"a": {"field": 25, "maintenance": 30}, "b": {"field": 25, "maintenance": 30}}))
    # 3 mixed
    jobs = EmploymentRegister(); jobs.record("J-1", "Settlement workshop", 1, 2, 150)
    S["3 mixed farming and wage household"] = public(cycle(household("H3"), jobs=jobs, owned_acres=D("2.2"), price=GRAIN_PRICE, market_stock=D(400),
                                                           assignments={"a": {"paid": 150, "job": "J-1"}, "b": {"field": 25, "maintenance": 60}}))
    # 4 landless employed
    jobs4 = EmploymentRegister(); jobs4.record("J-1", "Settlement workshop", 1, 2, 150)
    S["4 landless employed household"] = public(cycle(household("H4"), jobs=jobs4, price=GRAIN_PRICE, market_stock=D(400), assignments={"a": {"paid": 150, "job": "J-1"}, "b": {"maintenance": 60}}))
    # 5 landless unemployed
    S["5 landless unemployed household"] = public(cycle(household("H5"), price=GRAIN_PRICE, market_stock=D(400), assignments={"b": {"maintenance": 60}}))
    # 6 insufficient food: owned land, poor year
    S["6 household with insufficient food (poor year)"] = public(cycle(household("H6"), owned_acres=D(3), cond="unfavorable", assignments={"a": {"field": 20, "maintenance": 30}, "b": {"field": 20, "maintenance": 30}}))
    # 7 no available plots
    S["7 household with no available plots"] = {"allocation": PlotRegister().allocate("P-X", "H7", 2), "cycle": public(cycle(household("H7"), assignments={"a": {"maintenance": 60}}))}
    # 8 interrupted employment
    jobs8 = EmploymentRegister(); jobs8.record("J-1", "Settlement workshop", 1, 2, 150, 0, 100)
    S["8 household with interrupted employment"] = public(cycle(household("H8"), jobs=jobs8, price=GRAIN_PRICE, market_stock=D(400), assignments={"a": {"paid": 150, "job": "J-1"}, "b": {"maintenance": 60}}))
    # 9 inadequate agricultural labor
    S["9 household with inadequate agricultural labor"] = public(cycle(household("H9"), owned_acres=D(3), assignments={"a": {"field": 10, "maintenance": 30}, "b": {"maintenance": 30}}))
    # 10 tenant crop failure and zero harvest
    reg10 = PlotRegister(); reg10.record("P-T1", "Settlement", 5, "Landlord A"); reg10.allocate("P-T1", "H10", 4)
    S["10 tenant household, crop failure"] = public(cycle(household("H10"), reg10, tenant_plot="P-T1", cond="failure", assignments={"a": {"field": 25, "maintenance": 30}, "b": {"field": 25, "maintenance": 30}}))
    S["10b tenant household, no harvest (no field work)"] = public(cycle(household("H10"), reg10, tenant_plot="P-T1", assignments={"a": {"maintenance": 30}, "b": {"maintenance": 30}}))
    # 11 competing households
    reg11 = PlotRegister(); reg11.record("P-T1", "Settlement", 5, "Landlord A")
    S["11 multiple households, one plot"] = {"first": reg11.allocate("P-T1", "H11a", 4), "second": reg11.allocate("P-T1", "H11b", 4), "secondSmaller": reg11.allocate("P-T1", "H11b", 1), "third": reg11.allocate("P-T1", "H11c", "0.5"),
                                           "occupied": {k: str(v) for k, v in reg11.plots["P-T1"]["occupants"].items()}, "free": str(reg11.free("P-T1"))}
    # 13 owner and tenant together: the share falls on the tenant acres' harvest only
    reg13 = PlotRegister(); reg13.record("P-T1", "Settlement", 5, "Landlord A"); reg13.allocate("P-T1", "H13", 2)
    S["13 household with owned and tenant land"] = public(cycle(household("H13"), reg13, owned_acres=D(1), tenant_plot="P-T1", assignments={"a": {"field": 25, "maintenance": 30}, "b": {"field": 25, "maintenance": 30}}))
    # 14 seller stock limits a purchase
    jobs14 = EmploymentRegister(); jobs14.record("J-1", "Settlement workshop", 1, 2, 150)
    S["14 landless employed, seller holds 100 rations"] = public(cycle(household("H14"), jobs=jobs14, price=GRAIN_PRICE, market_stock=D(100), assignments={"a": {"paid": 150, "job": "J-1"}, "b": {"maintenance": 60}}))
    # 12 overlapping assignments
    S["12 overlapping time assignments"] = public(cycle(household("H12"), owned_acres=D(3), assignments={"a": {"field": 200, "paid": 100, "job": "J-1"}, "b": {"field": 20, "maintenance": 30}}))
    return S


def two_cycles():
    """Cycle 2 starts from cycle 1's closing store and money only: nothing is counted twice."""
    h = household("H1")
    a = {"a": {"field": 20, "maintenance": 30}, "b": {"field": 20, "maintenance": 30}}
    c1 = cycle(h, owned_acres=D(3), assignments=a)
    c2 = cycle(h, owned_acres=D(3), assignments=a, opening_store=c1["_closing"], opening_money=c1["_money"])
    return {"cycle1": {"production": c1["production"], "closingStore": c1["closingStore"], "unmet": c1["unmet"]}, "cycle2": {"production": c2["production"], "available": c2["available"], "closingStore": c2["closingStore"], "unmet": c2["unmet"]},
            "rule": "opening store of a cycle is the previous closing store after the 10% carry loss; unmet food is not carried as a debt; production is counted only in its own cycle"}


def explicit_distribution():
    h = household("H1")
    r = cycle(h, owned_acres=D("1.5"), assignments={"a": {"field": 20, "maintenance": 30}, "b": {"field": 20, "maintenance": 30}}, distribution={"a": 365, "b": 365, "c": 100, "d": 0})
    e = cycle(h, owned_acres=D("1.5"), assignments={"a": {"field": 20, "maintenance": 30}, "b": {"field": 20, "maintenance": 30}})
    return {"declared": {m: v["rationsAllocated"] for m, v in public(r)["members"].items()}, "equalDefault": {m: v["rationsAllocated"] for m, v in public(e)["members"].items()},
            "available": r["available"]}


def day_basis():
    prod = USABLE - CHORES
    return {"usableDays": str(USABLE), "choresPerWorker": q(CHORES), "productiveDaysPerWorker": q(prod), "maintenanceHouseholdDays": str(MAINT),
            "maxPaidDaysOneWorkerNoOtherTime": q(prod), "level1PaidYearAtProductiveDays": q(prod * WAGE[1]), "rationsAtGrain": q(prod * WAGE[1] / GRAIN_PRICE),
            "dr04AssumedPaidDays": str(USABLE), "dr04Level1Year": q(USABLE * WAGE[1]), "overstatementFactor": q(USABLE / prod, "0.01"),
            "farmReturnPerWorkerYearOverWageAt266": "14.5", "farmReturnPerWorkerYearOverWageAtProductiveDays": q(sum(w * AM.net_rations_per_acre(k) for k, w in AM.MIX.items()) / sum(w * AM.field_days_per_acre(k) for k, w in AM.MIX.items()) / WAGE[1])}


def verification_188():
    deficit = D(1460) - USABLE * WAGE[1] / GRAIN_PRICE
    ration_share = 1 / sum(AM.MIX[k] / AM.net_rations_per_acre(k) for k in AM.MIX)
    acre_share = sum(AM.MIX[k] * AM.net_rations_per_acre(k) for k in AM.MIX)
    return {"deficit": q(deficit, "1"), "acresRationShare": q(deficit / ration_share, "0.01"), "acresAcreShare": q(deficit / acre_share, "0.01"), "paidDaysAssumed": str(USABLE),
            "feasibleUnderSharedBudget": False, "why": "266 paid days leave no time for the F20A household share (106.4 days) or the farmer's own work"}


def build():
    return {"scenarios": scenarios(), "twoCycles": two_cycles(), "explicitDistribution": explicit_distribution(), "dayBasis": day_basis(), "verification188": verification_188(),
            "cycleOrder": ["1 members and needs", "2 land, stock and employment", "3 non-overlapping labor", "4 production from completed work", "5 tenant obligation", "6 wages", "7 purchase at catalogue price",
                           "8 allocate food", "9 existing shortage consequences", "10 carry forward"],
            "unchanged": "no yield, ration, acreage multiplier, wage, price, share, rent or kit value is altered; no plot, job, aid or food entitlement is created"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
