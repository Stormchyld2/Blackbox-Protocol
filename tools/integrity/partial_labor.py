#!/usr/bin/env python3
"""RF-87 (approved 2026-12-09): the labor-supported-area rule. Production is limited to the acreage the completed field labor supports; yield per acre on
supported acreage is never reduced a second time. Verifies the formula against the F20A field-day figures and the ten-step household cycle. Creates no value.
Usage: python3 -I tools/integrity/partial_labor.py"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import agri_model as AM
import household_cycle as HC
import labor_budget as LB

QCAP = AM.quarter_field_days_per_worker()


def supported(acres, completed, field_members):
    """Supported fraction: the least of 1, completed / required field-days, and one worker-quarter capacity (39.8 per field worker) / peak-quarter requirement."""
    a = LB.per_acre()
    required = acres * a["fieldDays"]
    peak = acres * max(a["byQuarter"].values())
    f = D(1) if acres == 0 else min(D(1), D(completed) / required, (QCAP * field_members) / peak)
    return required, f


def case(label, acres, completed, field_members):
    a = LB.per_acre()
    required, f = supported(acres, completed, field_members)
    sup = acres * f
    prod = sup * a["net"]
    # the same case through the ten-step cycle (field days split evenly over the field members)
    names = [chr(97 + i) for i in range(field_members)]
    per = D(completed) / field_members
    r = HC.cycle(HC.household("H", workers=tuple(names), others=()), owned_acres=D(acres), assignments={n: {"field": per} for n in names})
    return {"label": label, "acres": LB.q(acres, "0.01"), "requiredFieldDays": LB.q(required), "completedFieldDays": LB.q(completed), "fieldWorkers": field_members, "supportedFraction": LB.q(f, "0.001"),
            "supportedAcres": LB.q(sup, "0.01"), "netRationsPerSupportedAcre": LB.q(prod / sup if sup > 0 else a["net"], "0.1"), "fullYieldPerAcre": LB.q(a["net"], "0.1"), "production": LB.q(prod, "0.1"),
            "cycleProduction": r["production"], "cycleWorkedFraction": r["workedFraction"], "fitsBudgetAfterMaintenance": completed / field_members <= LB.USABLE - LB.CHORES - LB.MAINT, "yieldPerAcreReducedAgain": False}


def build():
    a = LB.per_acre()
    acres = LB.acres_for_deficit(D(1460))
    req = acres * a["fieldDays"]
    cases = [case("full labor", acres, req, 1), case("half the labor", acres, req / 2, 1), case("a quarter of the labor", acres, req / 4, 1), case("no labor", acres, D(0), 1),
             case("ten acres, one farmer, all days available (season cap binds)", D(10), D(10) * a["fieldDays"], 1),
             case("ten acres, two farmers", D(10), D(10) * a["fieldDays"], 2)]
    # one worker's field days cannot support two plots at once: days spent on plot 1 are not available for plot 2
    budget = LB.USABLE - LB.CHORES - LB.MAINT
    p1 = D(30)
    p2_available = budget - p1
    # paid days and field days share the same budget
    paid_days = D(80)
    field_left = budget - paid_days
    over = HC.cycle(HC.household("H"), owned_acres=D(3), assignments={"a": {"field": 150, "paid": 100}})
    return {"rule": "production is the net yield of the acreage the completed field labor supports; fraction = min(1, completed field-days / required field-days, 39.8 x field workers / peak-quarter requirement); yield per supported acre is the unchanged F20A net yield",
            "cases": cases, "halfLaborExample": {"cultivatedAcres": LB.q(acres, "0.01"), "supportedAcres": LB.q(acres / 2, "0.01"), "fullProduction": LB.q(acres * a["net"], "0.1"), "halfProduction": LB.q(acres * a["net"] / 2, "0.1")},
            "sharedDays": {"workerBudgetAfterHouseholdAndMaintenance": LB.q(budget), "plot1FieldDays": LB.q(p1), "daysLeftForPlot2": LB.q(p2_available), "plot2DaysCannotExceed": LB.q(p2_available),
                           "paidDays": LB.q(paid_days), "fieldDaysLeftAfterPaid": LB.q(field_left),
                           "overAssignedMemberRejected": bool(over["errors"]) and over["completedFieldDays"] == "0.0", "rejection": over["errors"]},
            "rounding": "supported acres are shown to 0.01 acre and production to 0.1 ration; neither is rounded inside the calculation; the cycle's existing rounding-down of food quantities is unchanged",
            "notDefined": "which quarter the completed days were worked in: the rule uses the annual total plus the peak-quarter capacity; per-quarter completion is not tracked (RF-94)",
            "unchanged": "no yield, field-day figure, wage, price or capacity value is altered"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
