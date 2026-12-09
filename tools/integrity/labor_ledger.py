#!/usr/bin/env python3
"""RF-86 and RF-94 (2026-12-09): the shared labor budget applied to household affordability, and the quarterly labor ledger.

Reads only approved or already-implemented parameters: 266 usable worker-days a member (F20A), 40% household work charged to each working member (RF-93),
159.6 productive days left (all paid, field and other productive work draw on them), 60 household maintenance days (F20A), field-days by crop and quarter
(F20A crop labor and its quarter shares, as implemented in agri_model.labor_by_quarter), no field work in winter, 39.8 field-days a worker in a growing quarter,
the approved wage 2 BVU (level 1), the grain reference price, the 25% tenant share, and the labor-supported-area rule (RF-87). Creates no value, rate, yield,
calendar or multiplier. Quarter availability of a worker is the approved annual 159.6 divided by four (calendar arithmetic, not an agricultural calendar; see
the decision list).
Usage: python3 -I tools/integrity/labor_ledger.py"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import agri_model as AM
import labor_budget as LB
import partial_labor as PL

USABLE = LB.USABLE                      # 266
HOUSEHOLD_WORK = LB.CHORES              # 106.4 a working member (RF-93)
PRODUCTIVE = USABLE - HOUSEHOLD_WORK    # 159.6
MAINT = LB.MAINT                        # 60 a household
FIELD_CAP = LB.QCAP                     # F20A: about 40 (39.78) field-days a worker in each growing quarter
QAVAIL = FIELD_CAP                      # D-94C: no 39.9 convention; a quarter's ceiling is F20A's 39.78 (about 39.8)
RESIDUAL = PRODUCTIVE - 4 * FIELD_CAP   # D-94C: 0.48 day of the annual 159.6 that F20A's quarter figure does not reach; shown as its own line, never discarded
QUARTERS = (1, 2, 3, 4)
RES = "R"                               # ledger line for the displayed residual (annual capacity not assigned to a quarter)
W1 = LB.W1
PRICE = LB.PRICE
NEED_PERSON_YEAR = D(365)
TENANT_SHARE = LB.SHARE


def q(x, p="0.1"):
    return str(D(x).quantize(D(p)))


def acre_requirements(acres):
    """Required field-days by quarter for cultivated acres (F20A labor by quarter; winter has none)."""
    a = LB.per_acre()
    return {k: v * D(acres) for k, v in a["byQuarter"].items()}


def windows(acres):
    """Established seasonal requirements (D-94A): F20A fixes which quarter each kind of field work falls in. Planting is a spring (second quarter) requirement,
    tending spans spring and summer with no stated split, grain harvest is a summer requirement, potato and bean harvest an autumn requirement; winter has none.
    The crop labor figures and activity shares are F20A's; nothing is divided arbitrarily between quarters."""
    sp = LB.per_acre()["split"]
    plant = tend = D(0)
    harvest = {3: D(0), 4: D(0)}
    for crop, share in sp.items():
        days = AM.field_days_per_acre(crop) * share * D(acres)
        pl, te, ha = AM.CROPS[crop]["shares"]
        plant += days * pl
        tend += days * te
        harvest[AM.CROPS[crop]["harvestQuarter"]] += days * ha
    return [{"id": "plant", "quarters": (2,), "activity": "plant", "required": plant}, {"id": "tend", "quarters": (2, 3), "activity": "tend", "required": tend},
            {"id": "harvest in the third quarter (grain)", "quarters": (3,), "activity": "harvest", "required": harvest[3]},
            {"id": "harvest in the fourth quarter (potatoes and beans)", "quarters": (4,), "activity": "harvest", "required": harvest[4]}]


def on_time_plan(acres, completion=D(1)):
    """How a household that performs its work on time happens to spread it. F20A states no seasonal allocation of tending (D-94B not approved), so no split is
    declared: planting and grain harvest fall in their quarters, and tending is placed only as far as the quarter ceiling allows (spring first, the remainder in
    summer). That placement is arithmetic of the ceiling, not a rule; the requirement itself is the whole two-quarter window."""
    w = {x["id"]: x["required"] * D(completion) for x in windows(acres)}
    ids = list(w)
    plant, tend, grain, late = w[ids[0]], w[ids[1]], w[ids[2]], w[ids[3]]
    t2 = min(tend, max(D(0), FIELD_CAP - plant))
    return {1: {}, 2: {"plant": plant, "tend": t2}, 3: {"tend": tend - t2, "harvest": grain}, 4: {"harvest": late}}


def place(worker, field_by_q, other, paid):
    """Rows for one worker: field days first (by quarter and activity), then other productive days and paid days into the free capacity, winter first (the only
    quarter F20A fixes: no field work). The placement of other and paid days in a quarter is illustrative: the GM's employment record fixes real quarters."""
    acts = {k: (field_by_q.get(k) if isinstance(field_by_q.get(k), dict) else {"unspecified": field_by_q.get(k, D(0))}) for k in QUARTERS}
    tot = {k: sum(acts[k].values(), D(0)) for k in QUARTERS}
    free = {k: QAVAIL - tot[k] for k in QUARTERS}
    rows = {k: {"worker": worker, "quarter": k, "field": tot[k], "act": dict(acts[k]), "other": D(0), "paid": D(0)} for k in QUARTERS}
    rows[RES] = {"worker": worker, "quarter": RES, "field": D(0), "act": {}, "other": D(0), "paid": D(0)}
    free[RES] = RESIDUAL
    unplaced = {"other": D(0), "paid": D(0)}
    for kind, days in (("other", D(other)), ("paid", D(paid))):
        left = days
        for k in QUARTERS + (RES,):
            take = max(D(0), min(left, free[k]))
            rows[k][kind] += take
            free[k] -= take
            left -= take
        unplaced[kind] = left
    return [rows[k] for k in QUARTERS + (RES,)], unplaced


def reconcile(rows, declared_annual=None, household_work=None):
    """Checks one household ledger. rows: dicts with worker, quarter, field, other, paid. Returns totals and errors; annual totals are always sums of the quarters."""
    errors = []
    workers = {}
    for r in rows:
        w = workers.setdefault(r["worker"], {"quarters": {}, "field": D(0), "other": D(0), "paid": D(0)})
        t = r["field"] + r["other"] + r["paid"]
        qq = w["quarters"].setdefault(r["quarter"], D(0))
        w["quarters"][r["quarter"]] = qq + t
        for k in ("field", "other", "paid"):
            w[k] += r[k]
        if min(r["field"], r["other"], r["paid"]) < 0:
            errors.append(f"{r['worker']} Q{r['quarter']}: negative days")
        if r["quarter"] == RES and r["field"] > 0:
            errors.append(f"{r['worker']}: field days on the residual line")
        if r["quarter"] == 1 and r["field"] > 0:
            errors.append(f"{r['worker']} Q1: field work in winter")
        if r["field"] > FIELD_CAP + D("0.0001"):
            errors.append(f"{r['worker']} Q{r['quarter']}: field days {q(r['field'], '0.01')} exceed the growing-quarter limit {q(FIELD_CAP, '0.01')}")
    for name, w in workers.items():
        w["annual"] = w["field"] + w["other"] + w["paid"]
        for k, tot in w["quarters"].items():
            lim = RESIDUAL if k == RES else QAVAIL
            if tot > lim + D("0.0001"):
                errors.append(f"{name} {'residual line' if k == RES else 'Q' + str(k)}: {q(tot, '0.01')} days assigned against {q(lim, '0.01')} available")
        if w["annual"] > PRODUCTIVE + D("0.0001"):
            errors.append(f"{name}: {q(w['annual'], '0.01')} days assigned against {q(PRODUCTIVE)} productive days")
        if abs(sum(w["quarters"].values()) - w["annual"]) > D("0.0000001"):
            errors.append(f"{name}: annual total differs from the quarter sum")
    for name, hw in (household_work or {}).items():
        if D(hw) != HOUSEHOLD_WORK:
            errors.append(f"{name}: household work charged {q(hw)} days, it is charged once at {q(HOUSEHOLD_WORK)}")
    if declared_annual is not None:
        for name, d in declared_annual.items():
            if name in workers and abs(D(d) - workers[name]["annual"]) > D("0.005"):
                errors.append(f"{name}: declared annual total {d} differs from the quarter records {q(workers[name]['annual'], '0.01')}")
    return workers, errors


def check_production(acres, done_act, field_workers, claimed):
    """Production above what the completed labor supports is refused (RF-87, D-94A)."""
    f = supported(acres, done_act, field_workers)["_f"]
    allowed = D(acres) * LB.per_acre()["net"] * f
    return [] if D(claimed) <= allowed + D("0.05") else [f"claimed production {q(claimed)} exceeds the {q(allowed)} the completed labor supports"]


def completion_by_quarter(rows):
    out = {k: D(0) for k in QUARTERS}
    for r in rows:
        out[r["quarter"]] += r["field"]
    return out


def completion_by_activity(rows):
    out = {k: {} for k in QUARTERS}
    for r in rows:
        for a, v in r.get("act", {}).items():
            out[r["quarter"]][a] = out[r["quarter"]].get(a, D(0)) + v
    return out


def supported(acres, done_act, field_workers):
    """Supported area. D-94A (approved 2026-12-09 with qualifications): field labor counts in the quarter it is performed; a day performed after the quarters of its
    requirement credits nothing earlier; the supported fraction is the least completion across the established requirement windows (quarters with no requirement
    never reduce it), limited by the peak-quarter field capacity (RF-87). The RF-87 annual fraction is kept for comparison; the least window completion never
    exceeds it. No yield penalty is applied to acreage the fraction excludes."""
    ws = windows(acres)
    done_q = {k: sum(done_act.get(k, {}).values(), D(0)) for k in QUARTERS}
    required = sum((w["required"] for w in ws), D(0))
    done = sum(done_q.values(), D(0))
    credited = []
    for w in ws:
        c = sum((done_act.get(k, {}).get(w["activity"], D(0)) for k in w["quarters"]), D(0))
        credited.append(min(c, w["required"]))
    fr = [(c / w["required"]) if w["required"] > 0 else None for c, w in zip(credited, ws)]
    bound = min((v for v in fr if v is not None), default=D(1))
    peak = max(acre_requirements(acres).values()) if acres > 0 else D(0)
    cap = D(1) if peak <= 0 else (FIELD_CAP * field_workers) / peak
    annual = D(1) if acres == 0 else min(D(1), done / required, cap)
    f = D(1) if acres == 0 else min(bound, cap)
    shortfall = sum((w["required"] - c for c, w in zip(credited, ws)), D(0))
    late = min(shortfall, done - sum(credited, D(0))) if shortfall > 0 else D(0)
    return {"windows": [{"window": w["id"], "quarters": list(w["quarters"]), "required": q(w["required"], "0.01"), "credited": q(c, "0.01"), "remaining": q(w["required"] - c, "0.01"), "completion": q(v, "0.001")}
                        for w, c, v in zip(ws, credited, fr)],
            "completedByQuarter": {str(k): q(v, "0.01") for k, v in done_q.items()}, "requiredTotal": q(required, "0.01"), "completedTotal": q(done, "0.01"), "creditedTotal": q(sum(credited, D(0)), "0.01"),
            "supportedFraction": q(f, "0.001"), "supportedAcres": q(D(acres) * f, "0.01"), "annualRuleFraction": q(annual, "0.001"), "lateCreditDaysUnderAnnualRule": q(late, "0.01"), "_f": f}


def household(label, persons, workers, acres_cult, acres_avail, employment_days, tenant=False, plan=None, note=""):
    """workers: list of {name, other, paid, field_share}; field days follow the on-time plan unless plan (completed days by quarter and activity) is given."""
    a = LB.per_acre()
    plan = plan if plan is not None else on_time_plan(acres_cult)
    fw = [w for w in workers if w.get("field_share", 0) > 0]
    rows, unplaced, notes = [], {}, []
    for w in workers:
        share = D(w.get("field_share", 0))
        by_q = {k: {act: v * share for act, v in plan[k].items()} for k in QUARTERS}
        r, un = place(w["name"], by_q, w.get("other", 0), w.get("paid", 0))
        rows += r
        unplaced[w["name"]] = un
    ws, errors = reconcile(rows)
    for n, un in unplaced.items():
        for k, v in un.items():
            if v > D("0.0001"):
                errors.append(f"{n}: {q(v, '0.01')} {k} days do not fit in the quarters")
    paid = sum(w["paid"] for w in ws.values())
    if paid > D(employment_days) + D("0.0001"):
        errors.append(f"paid days {q(paid)} exceed the recorded employment {q(employment_days)}")
    done_a = completion_by_activity(rows)
    sup = supported(acres_cult, done_a, len(fw)) if acres_cult > 0 else {"supportedFraction": "1.000", "supportedAcres": "0.00", "_f": D(1), "windows": [], "completedByQuarter": {}, "requiredTotal": "0.00", "completedTotal": "0.00",
                                                                    "creditedTotal": "0.00", "annualRuleFraction": "1.000", "lateCreditDaysUnderAnnualRule": "0.00"}
    if D(acres_cult) > D(acres_avail):
        errors.append(f"cultivated acres {q(acres_cult, '0.01')} exceed available acres {q(acres_avail, '0.01')}")
    prod = D(acres_cult) * a["net"] * sup["_f"]
    obligation = prod * TENANT_SHARE if tenant else D(0)
    wages = paid * W1
    bought = wages / PRICE
    need = D(persons) * NEED_PERSON_YEAR
    food = prod - obligation + bought
    allocated = sum(w["annual"] for w in ws.values())
    out = {"label": label, "note": note, "householdSize": persons, "eligibleWorkers": len(workers), "productiveDaysPerWorker": q(PRODUCTIVE), "householdWorkChargedPerWorker": q(HOUSEHOLD_WORK),
           "paidDays": q(paid), "agriculturalDays": q(sum(w["field"] for w in ws.values())), "otherProductiveDays": q(sum(w["other"] for w in ws.values())), "totalAllocatedLabor": q(allocated),
           "unallocatedProductiveDays": q(len(workers) * PRODUCTIVE - allocated), "employmentRecordDays": q(employment_days), "availableAcres": q(acres_avail, "0.01"), "cultivatedAcres": q(acres_cult, "0.01"),
           "supportedFraction": sup["supportedFraction"], "supportedAcres": sup["supportedAcres"], "supportedProductionNet": q(prod), "tenantObligation": q(obligation), "wageIncomeBVU": q(wages),
           "foodRequired": q(need), "foodProduced": q(prod - obligation), "foodPurchased": q(bought), "foodAvailable": q(food), "surplusOrDeficit": q(food - need),
           "workers": {n: {"annual": q(w["annual"], "0.01"), "field": q(w["field"], "0.01"), "other": q(w["other"], "0.01"), "paid": q(w["paid"], "0.01"),
                           "quarters": {str(k): q(v, "0.01") for k, v in sorted(w["quarters"].items(), key=lambda kv: str(kv[0]))}} for n, w in ws.items()},
           "quarterDetail": {k: v for k, v in sup.items() if k != "_f"}, "ledgerRows": [{"worker": r["worker"], "quarter": r["quarter"], "field": q(r["field"], "0.01"), "activities": {a: q(v, "0.01") for a, v in r.get("act", {}).items()}, "other": q(r["other"], "0.01"), "paid": q(r["paid"], "0.01")} for r in rows],
           "errors": errors, "withinBudget": not errors}
    out["_rows"] = rows
    return out


def acres_for(deficit, tenant=False):
    net = LB.per_acre()["net"]
    return max(D(0), D(deficit)) / net / ((1 - TENANT_SHARE) if tenant else 1)


def scenarios():
    a = LB.per_acre()
    out = {}
    emp = PRODUCTIVE   # illustrative GM employment record equal to the paid-day ceiling; the default record is zero (F20D 2)
    # 1 one worker, paid only: household work first, then the household's maintenance, the rest paid
    out["1 one-worker paid-only household"] = household("1", 4, [{"name": "A", "other": MAINT, "paid": PRODUCTIVE - MAINT}], D(0), D(0), emp,
                                                        note="one working member and three dependants; the 60 maintenance days come out of the same 159.6")
    # 2 two workers, paid only
    out["2 two-worker paid-only household"] = household("2", 4, [{"name": "A", "paid": PRODUCTIVE}, {"name": "B", "other": MAINT, "paid": PRODUCTIVE - MAINT}], D(0), D(0), emp * 2,
                                                        note="B carries the household's 60 maintenance days")
    # 3 farming only
    acres3 = acres_for(D(1460))
    out["3 farming-only household"] = household("3", 4, [{"name": "A", "field_share": D("0.5")}, {"name": "B", "field_share": D("0.5"), "other": MAINT}], acres3, acres3, D(0),
                                                note="land recorded for exactly the acreage that covers 1,460 rations; no paid work is assumed")
    # 4 mixed
    paid4 = PRODUCTIVE
    deficit4 = D(1460) - paid4 * W1 / PRICE
    acres4 = acres_for(deficit4)
    out["4 mixed paid employment and farming"] = household("4", 4, [{"name": "A", "paid": paid4}, {"name": "B", "field_share": D(1), "other": MAINT}], acres4, acres4, paid4,
                                                           note="A is paid the 159.6 days household work leaves; B farms the acreage that covers the rest and carries the maintenance")
    # 5 tenant
    acres5 = acres_for(D(1460), tenant=True)
    out["5 tenant farming household"] = household("5", 4, [{"name": "A", "field_share": D("0.5")}, {"name": "B", "field_share": D("0.5"), "other": MAINT}], acres5, acres5, D(0), tenant=True,
                                                  note="25% of the net harvest is delivered in kind (F20D); acreage is sized so the household keeps 1,460")
    # 6 insufficient acreage
    out["6 household with insufficient available acreage"] = household("6", 4, [{"name": "A", "field_share": D("0.5")}, {"name": "B", "field_share": D("0.5"), "other": MAINT}], D("1.5"), D("1.5"), D(0),
                                                                       note="the plot record offers 1.5 acres against the 2.59 needed; spare days stay unallocated because no employment is recorded")
    # 7 insufficient employment
    out["7 household with insufficient paid employment"] = household("7", 4, [{"name": "A", "paid": D(60)}, {"name": "B", "other": MAINT}], D(0), D(0), D(60),
                                                                     note="the GM's employment record offers 60 days; the rest of A's 159.6 days are not paid work")
    # 8 partial agricultural labor: half of every established requirement window is completed, on time
    out["8 household with partially completed agricultural labor"] = household("8", 4, [{"name": "A", "field_share": D("0.5")}, {"name": "B", "field_share": D("0.5"), "other": MAINT}], acres3, acres3, D(0),
                                                                               plan=on_time_plan(acres3, D("0.5")), note="half of the planting, tending and harvest requirements are completed in their own quarters (D-94A); the supported area is half")
    for v in out.values():
        v.pop("_rows", None)
    return out


# ---------------------------------------------------------------- RF-94 inventory
def seasonal_inventory():
    return {"defined": [
        "F20A 1: four quarters of the campaign year; winter has no field work; spring plants and tends; summer tends and harvests grain; autumn harvests potatoes and beans and stores",
        "F20A 1: about 40 field-days in each of the three growing quarters (39.8 on the 91-day quarter derivation) a working member",
        "F20A 2: field worker-days an acre by crop (7.0, 23.8, 14.8) and the activity shares (plant 30%, tend 20 to 30%, harvest 40 to 50%)",
        "F20A 3: condition multipliers apply to yield, not to labor",
        "RF-87 (approved): production is limited to the acreage the completed field labor supports; yield per supported acre is never reduced a second time",
        "F20D 2 and 11: each member's household work is charged once, paid, field and other days draw on the remaining 159.6, no day counts twice"],
        "implementedButNotInF20AText": [
        "agri_model.labor_by_quarter (peak-quarter capacity, RF-87) divides tending equally between spring and summer; this is a tool convention for the peak-quarter check only and is not approved (D-94B, S7); F20A states only 'tend 20 to 30%' and 'spring plants and tends; summer tends'",
        "harvest labor falls in the quarter of the crop's harvest (grain summer, potatoes and beans autumn)"],
        "missing": [
        {"id": "S1", "item": "deadline semantics: whether field days completed after the quarter in which an activity is required still count toward that activity (or toward earlier production)", "effect": "the approved annual rule credits late days; no rule fixes a deadline"},
        {"id": "S2", "item": "how a missed quarter affects the crop (lost area, lost yield or nothing); the only approved effect of missed labor is the supported-area rule on annual totals", "effect": "no seasonal yield penalty exists and none was invented"},
        {"id": "S3", "item": "crop-specific planting and harvest windows within a quarter", "effect": "none defined; the quarter is the finest unit"},
        {"id": "S4", "item": "how non-field productive days (paid, maintenance, crafting) are distributed over quarters", "effect": "not defined; the ledger takes the GM's assignment and checks only capacity"},
        {"id": "S5", "item": "quarterly availability of a member: F20A gives 39.8 for a 91-day quarter (four quarters sum to 159.1 days) while the annual figure is 159.6 for 365 days", "effect": "0.48 day a year (159.6 less four quarters of 39.78); D-94C: no 39.9 convention and no rounding rule; a quarter holds at most 39.78 days and the 0.48 is a separate displayed residual line that is neither discarded nor added to capacity"},
        {"id": "S6", "item": "whether unused days in one quarter carry to another", "effect": "no carry exists; the ledger does not allow it"},
        {"id": "S7", "item": "seasonal allocation of tending between spring and summer (D-94B not approved): F20A states 'tend 20 to 30%' and that spring plants and tends and summer tends, with no division", "effect": "no split, 50/50 or otherwise, is canonical; tending is one two-quarter window and the ledger fills spring up to the quarter ceiling and the rest in summer only as arithmetic"}],
        "decisions": {"D-94A": "approved 2026-12-09 with qualifications and implemented: labor counts in the quarter performed; supported fraction is the least completion across established requirement windows; quarters or periods with no requirement never reduce it; no equal quarterly requirement, calendar, multiplier or yield penalty is created", "D-94B": "NOT approved 2026-12-09: F20A does not establish an equal spring/summer tending split; no 50/50 or other percentage is introduced; the missing seasonal allocation rule stays an unresolved RF-94 dependency (S7)", "D-94C": "NOT approved as a convention 2026-12-09: 39.9 days a quarter is not canonical; annual productive budget 159.6, the 39.8 (39.78) field ceiling and no carry are kept; no new rounding convention; the 0.48 residual is displayed as its own line and reconciled, creating or discarding no capacity; quarterly allocations never exceed the annual budget"},
        "decisionProposals": [
        {"id": "D-94A", "question": "May field days completed after the quarter in which the work is required support earlier production?", "smallestProposal": "No: days count toward the quarter in which they are performed; supported fraction is the least quarter completion; no new number is needed because the per-quarter requirements already exist; deadlines and penalties stay undefined", "status": "unadopted, needs author decision"},
        {"id": "D-94B", "question": "Confirm the equal split of tending between spring and summer", "smallestProposal": "none", "status": "not approved; dependency S7 retained"},
        {"id": "D-94C", "question": "Confirm the quarterly availability convention", "smallestProposal": "none", "status": "not approved; 159.6 annual, 39.78 quarter ceiling, 0.48 residual displayed"}]}


def defects():
    """Deliberately defective ledgers; every one must be detected (the regression and mutation tests rely on this)."""
    row = lambda w, qq, field=0, other=0, paid=0: {"worker": w, "quarter": qq, "field": D(field), "other": D(other), "paid": D(paid)}
    out = {}
    out["266 paid days despite the 159.6-day limit"] = reconcile([row("A", k, paid="66.5") for k in QUARTERS])[1]
    out["household work charged twice"] = reconcile([row("A", 1, paid=10)], household_work={"A": 2 * HOUSEHOLD_WORK})[1]
    out["overlapping assignments in one quarter"] = reconcile([row("A", 2, field=30, paid=30)])[1]
    out["quarter total above availability"] = reconcile([row("A", 3, other=45)])[1]
    out["annual declared different from the quarters"] = reconcile([row("A", 1, paid=20), row("A", 2, paid=20)], declared_annual={"A": "100"})[1]
    out["winter field work"] = reconcile([row("A", 1, field=5)])[1]
    out["field days above the growing-quarter limit"] = reconcile([row("A", 2, field=40)])[1]
    out["residual line above 0.48 day"] = reconcile([row("A", RES, paid=2)])[1]
    out["field days on the residual line"] = reconcile([row("A", RES, field="0.2")])[1]
    out["paid days above the recorded employment"] = household("x", 4, [{"name": "A", "paid": D(60)}], D(0), D(0), D(10))["errors"]
    acres = D("2.59")
    out["unsupported agricultural production"] = check_production(acres, {1: {}, 2: {"plant": D(2)}, 3: {}, 4: {}}, 1, D("1460"))
    w = windows(acres)
    late = supported(acres, {1: {}, 2: {}, 3: {}, 4: {"harvest": sum((x["required"] for x in w), D(0))}}, 1)
    out["retroactive completion of seasonal work"] = ([f"{late['lateCreditDaysUnderAnnualRule']} late days would support earlier requirements under the annual rule"]
                                                      if D(late["lateCreditDaysUnderAnnualRule"]) > 0 and D(late["supportedFraction"]) == 0 else [])
    return {"detected": {k: bool(v) for k, v in out.items()}, "messages": out}


def late_credit_demo():
    acres = acres_for(D(1460))
    w = windows(acres)
    ids = [x["id"] for x in w]
    req = {x["id"]: x["required"] for x in w}
    total = sum(req.values(), D(0))
    cases = []
    catch = {1: {}, 2: {"plant": req[ids[0]] / 2}, 3: {"tend": req[ids[1]] / 2, "harvest": req[ids[2]] + D(3)}, 4: {"harvest": req[ids[3]] / 2}}
    for label, plan in (("on time", on_time_plan(acres)), ("half of every window on time", on_time_plan(acres, D("0.5"))),
                        ("half planted and tended, grain harvest over-done, half of the autumn harvest", catch),
                        ("all work done late (autumn harvest days only)", {1: {}, 2: {}, 3: {}, 4: {"harvest": total}}),
                        ("planting done in the fourth quarter instead of the second", {1: {}, 2: {"tend": req[ids[1]] / 2}, 3: {"tend": req[ids[1]] / 2, "harvest": req[ids[2]]}, 4: {"plant": req[ids[0]], "harvest": req[ids[3]]}})):
        sp = supported(acres, plan, 1)
        cases.append({"case": label, **{k: v for k, v in sp.items() if k != "_f"}})
    return cases


def affordability_inventory():
    g = LB.PRICE
    one = lambda days: W1 * D(days)
    return [
        {"id": "A1", "table": "DR-04 affordability analysis (food_affordability.py, DR04-FOOD-AFFORDABILITY-ANALYSIS and DZ-FOOD-AFFORDABILITY.proposed.json)", "was": "earnings = wage x 266 x employment share", "now": "wage x 159.6 x employment share", "level1": q(one(PRODUCTIVE), "0.01"), "previousLevel1": "532.00", "corrected": True},
        {"id": "A2", "table": "F20B section 3 results and section 4 scenarios 1 and 2 (wage_food_review.py)", "was": "level 1 earnings 532.00 (91.5% of one person's grain; 3.66 times for four)", "now": "319.20 (152.5%; 6.10 times)", "corrected": True},
        {"id": "A3", "table": "F22G affordability table and RF-59/RF-60 text (rent_reference_review.py)", "was": "earnings 532 to 3,192; level 1 combined 133.0%", "now": "319.2 to 1,915.2; level 1 combined 221.7% (level 2 no longer passes)", "corrected": True},
        {"id": "A4", "table": "household_production examples C and verification case", "was": "deficit 1,061; 1.84 acre-share acres; 399 rations bought", "now": "deficit 1,221; 2.12 acre-share (2.17 ration-share) acres; 239 bought", "corrected": True},
        {"id": "A5", "table": "F20C B1 and B2 worked examples", "was": "532 BVU, 266 rations, 665 of 1,460 (45.5%), 1.84 acres", "now": "319.2 BVU, 159.6 rations, 399 of 1,460 (27.3%), 2.12 acres; proposal still unapproved", "corrected": True},
        {"id": "A6", "table": "F22B lease validation: tenant labor days against usable days; paper-play E3 (property_valuation.py, lease_validation.py)", "was": "rent days divided by 266 usable days (45% for a house lease; 0.17 for the reference rent)", "now": "divided by 159.6 productive days (75%; 0.28); E3 stays PASS", "corrected": True},
        {"id": "A7", "table": "F20D 11-12 shared budget, scenarios and the 1.88-acre statement (labor_budget.py)", "was": "already on the shared budget", "now": "unchanged", "corrected": False},
        {"id": "A8", "table": "RF-70 comparison (DR-13, land_value_review.py, F22G 158, F20B farm return 14.5 times)", "was": "159.6 field-days against 266 paid days", "now": "not changed here; equal-days ratio 24.2 to 24.9 times is recorded in F20D 12; RF-70 stays blocking and separate", "corrected": False},
        {"id": "A9", "table": "property_valuation productive value of a workshop (stations x 266 days x wage)", "was": "a workstation operated 266 days", "now": "not a worker's household budget; a station can be staffed by several workers; not changed", "corrected": False}]


def rf70_effect():
    net_day = LB.per_acre()["net"] / LB.per_acre()["fieldDays"]
    return {"equalDayRatioNet": q(net_day / W1), "equalDayRatioTenant": q(net_day * (1 - TENANT_SHARE) / W1), "wageBudgetYear": q(PRODUCTIVE * W1), "paidDayCeilingChange": "266 to 159.6 lowers every wage-year figure to 60% (the 14.5 times figure compared 159.6 field-days with 266 paid days)",
            "effect": "the corrected paid-day ceiling does not change the per-day comparison (24.9 and 18.7 times); it removes the period mismatch that produced 14.5 and 10.9 times; the disparity is unchanged; RF-70 was accepted 2026-12-09 as an economic design decision (Option A: ratios compare the anchor value of physical output per field-day with the daily wage; they are not income, cash earnings or profit); no wage, yield, share, land value or price was changed"}


def conservation_checks():
    s = scenarios()
    rows = []
    for k, v in s.items():
        tot = D(v["paidDays"]) + D(v["agriculturalDays"]) + D(v["otherProductiveDays"])
        rows.append({"scenario": k, "total": v["totalAllocatedLabor"], "sumOfParts": q(tot), "withinBudget": v["withinBudget"], "eachWorkerWithin": all(D(w["annual"]) <= PRODUCTIVE for w in v["workers"].values())})
    return rows


def build():
    return {"authority": {"usableDays": str(USABLE), "householdWorkPerWorker": q(HOUSEHOLD_WORK), "productiveDays": q(PRODUCTIVE), "maintenanceDaysPerHousehold": str(MAINT), "quarterCeiling": q(QAVAIL, "0.01"), "residualDays": q(RESIDUAL, "0.01"),
                          "growingQuarterFieldLimit": q(FIELD_CAP, "0.01"), "level1Wage": str(W1), "grainBVUPerRation": q(PRICE, "0.0001"), "tenantShare": str(TENANT_SHARE),
                          "rule": "paid days + field days + other productive days <= 159.6 for each working member, and <= 39.78 in each quarter plus a displayed 0.48 residual line (no 39.9 convention); 39.8 field-days in a growing quarter, none in winter; the household work 106.4 is charged once per member; no day is counted twice; paid days exist only as the GM's employment record allows"},
            "inventory": affordability_inventory(), "scenarios": scenarios(), "lateCredit": late_credit_demo(), "seasonal": seasonal_inventory(), "defects": defects(), "rf70": rf70_effect(), "conservation": conservation_checks(),
            "unchanged": "no wage, yield, price, acreage productivity, annual labor budget, household-work percentage, land value, landlord share or construction cost is altered"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
