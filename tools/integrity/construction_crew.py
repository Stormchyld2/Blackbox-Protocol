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
    "small power installation":     ("kW installed", D(40), "G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power)", 4, "mounting, wiring and controls; building wire is a material gap"),
    "power wiring run":             ("foot of run", D("0.10"), "G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power)", 3, "pulling and fixing wire"),
    "gravel track or road":         ("foot of length at 10 ft width", D("0.60"), "G-050", 2, "grading and surfacing; gravel is MAT-048"),
    "post-and-rail fence":          ("foot of length", D("0.30"), "G-041", 1, "posts, rails and fixing"),
}
INFRA_EXAMPLES = {"hand-dug well, lined": 40, "water distribution, trenched": 500, "latrine pit and shelter": 1, "septic or sanitation system": 1, "small power installation": 3,
                  "power wiring run": 300, "gravel track or road": 500, "post-and-rail fence": 1000}


def blended_wage(level):
    """BVU per 8-hour worker-day for a crew at the required level with the standard mix."""
    skilled = max(level - 1, 1)
    return (CREW_SHARES["lead"] * WAGES[level] + CREW_SHARES["skilled"] * WAGES[skilled] + CREW_SHARES["labor"] * WAGES[LABOR_LEVEL]).quantize(D("0.01"))


def crew_wage(level, shares=None):
    """BVU per 8-hour worker-day for any crew composition (DR-06): lead at the required level, skilled one level below (floor level 1), general labor at level 2.
    Uses only the approved wage table. Shares must be exactly the three roles, none negative, summing to 1; anything else is undefined and raises."""
    shares = CREW_SHARES if shares is None else {k: D(str(v)) for k, v in shares.items()}
    if level not in WAGES:
        raise ValueError("required level must be 1 to 5")
    if set(shares) != {"lead", "skilled", "labor"}:
        raise ValueError("a composition names exactly lead, skilled and labor")
    if any(v < 0 for v in shares.values()):
        raise ValueError("a share cannot be negative")
    if sum(shares.values()) != D("1"):
        raise ValueError("shares must total 100%")
    skilled = max(level - 1, 1)
    return (shares["lead"] * WAGES[level] + shares["skilled"] * WAGES[skilled] + shares["labor"] * WAGES[LABOR_LEVEL]).quantize(D("0.01"))


def crew_value(hours, level, shares=None):
    """Dead Zone labor value in BVU for the given labor hours (8 hours per worker-day)."""
    return (D(hours) / 8 * crew_wage(level, shares)).quantize(D("1"))


def wage_inversion():
    """Levels where general labor (level 2 wage) is paid more than the lead or skilled role of the required level. An observed table fact, not a judgement."""
    out = {}
    for lvl in (1, 2):
        lead, skilled, labor = WAGES[lvl], WAGES[max(lvl - 1, 1)], WAGES[LABOR_LEVEL]
        out[str(lvl)] = {"lead": str(lead), "skilled": str(skilled), "labor": str(labor),
                         "laborAboveLead": labor > lead, "laborAboveSkilled": labor > skilled}
    return out


def era_site_comparison(name, sites=("easy", "ordinary", "severe")):
    """DR-07: one baseline project across the three eras and the stated site factors. Uses only approved factors. Hours and elapsed time stay separate:
    curing days are added to elapsed time and never to labor hours or to the BVU value. Elapsed time is given only at the maximum crew of the ladder scale read from the era-adjusted
    hours (F22D 6.3), the single crew size the existing rules state for that scale; no other crew size is assumed."""
    r = CL.rows()[name]
    base = D(r["laborHours"])
    curing = CURING_DAYS[FACILITY_CURING[name]]
    out = {"facility": name, "baselineHours": str(base.quantize(D("1"))), "crewMax": r["maxWorkers"], "curing": FACILITY_CURING[name], "curingDays": curing, "eras": {}}
    for era in ERA_FACTOR:
        out["eras"][era] = {"eraFactor": str(ERA_FACTOR[era].quantize(D("0.01"))), "sites": {}}
        for s in sites:
            h = effective_hours(base, era, s)
            sc = CL.scale_for(h)
            crew = CL.crew_max_for_scale(sc)
            lab_days = (h / (D(crew) * 8)).quantize(D("0.1"))
            out["eras"][era]["sites"][s] = {"siteFactor": str(SITE[s]), "laborHours": str(h), "scale": sc, "crewMaxAtScale": crew, "laborDaysAtMaxCrew": str(lab_days),
                                           "elapsedDaysAtMaxCrew": str(elapsed_days(h, crew, curing))}
    return out


WORKED_EXAMPLES = {
    "defaultFamilyHouse": {"hours": 2000, "level": 5, "shares": None},
    "alternativeThirtyThirtyForty": {"hours": 2000, "level": 5, "shares": {"lead": "0.30", "skilled": "0.30", "labor": "0.40"}},
    "boundaryAllLead": {"hours": 2000, "level": 5, "shares": {"lead": "1", "skilled": "0", "labor": "0"}},
    "boundaryNoLead": {"hours": 2000, "level": 5, "shares": {"lead": "0", "skilled": "0.5", "labor": "0.5"}},
}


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
            sc = CL.scale_for(h)   # F22D 6.3: the ladder scale is read from the era-adjusted hours, so the crew maximum is that scale's own (N-1, 2026-12-09)
            crew = CL.crew_max_for_scale(sc)
            row[era] = {"hours": str(h), "scale": sc, "crewMaxAtScale": crew, "elapsedDaysAtMaxCrew": str(elapsed_days(h, crew, CURING_DAYS[FACILITY_CURING[name]]))}
        h_dz = h_low
        row["Dead Zone"]["mixedCrewBVU"] = str((h_dz / 8 * blended_wage(lvl)).quantize(D("1")))
        out[name] = row
    return out


def n1_corrections():
    """N-1 (2026-12-09): elapsed days that changed when the crew maximum became that of the era-read scale (the earlier tables used the base scale's crew)."""
    fm = facility_rows()
    base = CL.rows()
    out = []
    for name, row in fm.items():
        for era in ERA_FACTOR:
            e = row[era]
            old = elapsed_days(D(e["hours"]), base[name]["maxWorkers"], CURING_DAYS[FACILITY_CURING[name]])
            if str(old) != e["elapsedDaysAtMaxCrew"]:
                out.append({"facility": name, "era": era, "hours": e["hours"], "scale": e["scale"], "crewMaxAtScale": e["crewMaxAtScale"],
                            "baseScaleCrew": base[name]["maxWorkers"], "previousElapsedDays": str(old), "elapsedDays": e["elapsedDaysAtMaxCrew"]})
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


# DR-08 (author decision 2026-12-08, Option B): the eight rates above are unsourced, adjustable gameplay defaults, not engineering standards.
# Competency review: the mapping in INFRA is NOT changed. "assessment" records what the substantive review register (2026-11-26) names for the mapped id;
# "registryCandidates" lists related ids that exist in that register, for the author's reference only (nothing is substituted).
REGISTRY = Path(__file__).resolve().parents[2] / "Development/Audits/COMPETENCY-SUBSTANTIVE-REVIEW-REGISTER-2026-11-26.md"
COMPETENCY_REVIEW = {
    "hand-dug well, lined": ("mismatch in part", "G-043 is Plumbing fundamentals (not excavation); DZ-G-051 Dry stone construction fits the lining only", ["DZ-G-019"]),
    "water distribution, trenched": ("consistent", "G-043 Plumbing fundamentals fits pipe laying", []),
    "latrine pit and shelter": ("partial", "G-041 Carpentry fits the screen and shelter, not the pit or lining", ["DZ-G-022"]),
    "septic or sanitation system": ("consistent in part", "G-043 Plumbing fundamentals fits tank connections and field piping; sanitation competencies also exist", ["DZ-G-021"]),
    "small power installation": ("remapped (D1)", "D1 (2026-12-09) maps electrical work to G-071 Electrical fundamentals, DZ-G-047 Low-power electrical distribution (Dead Zone) and SL-G-011 Temporary power distribution (Signal Lost); G-043 no longer applies", ["G-071", "DZ-G-047", "SL-G-011", "G-073", "G-074"]),
    "power wiring run": ("remapped (D1)", "D1 (2026-12-09) maps electrical work to G-071 Electrical fundamentals, DZ-G-047 Low-power electrical distribution (Dead Zone) and SL-G-011 Temporary power distribution (Signal Lost); G-043 no longer applies", ["G-071", "DZ-G-047", "SL-G-011"]),
    "gravel track or road": ("partial", "G-050 is Site measurement (measuring, not grading or surfacing)", ["DZ-G-053"]),
    "post-and-rail fence": ("consistent", "G-041 Carpentry fits posts, rails and fixing", []),
}
# Materials already named in existing or Proposed records for each item (reference only; no quantities, prices or records are created here).
INFRA_MATERIALS = {
    "hand-dug well, lined": "lining stone MAT-050 and mortar MAT-049 exist; binder MAT-100 is Proposed (F22H); quantity per foot undefined",
    "water distribution, trenched": "pipe MAT-093 and MAT-094 are Proposed (F22H), not approved; quantity per foot of line undefined",
    "latrine pit and shelter": "timber MAT-001 and nail MAT-016 exist; no lining or fixture requirement stated; MAT-096 toilet fixture is Proposed",
    "septic or sanitation system": "no tank record; MAT-093 and MAT-094 pipe and MAT-096 fixture are Proposed; no quantities",
    "small power installation": "building wire MAT-095 is Proposed; power source, battery and control equipment appear only in market catalogues and F22D does not say whether they are part of the installation",
    "power wiring run": "building wire MAT-095 is Proposed (1 BVU per foot is a Proposed value); quantity per foot of run undefined",
    "gravel track or road": "gravel MAT-048 exists (trade unit cubic yard in F22H); depth of surfacing undefined, so volume cannot be computed",
    "post-and-rail fence": "timber MAT-001 (board foot is a Proposed trade unit) and nail MAT-016 exist; posts and rails per foot undefined; no fence wire record",
}


def infra_examples():
    """DR-08: one worked example per item. Quantities are the existing example inputs (labelled example inputs, not requirements)."""
    out = {}
    for name, (unit, rate, comp, lvl, note) in INFRA.items():
        qty = D(INFRA_EXAMPLES[name])
        base = (rate * qty)
        out[name] = {"unit": unit, "exampleQuantityInput": str(qty), "hoursPerUnit": str(rate), "baselineHours": str(base.quantize(D("1"))),
                     "Core": str(effective_hours(base, "Core")), "Signal Lost": str(effective_hours(base, "Signal Lost")), "Dead Zone": str(effective_hours(base, "Dead Zone")),
                     "DeadZoneSevere": str(effective_hours(base, "Dead Zone", "severe")),
                     "mixedCrewBVU": str((base / 8 * blended_wage(lvl)).quantize(D("1"))), "leadCompetency": comp, "requiredLevel": lvl}
    return out


def build():
    f = facility_rows()
    return {"crewShares": {k: str(v) for k, v in CREW_SHARES.items()}, "laborLevel": LABOR_LEVEL, "eraFactor": {k: str(v.quantize(D("0.01"))) for k, v in ERA_FACTOR.items()}, "eraNote": ERA_NOTE,
            "site": {k: str(v) for k, v in SITE.items()}, "curingDays": {k: v for k, v in CURING_DAYS.items()},
            "blendedWagePerDay": {str(l): str(blended_wage(l)) for l in range(1, 6)},
            "facilities": f, "n1Corrections": n1_corrections(), "infrastructure": infra_rows(),
            "wageInversion": wage_inversion(),
            "infrastructureExamples": infra_examples(),
            "infrastructureCompetencyReview": {k: {"leadCompetency": INFRA[k][2], "assessment": v[0], "note": v[1], "registryCandidates": v[2]} for k, v in COMPETENCY_REVIEW.items()},
            "infrastructureMaterials": INFRA_MATERIALS,
            "eraSiteComparison": {n: era_site_comparison(n) for n in ("family house", "workshop")},
            "stackingExtremes": {"min": str(effective_hours(1000, "Core", "easy")), "max": str(effective_hours(1000, "Dead Zone", "severe")), "ratioDeadZoneSevereToCoreEasy": str((SITE["severe"] / SITE["easy"] / ERA_FACTOR["Core"]).quantize(D("0.01")))},
            "workedExamples": {k: {"wagePerDay": str(crew_wage(v["level"], v["shares"])), "bvu": str(crew_value(v["hours"], v["level"], v["shares"]))} for k, v in WORKED_EXAMPLES.items()},
            "familyHouseDeadZone": f["family house"]["Dead Zone"], "familyHouseSpecialistUpperBound": f["family house"]["allSpecialistBVUUpperBound"],
            "separatedQuantities": ["labor hours", "elapsed time", "crew availability", "curing", "equipment", "materials", "site conditions", "complexity"]}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
