#!/usr/bin/env python3
"""F22F function-specific facility service capacity (PROPOSED, 2026-12-07).

Author decision: reject a universal one-service-unit-per-facility rule. Capacity is function-specific, separates installed from operational capacity,
and accounts for staffing, competency, equipment, condition, utilities, consumables and operating time, with simple defaults plus optional detail.
Existing approved rule kept: capacity = min(installed, staffing-supported, input-supported) (F22); service units for water/sanitation/food (10 people-days),
healthcare (1 patient under care), education (5 students), workshops (1 worker-station) (DESIGN-NOTES 8.4). Densities and staffing ratios are ASSUMPTIONs.
Usage: python3 -I tools/integrity/facility_capacity.py
"""
import json
from decimal import Decimal as D, ROUND_FLOOR
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import construction_ladder as CL

# function: (unit [approved where noted], floor area per installed unit in sq ft [ASSUMPTION], staff per 10 units, lead competency, consumable)
FUNCTIONS = {
    "medical":       ("patient under care (approved)", D(150), D("3.3"), "medical competency", "medical supplies"),
    "workshop":      ("worker-station (approved)", D(200), D(10), "trade competency of the shop", "materials and fuel or power"),
    "storage":       ("storage unit = 50 sq ft usable floor, about 250 cubic ft stacked (P)", D(62.5), D(0.5), "none", "none"),
    "food":          ("food unit = one day's food for 10 people (approved)", D(100), D(2.5), "food preparation", "food stock, fuel, water"),
    "water":         ("water unit = one day's water for 10 people (approved)", D(0), D(1), "plumbing or well competency", "power or labor to lift"),
    "power":         ("power unit = 1 kW installed for 8 operating hours (P)", D(0), D(2), "electrical competency", "fuel, sun or flow"),
    "livestock":     ("animal housed (P)", D(50), D(0.5), "stock handling", "feed and water (F20A)"),
    "residential":   ("person housed (P)", D(200), D(0), "none", "none"),
    "transport":     ("vehicle bay or loading position (P)", D(1000), D(2), "driving or handling", "fuel or draft feed"),
    "education":     ("5 students (approved)", D(150), D("3.3"), "teaching", "materials"),
}
# facility -> {function: share of floor area devoted to it}; shares ASSUMPTION, sum <= 1 per facility
FACILITY_FUNCTIONS = {
    "shelter hut": {"residential": D(1)}, "small dwelling": {"residential": D(1)}, "family house": {"residential": D(1)},
    "granary or storage": {"storage": D("0.8")}, "barn": {"livestock": D("0.7"), "storage": D("0.2")},
    "workshop": {"workshop": D("0.8")}, "office": {"workshop": D("0.5")}, "kitchen or restaurant": {"food": D(1)},
    "clinic": {"medical": D(1)}, "school": {"education": D(1)}, "warehouse": {"storage": D(2000) / D(3000), "transport": D(1000) / D(3000)},
    "community hall or headquarters": {"residential": D("0.2"), "education": D("0.3")}, "multi-unit residence": {"residential": D(1)},
    "industrial hall": {"workshop": D("0.8"), "transport": D("0.1")},
}
# fixed-output infrastructure (no floor area): function -> (installed units, per item)
INFRASTRUCTURE_UNITS = {"hand-dug well, lined": ("water", D(5)), "small power installation": ("power", D(3))}
CONDITION = {"usable": D(1), "degraded": D("0.5"), "unusable": D(0)}  # F22C: degraded works at half capacity


def installed(function, area, share):
    unit, per, *_ = FUNCTIONS[function]
    if per == 0:
        return D(0)
    raw = D(area) * share / per
    return max(D(1), raw.to_integral_value(rounding=ROUND_FLOOR)) if raw > 0 else D(0)  # a built function has at least one unit


def staff_needed(function, units):
    return (units * FUNCTIONS[function][2] / D(10)).quantize(D("0.1"))


def operational(installed_units, staff_supported, input_supported, condition="usable", utility_ok=True, hours_factor=D(1)):
    """capacity = min(installed adjusted for condition and operating time, staffing, inputs, utilities)."""
    cap = installed_units * CONDITION[condition] * hours_factor
    cap = min(cap, staff_supported, input_supported)
    if not utility_ok:
        cap = D(0)
    return cap.to_integral_value(rounding=ROUND_FLOOR)


def facility_table():
    base = CL.FACILITIES
    out = {}
    for name, shares in FACILITY_FUNCTIONS.items():
        area = base[name][0]
        rows = {}
        for fn, sh in shares.items():
            n = installed(fn, area, sh)
            rows[fn] = {"installedUnits": str(n), "staffNeededForFull": str(staff_needed(fn, n)), "unit": FUNCTIONS[fn][0]}
        out[name] = {"areaSqFt": area, "functions": rows}
    return out


def scenarios():
    t = facility_table()
    clinic_installed = D(t["clinic"]["functions"]["medical"]["installedUnits"])
    s = {}
    s["clinicF22AExample"] = {"installed": str(clinic_installed), "staff": 6, "inputs": 4, "operational": str(operational(clinic_installed, D(6), D(4)))}
    s["clinicDegraded"] = {"operational": str(operational(clinic_installed, D(99), D(99), condition="degraded"))}
    s["clinicNoUtility"] = {"operational": str(operational(clinic_installed, D(99), D(99), utility_ok=False))}
    k = D(t["kitchen or restaurant"]["functions"]["food"]["installedUnits"])
    s["kitchenHalfHours"] = {"installed": str(k), "operational": str(operational(k, D(99), D(99), hours_factor=D("0.5")))}
    r = D(t["family house"]["functions"]["residential"]["installedUnits"])
    s["familyHouseSimple"] = {"installedPersons": str(r), "operational": str(operational(r, D(99), D(99)))}
    w = D(t["workshop"]["functions"]["workshop"]["installedUnits"])
    s["workshopTwoWorkers"] = {"installed": str(w), "operational": str(operational(w, D(2), D(99)))}
    return s


def area_allocation():
    """DR-10: floor area implied by the installed units (units x area per unit) against each facility's area. Nothing is normalized."""
    out = {}
    for name, f in facility_table().items():
        used = sum(D(x["installedUnits"]) * FUNCTIONS[fn][1] for fn, x in f["functions"].items())
        out[name] = {"areaSqFt": f["areaSqFt"], "impliedUsedSqFt": str(used), "percentOfArea": str((used / D(f["areaSqFt"]) * 100).quantize(D("0.1"))),
                     "overAllocated": used > D(f["areaSqFt"])}
    return out


# DR-10 review. Demand basis per function from the approved 8.4 unit definitions only; nothing is invented. "derivable" means the unit definition itself fixes demand per person.
DEMAND_BASIS = {
    "water": ("derivable in principle", "8.4: one unit meets one day's need of 10 people, so demand is population / 10 units a day"),
    "food": ("derivable in principle", "8.4: one unit meets one day's need of 10 people for food distribution, so demand is population / 10 units a day"),
    "medical": ("undefined", "8.4 defines the unit (one patient under care) but no rule says how many patients need care"),
    "education": ("undefined", "8.4 defines the unit (5 students) but no rule says how many students there are to teach"),
    "workshop": ("undefined", "8.4 defines the unit (one worker-station) but no rule says how many stations are demanded"),
    "storage": ("undefined", "no demand definition; F17 stock volume conversion is not set (F22F section 6)"),
    "power": ("undefined", "no demand definition for kW or power units"),
    "livestock": ("undefined", "no demand definition; animal count is a campaign fact (F20A)"),
    "residential": ("undefined", "persons housed has no demand definition against population"),
    "transport": ("undefined", "no demand definition"),
    "sanitation": ("derivable in principle, but no function exists", "8.4 names sanitation in the same one-unit-per-10-people definition; F22F has no sanitation function"),
}


def sanitation_review():
    """Which approved sources name sanitation, and what F22F provides. No requirement is invented."""
    return {"approved8_4ServiceUnit": True, "f22fFunctions": sorted(FUNCTIONS), "f22fHasSanitationFunction": "sanitation" in FUNCTIONS,
            "facilitiesWithSanitationUnits": [n for n, f in facility_table().items() if "sanitation" in f["functions"]],
            "f22dItemsWithoutCapacityUnits": ["latrine pit and shelter", "septic or sanitation system"],
            "ruleStatesWhichFacilitiesRequireSanitation": False}


# D3 (author decision 2026-12-09): closed utility list, per-function default need, and demand for the six services rated by DESIGN-NOTES 8.4. No number is added.
UTILITIES = ("water", "sanitation", "power")
# default need by function; every other function-utility pair is "declared": needed only where the facility record declares it. Residential, storage, transport, livestock and power have no default need.
DEFAULT_UTILITY_NEED = {"medical": ("water", "sanitation"), "food": ("water", "sanitation")}
RATED_SERVICES = {  # service -> (demand basis, units per person-day or None)
    "water": "population / 10 units a day", "sanitation": "population / 10 units a day (rated only where sanitation units are recorded)",
    "food": "population / 10 units a day", "healthcare": "patients under care, as recorded", "education": "students enrolled / 5, as recorded",
    "workshops": "worker-stations in use, as recorded"}


def utility_needed(function, declared=()):
    """Utilities a function needs: its default need plus any the facility record declares. Utilities are a closed list."""
    need = set(DEFAULT_UTILITY_NEED.get(function, ())) | set(declared)
    if not need <= set(UTILITIES):
        raise ValueError("utility outside the closed list: %s" % sorted(need - set(UTILITIES)))
    return sorted(need)


def demand_units(service, population=None, recorded=None):
    """Demand in service units for the six rated services; None where no demand exists (capacity only)."""
    if service in ("water", "sanitation", "food"):
        return (D(population) / D(10)) if population is not None else None
    if service == "healthcare":
        return D(recorded) if recorded is not None else None
    if service == "education":
        return (D(recorded) / D(5)) if recorded is not None else None
    if service == "workshops":
        return D(recorded) if recorded is not None else None
    return None


def d3_examples():
    return {"population50": {s: str(demand_units(s, population=50)) for s in ("water", "sanitation", "food")},
            "educationStudents20": str(demand_units("education", recorded=20)),
            "clinicNeeds": utility_needed("medical"), "workshopNeedsDeclaredPower": utility_needed("workshop", ("power",)),
            "storageNeeds": utility_needed("storage"), "noDemand": [f for f in FUNCTIONS if f not in ("medical", "education", "workshop", "food", "water")],
            "clinicNoWaterOperational": str(operational(D(10), D(6), D(4), utility_ok=False)), "clinicWithUtilities": str(operational(D(10), D(6), D(4)))}


def build():
    t = facility_table()
    return {"functions": {k: {"unit": v[0], "areaPerUnitSqFt": str(v[1]), "staffPer10Units": str(v[2]), "competency": v[3], "consumable": v[4]} for k, v in FUNCTIONS.items()},
            "facilities": t, "infrastructure": {k: {"function": v[0], "installedUnits": str(v[1])} for k, v in INFRASTRUCTURE_UNITS.items()},
            "conditionFactors": {k: str(v) for k, v in CONDITION.items()}, "scenarios": scenarios(),
            "areaAllocation": area_allocation(), "demandBasis": {k: {"status": v[0], "basis": v[1]} for k, v in DEMAND_BASIS.items()}, "sanitationReview": sanitation_review(),
            "universalOneUnitRuleRejected": True, "d3": {"utilities": list(UTILITIES), "defaultNeed": {k: list(v) for k, v in DEFAULT_UTILITY_NEED.items()}, "ratedServices": RATED_SERVICES, "examples": d3_examples()}, "formula": "operational = min(installed x condition x operating-time, staffing-supported, input-supported); 0 if a needed utility is absent"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
