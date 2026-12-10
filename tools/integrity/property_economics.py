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
    due = (r * D(unoccupied_days) / D(days_in_year)).quantize(D("0.01"), rounding=ROUND_HALF_UP)   # exact pro rata: no whole-hour rounding, so one empty day still owes R / 365 (no minimum threshold)
    return {"era": era, "facility": name, "constructionHours": str(hours), "R": str(r), "unoccupiedDays": unoccupied_days, "ownerFundedHours": str(due), "fundedBy": "owner or controlling organization",
            "householdAllowanceChargedToAbsentHousehold": False, "newDeteriorationSchedule": False, "appliesSections": "F22C 2 to 4"}


def unoccupied_days(occupied_periods, days_in_year=365):
    """RF-101: actual unoccupied days of a maintenance year = days in the year minus the days covered by qualifying occupancy.
    Periods are (first day, last day) inclusive, days numbered 1..days_in_year; overlapping periods are counted once; any number of changes in a year is allowed."""
    covered = set()
    for first, last in occupied_periods:
        if first < 1 or last > days_in_year or last < first:
            raise ValueError("an occupancy period must lie inside the maintenance year")
        covered.update(range(first, last + 1))
    return days_in_year - len(covered)


def vacant_assessment(era, name, occupied_periods, owner_hours_done, backlog_in=0, days_in_year=365):
    """RF-101: the year's requirement is R pro rata to the unoccupied days; hours credit it first and any surplus pays backlog, then F22C 3 and 4 decide
    deterioration exactly as for every other facility (property_model.assess_year). Nothing is charged to a household."""
    import property_model as PM
    days = unoccupied_days(occupied_periods, days_in_year)
    base = vacant_upkeep(era, name, days, days_in_year)
    required = (D(base["R"]) * D(days) / D(days_in_year))
    res = PM.assess_year(required, owner_hours_done, backlog_in)
    base.update({"unoccupiedDays": days, "requiredHours": q(required), "ownerHoursDone": str(owner_hours_done), "completion": q(res["completion"] * 100, "0.1") + "%", "deteriorationStep": res["step"], "backlogAfter": q(res["backlogAfter"])})
    return base


# ---- RF-100: damage events resolved into a recorded building condition (PROPOSED, author decision 2026-12-09: recorded event outcomes, no event table) ----
LAYERS = ("site and foundation", "structure", "enclosure", "services", "finish")   # F22D stages (approved: allowed from scale 5, mandatory from scale 8)
LAYER_STATES = ("sound", "damaged", "lost")


def classify(open_damage):
    """Objective classification from the layers whose damage is recorded and not yet repaired. `open_damage` maps a layer to "damaged" or "lost".
    Destroyed: the foundation or the structure is lost, so reconstruction rather than repair is required.
    Unusable: the foundation or structure is damaged but still stands (restorable by the 50% repair), capacity 0.
    Degraded: only enclosure or services are damaged or lost, foundation and structure sound (half capacity).
    Usable: nothing, or only finish, is affected."""
    for k, v in open_damage.items():
        if k not in LAYERS or v not in ("damaged", "lost"):
            raise ValueError(f"unknown layer or state: {k} {v}")
    if open_damage.get("site and foundation") == "lost" or open_damage.get("structure") == "lost":
        return "destroyed"
    if "site and foundation" in open_damage or "structure" in open_damage:
        return "unusable"
    if "enclosure" in open_damage or "services" in open_damage:
        return "degraded"
    return "usable"


def worse(a, b):
    return a if CONDITIONS.index(a) >= CONDITIONS.index(b) else b


def apply_event(state, record):
    """An event record must identify the damage source, the resulting condition and supporting evidence or adjudication. The resulting condition is derived from the
    layers by classify() over all unrepaired damage; the record's stated condition must equal it. Without evidence the event is unclassified and nothing changes.
    No event type removes a predetermined number of steps, and an event never improves condition."""
    state = {"deterioration": state.get("deterioration", "usable"), "open": dict(state.get("open", {}))}
    if not record.get("damageSource"):
        raise ValueError("an event record must identify the damage source")
    if not record.get("evidence"):
        return {"status": "unclassified", "reason": "no supporting evidence or adjudication recorded", "state": state, "condition": worse(state["deterioration"], classify(state["open"])), "repairProject": None}
    merged = dict(state["open"])
    for layer, st in record["layers"].items():
        if layer not in LAYERS or st not in ("damaged", "lost"):
            raise ValueError(f"unknown layer or state: {layer} {st}")
        if merged.get(layer) != "lost":
            merged[layer] = st
    derived = classify(merged)
    if record.get("statedCondition") != derived:
        raise ValueError(f"stated condition {record.get('statedCondition')} does not match the layers (derived {derived})")
    cond = worse(state["deterioration"], derived)
    state["open"] = merged
    return {"status": "recorded", "damageSource": record["damageSource"], "evidence": record["evidence"], "eventCondition": derived, "condition": cond, "state": state}


def restore_deterioration(era, name, deterioration, open_event=None, parts=None):
    """F22C 4b (author decision A1, 2026-12-10): restoring a condition step lost to deterioration is the section 6a repair at the share of the worse of the deterioration
    condition and any open event condition (one project, shares never added across causes). It never counts toward R and never changes backlog."""
    cond = worse(deterioration, open_event or "usable")
    proj = repair(era, name, cond, parts)
    proj["restoration"] = True
    proj["clears"] = ["deterioration"] + (["open event damage"] if open_event and open_event != "usable" else [])
    return proj


def unusable_consequences():
    """F22C 4c (author decision B1, 2026-12-10): unusable = capacity 0, upkeep continues, household-home exemption lapses; the F22G 0.20 factor is valuation only."""
    return {"functionalCapacityFactor": "0", "valuationConditionFactor": str(PV.CONDITION[4]), "newObligationsUsingFunctions": False,
            "existingObligationsEnforceable": True, "upkeepScheduleContinues": True, "householdHomeExemption": "lapses", "closureStatus": None, "occupancyTracker": None}


def repair_state(state, era, name, parts=None):
    """Repair the open event damage: degraded 25%, unusable 50%, destroyed needs reconstruction. A repair restores only the event condition, so the building
    returns to its deterioration condition (never above it) and the open damage is cleared; backlog is not touched."""
    event_cond = classify(state["open"])
    proj = repair(era, name, event_cond, parts)
    if event_cond in ("degraded", "unusable"):
        state = {"deterioration": state["deterioration"], "open": {}}
    return proj, state, worse(state["deterioration"], classify(state["open"]))


def salvage_recovery(items):
    """No automatic salvage: only actual recovered items with a recorded quantity and condition, established by a salvage action, are returned. A percentage is refused."""
    out = []
    for it in items or []:
        if "percent" in it or "share" in it:
            raise ValueError("salvage is never a percentage of the building")
        if not it.get("quantity") or not it.get("condition") or not it.get("item"):
            raise ValueError("a recovered item needs an item, a quantity and a condition")
        out.append({"item": it["item"], "quantity": it["quantity"], "condition": it["condition"]})
    return {"recovered": out, "automatic": False}


def damage_scenarios():
    ev = lambda layers, cond, src="fire", evid=("inspection record",): {"damageSource": src, "layers": layers, "statedCondition": cond, "evidence": list(evid)}
    out = {}
    out["1 cosmetic damage"] = apply_event({}, ev({"finish": "damaged"}, "usable", "storm"))
    out["2 usable to degraded"] = apply_event({}, ev({"enclosure": "damaged"}, "degraded", "storm"))
    out["3 usable to unusable"] = apply_event({}, ev({"structure": "damaged"}, "unusable", "flood"))
    out["4 usable to destroyed"] = apply_event({}, ev({"structure": "lost"}, "destroyed", "explosion"))
    degraded = apply_event({}, ev({"enclosure": "damaged"}, "degraded"))["state"]
    out["5a degraded, more enclosure damage"] = apply_event(degraded, ev({"services": "damaged"}, "degraded", "break-in"))
    out["5b degraded, structure damaged"] = apply_event(degraded, ev({"structure": "damaged"}, "unusable", "flood"))
    unusable = apply_event({}, ev({"structure": "damaged"}, "unusable"))["state"]
    out["6a unusable, further enclosure damage"] = apply_event(unusable, ev({"enclosure": "lost"}, "unusable", "storm"))
    out["6b unusable, structure lost"] = apply_event(unusable, ev({"structure": "lost"}, "destroyed", "fire"))
    out["7 no evidence"] = apply_event({}, {"damageSource": "fire", "layers": {"structure": "lost"}, "statedCondition": "destroyed", "evidence": []})
    destroyed_state = apply_event({}, ev({"structure": "lost"}, "destroyed"))["state"]
    out["7b GM-adjudicated classification"] = apply_event({}, {"damageSource": "fire", "layers": {"structure": "damaged"}, "statedCondition": "unusable", "evidence": ["documented GM adjudication"]})
    pending = apply_event({}, {"damageSource": "flood", "layers": {"enclosure": "lost"}, "statedCondition": "degraded", "evidence": []})
    out["7c unclassified until the GM establishes the outcome"] = {"before": pending["status"], "after": apply_event(pending["state"], {"damageSource": "flood", "layers": {"enclosure": "lost"}, "statedCondition": "degraded", "evidence": ["GM ruling"]})["condition"]}
    out["8 destroyed requires reconstruction"] = repair_state(destroyed_state, "Dead Zone", "family house")[0]
    out["9 no automatic salvage"] = salvage_recovery([])
    out["9b salvage only by recorded items"] = salvage_recovery([{"item": "scrap steel", "quantity": 40, "condition": "usable"}])
    out["10 repair parts need recorded quantities"] = repair("Core", "family house", "degraded")
    out["11 competency and crew"] = {e: repair(e, "family house", "unusable") for e in ("Core", "Signal Lost", "Dead Zone")}
    import property_model as PM
    before = PM.assess_year(100, 60, 20)
    proj, st, cond = repair_state(apply_event({"deterioration": "degraded"}, ev({"enclosure": "damaged"}, "degraded"))["state"], "Core", "family house")
    out["12 repair leaves backlog and deterioration"] = {"backlogBefore": str(20), "repairBacklogChange": proj["backlogChange"], "countsTowardRoutineHours": proj["countsTowardRoutineHours"], "conditionAfterRepair": cond, "deteriorationCondition": "degraded"}
    return out


def occupancy_scenarios():
    return {
        "13 Core vacant from day 183": vacant_upkeep("Core", "family house", unoccupied_days([(1, 182)])),
        "14 Signal Lost vacant one day": vacant_upkeep("Signal Lost", "family house", unoccupied_days([(1, 100), (102, 365)])),
        "15 Dead Zone reoccupied day 121": vacant_assessment("Dead Zone", "family house", [(121, 365)], 40),
        "16 several changes": vacant_assessment("Dead Zone", "family house", [(1, 100), (131, 200), (221, 345)], 38.36),
    }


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
        "damage": damage_scenarios(),
        "occupancy": occupancy_scenarios(),
    }


if __name__ == "__main__":
    json.dump(build(), sys.stdout, indent=1)
    print()
