#!/usr/bin/env python3
"""Reproduction for the RF-57/98, RF-99, RF-100 and RF-101 reconciliation report (noncanonical, proposals only, 2026-12-09).

Creates no value, rule or status: every input is read from property_valuation.py, construction_ladder.py, construction_crew.py and rent_reference_review.py.
Housing shares and damage levels below are ALTERNATIVES for the author to choose from, not adopted figures. Usage: python3 -I tools/integrity/rf57_99_100_101_scenarios.py
"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import property_valuation as PV
import construction_ladder as CL
import construction_crew as CC


def q(x, p="0.01"):
    return str(D(x).quantize(D(p), rounding=ROUND_HALF_UP))


def materials_readings():
    """RF-57/98: the same Dead Zone family house (1525 BVU labor) under each supported reading of the material basis."""
    _, _, labor = PV.replacement_labor("Dead Zone", "family house")
    life, ret = D(40), PV.OWNER_RETURN
    readings = [
        ("labor only (floor, F22G 4 as written)", D(0)),
        ("F22G 2 sensitivity: materials = 50% of labor (illustration only)", labor * D("0.5")),
        ("7.4 aid applied to the building: materials = half of replacement value, so equal to labor", labor),
        ("F22H takeoff without building wire (Proposed, valuation held)", D(1800)),
        ("F22H takeoff with building wire (Proposed, valuation held)", D(3300)),
    ]
    out = []
    for name, m in readings:
        value = labor + m
        rent = value * (D(1) / life + ret)   # residence: no separate upkeep term (N-2)
        out.append({"reading": name, "labor": str(labor), "materials": q(m), "materialsPerLabor": q(m / labor), "replacementValue": q(value, "0.01"), "costRentPerYear": q(rent), "changeVsLaborOnly": q((rent / (labor * (D(1) / life + ret)) - 1) * 100, "0.1") + "%"})
    return out


def core_materials_reading():
    """The 7.4 algebra on Core dollars: shown only as a reading; Core has no material prices (RF-07), so it cannot be a valuation."""
    _, _, labor = PV.replacement_labor("Core", "family house")
    return {"laborValue": str(labor), "ifMaterialsEqualLabor": q(labor * 2, "1"), "costRentPerYearIfMaterialsEqualLabor": q(labor * 2 * (D(1) / 40 + PV.OWNER_RETURN)), "note": "no Core dollar material prices exist (RF-07)"}


LIFESTYLE = {"Poverty": 1400, "Modest": 2600, "Comfortable": 4200, "Affluent": 7500, "Top": 15000}


def housing_alternatives():
    """RF-99: lifestyle replacement alternatives. The shares are NOT in F18A and are shown only as alternatives."""
    rent = PV.rent("Core", "family house")
    monthly = D(rent["costRentPerYear"]) / 12
    out = {"f22gFamilyHouseCoreRentPerMonth": q(monthly), "shareOfModest": q(monthly / 2600 * 100, "0.1") + "%", "alternatives": {}}
    for share in ("0.25", "0.33", "0.40"):
        s = D(share)
        rows = {k: q(D(v) * s, "1") for k, v in LIFESTYLE.items()}
        scen = {}
        for label, r in (("rent below the housing component (F22G floor rent)", monthly), ("rent above the housing component ($1,200 quoted rent)", D(1200))):
            lifestyle = D(2600) - D(2600) * s + r
            scen[label] = {"lifestyleWithActualRent": q(lifestyle), "patrolOfficerRemainder": q(3800 - lifestyle - 300), "baselineRemainder": "900.00"}
        out["alternatives"][share] = {"housingComponentByStep": rows, "modestScenarios": scen}
    out["doubleChargeIfAddedOnTop"] = {"quotedRent1200": q(D(2600) + D(1200)), "patrolOfficerRemainder": q(3800 - 2600 - 1200 - 300)}
    return out


def repair_levels():
    """RF-100: items' 7.4 repair rule (a quarter of the making labor to restore degraded to usable, half for unusable to usable) applied to buildings by condition step."""
    out = {}
    for era in ("Core", "Signal Lost", "Dead Zone"):
        base = CL.rows()["family house"]["laborHours"]
        hours = (D(base) * CC.ERA_FACTOR[era]).quantize(D("1"))
        row = {"constructionHours": str(hours), "constructionScale": CL.scale_for(hours)}
        for lvl, share in (("minor", D("0.25")), ("major", D("0.50"))):
            h = (hours * share).quantize(D("1"))
            sc = CL.scale_for(h)
            crew = CL.crew_max_for_scale(sc)
            days = CC.elapsed_days(h, crew, 0)
            row[lvl] = {"hours": str(h), "scale": sc, "crewMax": crew, "elapsedDays": str(days), "requiredLevelAtRepairScale": {**CL.LADDER_APPROVED, **CL.LADDER_PROPOSED}[sc][2]}
        out[era] = row
    return out


def vacant_upkeep():
    """RF-101: the F22C section 2 requirement R (10% of construction hours) for the three small residences, owner-funded at the blended wage."""
    out = {}
    for era in ("Core", "Signal Lost", "Dead Zone"):
        row = {}
        for name in PV.SMALL_RESIDENCES:
            hours, level, _ = PV.replacement_labor(era, name) if era != "Signal Lost" else (None, None, None)
            if era == "Signal Lost":
                base = CL.rows()[name]
                hours = (D(base["laborHours"]) * CC.ERA_FACTOR[era]).quantize(D("1"))
                level = CL.LEVEL_NUM[base["requiredLevel"]]
            r = (D(hours) * D("0.10")).quantize(D("1"))
            wage = PV.blended("Core" if era != "Dead Zone" else "Dead Zone", level)
            row[name] = {"constructionHours": str(hours), "R_hours": str(r), "R_days": q(r / 8, "0.1"), "R_valueAtBlendedWage": q(r / 8 * wage, "1"), "unit": "BVU" if era == "Dead Zone" else "dollars"}
        out[era] = row
    return out


def build():
    return {"materialsReadings": materials_readings(), "coreMaterialsReading": core_materials_reading(), "housing": housing_alternatives(), "repair": repair_levels(), "vacantUpkeep": vacant_upkeep(),
            "notice": "alternatives and readings only; no value, rule or finding status is changed"}


if __name__ == "__main__":
    json.dump(build(), sys.stdout, indent=1)
    print()
