#!/usr/bin/env python3
"""F22D crew valuation, era mechanization and infrastructure labor (PROPOSED, 2026-12-07).

Author decisions: scales 8/9/10, supervising leads at 9-10, 14 facility mappings, 2.0 h/sq ft low-mechanization base and complexity factors are approved
adjustable defaults. This tool adds what the author required: (1) mixed-competency crew valuation instead of an all-specialist upper bound, (2) era
mechanization adjustments, (3) a separate labor basis for infrastructure without floor area, (4) labor hours kept distinct from elapsed time, crew,
curing, equipment, materials, site and complexity. Crew shares, era factors and infrastructure rates are ASSUMPTIONs for approval unless tagged SOURCE.
Dead Zone values use the approved BVU wage scale (2/3/5/8/12 per 8-hour day); Core and Signal Lost carry no BVU. Usage: python3 -I tools/integrity/construction_crew.py
"""
import json
from decimal import Decimal as D
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import construction_ladder as CL

WAGES = CL.WAGES
# Share of labor hours by role: (lead at required level, skilled at required-1, general labor at level 2). ASSUMPTION, adjustable; shares sum to 1.
CREW_SHARES = {"lead": D("0.15"), "skilled": D("0.35"), "labor": D("0.50")}
LABOR_LEVEL = 2
# Era mechanization: hours multiplier on the low-mechanization base (2.0 h/sq ft). Core = BLS mechanized 0.82 / 2.0 (SOURCE ratio); others ASSUMPTION.
ERA_FACTOR = {"Core": D("0.82") / D("2.0"), "Signal Lost": D("0.70"), "Dead Zone": D("1.00")}
ERA_NOTE = {"Core": "powered tools, delivered materials, machine excavation (BLS 1969 mechanized house 0.82 h/sq ft)",
            "Signal Lost": "some powered tools and salvaged machinery, fuel and parts uncertain (ASSUMPTION)",
            "Dead Zone": "hand tools and draft animals; the 2.0 h/sq ft low-mechanization base"}
# Site conditions multiply labor hours. ASSUMPTION.
SITE = {"easy": D("0.90"), "ordinary": D("1.00"), "difficult": D("1.25"), "severe": D("1.50")}
# Curing and fixed waiting days not reduced by crew size. ASSUMPTION.
CURING_DAYS = {"timber frame": 0, "masonry or mortar": 7, "earthen": 14, "concrete": 28}
FACILITY_CURING = {"shelter hut": "timber frame", "small dwelling": "timber frame", "family house": "timber frame", "granary or storage": "timber frame", "barn": "timber frame",
                   "workshop": "masonry or mortar", "office": "timber frame", "kitchen or restaurant": "masonry or mortar", "clinic": "masonry or mortar", "school": "masonry or mortar",
                   "warehouse": "timber frame", "community hall or headquarters": "masonry or mortar", "multi-unit residence": "masonry or mortar", "industrial hall": "concrete"}
# Infrastructure without floor area: (unit, low-mechanization hours per unit [ASSUMPTION], lead competency, required level, note)
INFRA = {
    "hand-dug well, lined":         ("foot of depth", D(10), "G-043 or DZ-G-051", 3, "digging, lining and hauling spoil; depth sets the unit count"),
    "water distribution, trenched": ("foot of line", D("0.60"), "G-043", 3, "trench, bed, pipe or channel and backfill; pipe is a material (gap)"),
    "latrine pit and shelter":      ("each", D(24), "G-041", 2, "pit, lining and screen"),
    "septic or sanitation system":  ("each", D(80), "G-043", 4, "tank, field and connections; sanitary fittings are a material gap"),
    "small power installation":     ("kW installed", D(40), "G-043", 4, "mounting, wiring and controls; building wire is a material gap"),
    "power wiring run":             ("foot of run", D("0.10"), "G-043", 3, "pulling and fixing wire"),
    "gravel track or road":         ("foot of length at 10 ft width", D("0.60"), "G-050", 2, "grading and surfacing; gravel is MAT-048"),
    "post-and-rail fence":          ("foot of length", D("0.30"), "G-041", 1, "posts, rails and fixing"),
}
INFRA_EXAMPLES = {"hand-dug well, lined": 40, "water distribution, trenched": 500, "latrine pit and shelter": 1, "septic or sanitation system": 1, "small power installation": 3,
                  "power wiring run": 300, "gravel track or road": 500, "post-and-rail fence": 1000}


def blended_wage(level):
    """BVU per 8-hour worker-day for a crew at the required level with the standard mix."""
    skilled = max(level - 1, 1)
    return (CREW_SHARES["lead"] * WAGES[level] + CREW_SHARES["skilled"] * WAGES[skilled] + CREW_SHARES["labor"] * WAGES[LABOR_LEVEL]).quantize(D("0.01"))


def effective_hours(base_hours, era, site="ordinary"):
    return (D(base_hours) * ERA_FACTOR[era] / D("1") * SITE[site]).quantize(D("1"))


def elapsed_days(hours, crew, curing_days=0, site_availability=D("1")):
    """Elapsed calendar-working days: labor hours split across the crew, plus waiting that crew size cannot shorten."""
    return (D(hours) / (D(crew) * 8 * site_availability) + D(curing_days)).quantize(D("0.1"))


def facility_rows():
    base = CL.rows()
    out = {}
    for name, r in base.items():
        h_low = D(r["laborHours"])
        lvl = CL.LEVEL_NUM[r["requiredLevel"]]
        row = {"scale": r["scale"], "requiredLevel": r["requiredLevel"], "crewMax": r["maxWorkers"], "needsSupervisingLead": r["needsSupervisingLead"],
               "allSpecialistBVUUpperBound": r["laborOnlyBuildBVUUpperBound"], "blendedWagePerDay": str(blended_wage(lvl)), "curing": FACILITY_CURING[name]}
        for era in ERA_FACTOR:
            h = (h_low * ERA_FACTOR[era]).quantize(D("1"))
            row[era] = {"hours": str(h), "scale": CL.scale_for(h), "elapsedDaysAtMaxCrew": str(elapsed_days(h, r["maxWorkers"], CURING_DAYS[FACILITY_CURING[name]]))}
        h_dz = h_low
        row["Dead Zone"]["mixedCrewBVU"] = str((h_dz / 8 * blended_wage(lvl)).quantize(D("1")))
        out[name] = row
    return out


def infra_rows():
    out = {}
    for name, (unit, rate, comp, lvl, note) in INFRA.items():
        qty = INFRA_EXAMPLES[name]
        hours = (rate * qty).quantize(D("1"))
        out[name] = {"unit": unit, "hoursPerUnitLowMech": str(rate), "exampleQuantity": qty, "exampleHoursDeadZone": str(hours),
                     "exampleHoursCore": str((hours * ERA_FACTOR["Core"]).quantize(D("1"))), "leadCompetency": comp, "requiredLevel": lvl,
                     "scaleDeadZone": CL.scale_for(hours), "mixedCrewBVUDeadZone": str((hours / 8 * blended_wage(lvl)).quantize(D("1"))), "note": note}
    return out


def build():
    f = facility_rows()
    return {"crewShares": {k: str(v) for k, v in CREW_SHARES.items()}, "laborLevel": LABOR_LEVEL, "eraFactor": {k: str(v.quantize(D("0.01"))) for k, v in ERA_FACTOR.items()}, "eraNote": ERA_NOTE,
            "site": {k: str(v) for k, v in SITE.items()}, "curingDays": {k: v for k, v in CURING_DAYS.items()},
            "blendedWagePerDay": {str(l): str(blended_wage(l)) for l in range(1, 6)},
            "facilities": f, "infrastructure": infra_rows(),
            "familyHouseDeadZone": f["family house"]["Dead Zone"], "familyHouseSpecialistUpperBound": f["family house"]["allSpecialistBVUUpperBound"],
            "separatedQuantities": ["labor hours", "elapsed time", "crew availability", "curing", "equipment", "materials", "site conditions", "complexity"]}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
