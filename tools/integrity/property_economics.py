#!/usr/bin/env python3
"""Property economics procedures (PROPOSED, author decisions of 2026-12-09): RF-57/98 building materials, RF-99 Core lease accounting (Option B),
RF-100 building repair by condition step, RF-101 vacant residence upkeep. Creates no price, rate or percentage: every input is read from
property_valuation.py, construction_ladder.py and construction_crew.py, or is supplied by the caller from a recorded source.
Usage: python3 -I tools/integrity/property_economics.py
"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import property_valuation as PV
import construction_ladder as CL
import construction_crew as CC

CONDITIONS = ("usable", "degraded", "unusable", "destroyed")   # F22C 3 steps plus the recorded loss of the structure
REPAIR_SHARE = {"degraded": D("0.25"), "unusable": D("0.50")}  # DESIGN-NOTES 7.4 Repairs (a quarter, half of the making labor) extended to buildings by condition step
LEVEL_OF_SCALE = {s: v[2] for s, v in {**CL.LADDER_APPROVED, **CL.LADDER_PROPOSED}.items()}


def q(x, p="0.01"):
    return str(D(x).quantize(D(p), rounding=ROUND_HALF_UP))


def building_value(era, name, materials=None):
    """RF-57: replacement value = construction labor value + recorded material quantities x approved unit values.
    `materials` is a list of {"quantity": n, "unitValue": v}; a missing list, or any line without an approved unit value, gives a labor-only floor.
    Missing materials are never treated as zero cost and no default ratio of labor is ever substituted."""
    hours, level, labor = PV.replacement_labor(era, name)
    missing = []
    total = D(0)
    if not materials:
        missing.append("no recorded material list")
    else:
        for i, line in enumerate(materials):
            if line.get("unitValue") is None or line.get("quantity") is None:
                missing.append(f"line {i + 1}: no approved unit value or quantity")
            else:
                total += D(str(line["quantity"])) * D(str(line["unitValue"]))
    if missing:
        return {"era": era, "facility": name, "laborValue": str(labor), "valuation": "labor-only floor", "floor": str(labor), "replacementValue": None, "materialsValue": None, "materialsUnavailable": missing}
    return {"era": era, "facility": name, "laborValue": str(labor), "valuation": "replacement value", "floor": str(labor), "replacementValue": q(labor + total, "1"), "materialsValue": q(total), "materialsUnavailable": []}


def core_monthly_remainder(era, income, lifestyle, debt, ordinary_residence_rent=None, exceptional_not_included=0):
    """RF-99 Option B: Core ordinary housing, rent and utilities are inside the F18A lifestyle. An ordinary residential lease is recorded and charges nothing
    more. Only an exceptional obligation explicitly not included in the lifestyle is charged, once. Signal Lost and Dead Zone have no fixed lifestyle."""
    if era != "Core":
        return {"era": era, "fixedLifestyle": False, "remainder": None, "note": "F18A section 4: no fixed lifestyle cost outside Core"}
    remainder = D(income) - D(lifestyle) - D(debt) - D(exceptional_not_included)
    return {"era": era, "fixedLifestyle": True, "remainder": q(remainder), "ordinaryRentRecorded": None if ordinary_residence_rent is None else str(ordinary_residence_rent), "ordinaryRentCharged": "0", "exceptionalCharged": q(exceptional_not_included)}


def event_condition(before, stated_after):
    """RF-100: a damage event must state the resulting condition explicitly; it can never improve it."""
    if stated_after not in CONDITIONS:
        raise ValueError("a damage event must state a resulting condition: usable, degraded, unusable or destroyed")
    if before not in CONDITIONS or CONDITIONS.index(stated_after) < CONDITIONS.index(before):
        raise ValueError("an event cannot improve condition")
    return stated_after


def repair(era, name, condition, parts=None, curing_material=False):
    """RF-100: repair labor is a quarter (degraded to usable) or half (unusable to usable) of the building's construction hours, read at the era-adjusted hours;
    the repair project is placed on the ladder by its own hours (scale, crew maximum, competency); a destroyed structure is rebuilt by the existing construction procedure.
    Parts are recorded quantities x approved unit values; an unvalued part is reported, never zero, and never a share of the whole takeoff."""
    hours, level, labor = PV.replacement_labor(era, name)
    cure = CC.CURING_DAYS[CC.FACILITY_CURING[name]]
    out = {"era": era, "facility": name, "condition": condition, "constructionHours": str(hours), "countsTowardRoutineHours": False, "backlogChange": "0",
           "salvageAwarded": False}
    if condition == "usable":
        out.update({"repair": None, "note": "no repair needed"})
        return out
    if condition == "destroyed":
        sc = CL.scale_for(hours)
        crew = CL.crew_max_for_scale(sc)
        out.update({"repair": "impossible", "route": "reconstruction by the existing construction procedure (F22D)", "reconstructionHours": str(hours), "scale": sc, "crewMax": crew,
                    "requiredLevel": LEVEL_OF_SCALE[sc], "elapsedDays": str(CC.elapsed_days(hours, crew, cure)), "materials": "recorded rebuild materials; no recoverable materials awarded automatically"})
        return out
    share = REPAIR_SHARE[condition]
    h = (hours * share).quantize(D("1"))
    sc = CL.scale_for(h)
    crew = CL.crew_max_for_scale(sc)
    days = CC.elapsed_days(h, crew, cure if curing_material else 0)
    unvalued = []
    value = D(0)
    for i, p in enumerate(parts or []):
        if p.get("unitValue") is None:
            unvalued.append(f"part {i + 1}")
        else:
            value += D(str(p["quantity"])) * D(str(p["unitValue"]))
    out.update({"repairShare": str(share), "repairHours": str(h), "scale": sc, "crewMax": crew, "requiredLevel": LEVEL_OF_SCALE[sc], "elapsedDays": str(days),
                "laborValue": q(h / 8 * PV.blended(era if era == "Dead Zone" else "Core", level), "1"), "partsValue": None if (unvalued or not parts) else q(value),
                "partsUnvalued": unvalued if parts else ["no recorded parts list"], "resultingCondition": "usable"})
    return out


def vacant_upkeep(era, name, unoccupied_days, days_in_year=365):
    """RF-101: the household exemption applies only while an eligible single household occupies the residence. For the unoccupied part of the maintenance year the
    owner or controlling organization funds F22C 2 requirement R pro rata (R x unoccupied days / days in the year); no household allowance is charged to an absent household."""
    hours, level, _ = PV.replacement_labor(era, name) if era != "Signal Lost" else (None, None, None)
    if era == "Signal Lost":
        base = CL.rows()[name]
        hours = (D(base["laborHours"]) * CC.ERA_FACTOR[era]).quantize(D("1"))
    r = (D(hours) * D("0.10")).quantize(D("1"))
    due = (r * D(unoccupied_days) / D(days_in_year)).quantize(D("1"), rounding=ROUND_HALF_UP)
    return {"era": era, "facility": name, "constructionHours": str(hours), "R": str(r), "unoccupiedDays": unoccupied_days, "ownerFundedHours": str(due), "fundedBy": "owner or controlling organization",
            "householdAllowanceChargedToAbsentHousehold": False, "newDeteriorationSchedule": False, "appliesSections": "F22C 2 to 4"}


def build():
    houses = {e: building_value(e, "family house") for e in ("Core", "Signal Lost", "Dead Zone")}
    return {
        "buildingValue": {"noList": houses,
                          "withApprovedLine": building_value("Dead Zone", "family house", [{"quantity": 100, "unitValue": 2}]),
                          "withUnvaluedLine": building_value("Dead Zone", "family house", [{"quantity": 100, "unitValue": 2}, {"quantity": 1500, "unitValue": None}])},
        "coreTenant": core_monthly_remainder("Core", 3800, 2600, 300, ordinary_residence_rent="82.58"),
        "coreTenantQuotedRent": core_monthly_remainder("Core", 3800, 2600, 300, ordinary_residence_rent=1200),
        "coreExceptional": core_monthly_remainder("Core", 3800, 2600, 300, exceptional_not_included=400),
        "signalLostNoLifestyle": core_monthly_remainder("Signal Lost", 3800, 2600, 300),
        "deadZoneNoLifestyle": core_monthly_remainder("Dead Zone", 0, 0, 0),
        "repair": {e: {c: repair(e, "family house", c) for c in ("degraded", "unusable", "destroyed")} for e in ("Core", "Signal Lost", "Dead Zone")},
        "vacantUpkeep": {e: vacant_upkeep(e, "family house", 365) for e in ("Core", "Signal Lost", "Dead Zone")},
        "vacantPartYear": vacant_upkeep("Dead Zone", "family house", 146),
    }


if __name__ == "__main__":
    json.dump(build(), sys.stdout, indent=1)
    print()
