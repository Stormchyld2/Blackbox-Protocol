#!/usr/bin/env python3
"""D7 construction ladder extension and facility mapping (PROPOSED, 2026-12-07; approved to develop, not final mechanics).

Approved ladder (DESIGN-NOTES 7.4) stops at scale 7, 1,200 labor hours. This model extends it with scales 8-10 and maps the facilities the rules already
name (F22, F22A, DESIGN-NOTES 8.4, D7 brief) to labor hours = typical floor area x hours per square foot x complexity factor. Every typical area and
factor is an ASSUMPTION for approval; hours per square foot cite BLS (mechanized) and a low-mechanization range. Materials and tools are listed only
from existing catalogue records; anything absent is reported as a gap, never invented. Usage: python3 -I tools/integrity/construction_ladder.py
"""
import json, re
from decimal import Decimal as D
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
LADDER_APPROVED = {1: (2, 1, "none"), 2: (6, 1, "I"), 3: (16, 2, "II"), 4: (40, 2, "III"), 5: (120, 3, "III"), 6: (400, 4, "IV"), 7: (1200, 6, "V")}
LADDER_PROPOSED = {8: (3000, 8, "V"), 9: (8000, 12, "V"), 10: (20000, 20, "V")}  # PROPOSED: roughly x2.5 per scale; scale 9 and above needs a supervising lead
HPSF_MECHANIZED = D("0.82")   # SOURCE: BLS 1969, 1,337 on-site man-hours for 1,622 sq ft of new single-family house
HPSF_LOW_MECH = D("2.0")      # ASSUMPTION within the 2 to 2.5 range of hand-built houses (Open Source Ecology, secondary source); BLS figure is mechanized
LEVEL_NUM = {"none": 1, "I": 1, "II": 2, "III": 3, "IV": 4, "V": 5}
WAGES = {1: D(2), 2: D(3), 3: D(5), 4: D(8), 5: D(12)}
# facility: (typical area sq ft [ASSUMPTION], complexity factor [ASSUMPTION], lead competency ids [existing records], existing material ids, gaps)
FACILITIES = {
    "shelter hut":               (150, "0.75", ["G-041"], ["MAT-001", "MAT-016"], ["roofing material", "insulation"]),
    "small dwelling":            (400, "1.00", ["G-041", "G-044"], ["MAT-001", "MAT-003", "MAT-016", "MAT-012", "MAT-035", "MAT-018"], ["roofing material", "insulation", "glazing"]),
    "family house":              (1000, "1.00", ["G-041", "G-042", "G-044", "G-046"], ["MAT-001", "MAT-003", "MAT-016", "MAT-012", "MAT-049", "MAT-050", "MAT-035", "MAT-018", "MAT-047", "MAT-048"], ["roofing material", "insulation", "glazing", "pipe and wire"]),
    "granary or storage":        (600, "0.75", ["G-041", "G-042"], ["MAT-001", "MAT-016", "MAT-050", "MAT-049", "MAT-047", "MAT-048"], ["roofing material"]),
    "barn":                      (2000, "0.75", ["G-041"], ["MAT-001", "MAT-002", "MAT-016"], ["roofing material"]),
    "workshop":                  (800, "1.25", ["G-041", "G-042", "G-043"], ["MAT-001", "MAT-003", "MAT-016", "MAT-049", "MAT-050", "MAT-047", "MAT-048", "MAT-006"], ["roofing material", "pipe and wire", "forge or bench fittings"]),
    "office":                    (800, "1.00", ["G-041", "G-046"], ["MAT-001", "MAT-003", "MAT-016", "MAT-012", "MAT-035", "MAT-018"], ["roofing material", "insulation", "glazing", "pipe and wire"]),
    "kitchen or restaurant":     (1200, "1.50", ["G-041", "G-042", "G-043"], ["MAT-001", "MAT-003", "MAT-016", "MAT-049", "MAT-050", "MAT-035", "MAT-018", "MAT-047", "MAT-048"], ["roofing material", "pipe and wire", "ventilation", "sanitary fittings"]),
    "clinic":                    (1500, "1.50", ["G-041", "G-042", "G-043"], ["MAT-001", "MAT-003", "MAT-016", "MAT-049", "MAT-050", "MAT-035", "MAT-018", "MAT-047", "MAT-048"], ["roofing material", "pipe and wire", "sanitary fittings", "glazing"]),
    "school":                    (1500, "1.25", ["G-041", "G-042"], ["MAT-001", "MAT-003", "MAT-016", "MAT-012", "MAT-035", "MAT-018"], ["roofing material", "glazing"]),
    "warehouse":                 (3000, "0.75", ["G-041", "G-042"], ["MAT-001", "MAT-016", "MAT-050", "MAT-049", "MAT-047", "MAT-048"], ["roofing material"]),
    "community hall or headquarters": (2500, "1.00", ["G-041", "G-042", "G-044"], ["MAT-001", "MAT-003", "MAT-016", "MAT-049", "MAT-050", "MAT-035", "MAT-018", "MAT-047", "MAT-048"], ["roofing material", "glazing"]),
    "multi-unit residence":      (4800, "1.00", ["G-041", "G-042", "G-044", "G-046"], ["MAT-001", "MAT-003", "MAT-016", "MAT-049", "MAT-050", "MAT-035", "MAT-018", "MAT-047", "MAT-048"], ["roofing material", "insulation", "glazing", "pipe and wire"]),
    "industrial hall":           (6000, "1.50", ["G-041", "G-042", "G-043"], ["MAT-001", "MAT-016", "MAT-049", "MAT-050", "MAT-047", "MAT-048", "MAT-006"], ["roofing material", "structural steel sections", "cement or lime binder", "pipe and wire"]),
}
EXISTING_TOOLS = {"TL-0014": "25 ft tape measure", "TL-0015": "48-inch box level", "TL-0016": "12-inch combination square", "TL-0022": "18-inch hand saw", "CT-014": "Nonstructural masonry hand tool set"}
TOOL_TERMS = ["hammer", "shovel", "wheelbarrow", "ladder", "axe", "chisel", "level", "scaffold", "hoist", "formwork", "crowbar", "mattock", "trowel", "plane"]
COMPETENCY_NOTES = {"G-041": "Carpentry", "G-042": "Masonry", "G-043": "Plumbing fundamentals", "G-044": "Roofing", "G-046": "Insulation and weatherproofing", "G-047": "Building maintenance (routine maintenance under F22C)",
                    "G-050": "Site measurement", "DZ-G-050": "Earthen construction", "DZ-G-051": "Dry stone construction", "DZ-P-001": "Reconstruction engineering practice"}


def scale_for(hours):
    for s, (h, w, lv) in {**LADDER_APPROVED, **LADDER_PROPOSED}.items():
        if hours <= h:
            return s
    return None


def crew_max_for_scale(scale):
    """Authorized crew maximum of a ladder scale (approved scales 1 to 7, scales 8 to 10 as adjusted defaults). Scales above 10 do not exist; use the scale 10 maximum."""
    all_ = {**LADDER_APPROVED, **LADDER_PROPOSED}
    return all_[min(scale, 10)][1] if scale else all_[10][1]


def rows():
    out = {}
    all_ = {**LADDER_APPROVED, **LADDER_PROPOSED}
    for name, (area, factor, comp, mats, gaps) in FACILITIES.items():
        hours = D(area) * HPSF_LOW_MECH * D(factor)
        s = scale_for(hours)
        h, w, lv = all_[s]
        out[name] = {"typicalAreaSqFt": area, "complexityFactor": factor, "laborHours": str(hours.quantize(D("1"))), "mechanizedComparisonHours": str((D(area) * HPSF_MECHANIZED * D(factor)).quantize(D("1"))),
                     "scale": s, "ladderHours": h, "maxWorkers": w, "requiredLevel": lv, "elapsedMinimumDaysAtMaxCrew": str((hours / w / 8).quantize(D("0.1"))),
                     "needsSupervisingLead": s >= 9, "leadCompetencies": comp, "existingMaterialIds": mats, "materialGaps": gaps,
                     "annualUpkeepHoursF22C": str((hours * D("0.10")).quantize(D("1"))), "upkeepWorkWeeksPerYear": str((hours * D("0.10") / 40).quantize(D("0.1"))),
                     "laborOnlyBuildBVUUpperBound": str((hours / 8 * WAGES[LEVEL_NUM[lv]]).quantize(D("1"))), "extendsApprovedLadder": s >= 8}
    return out


def tool_presence():
    text = (ROOT / "World/Equipment-and-Commerce/MARKET-TOOLS-PRODUCTS.json").read_text(errors="ignore").lower()
    return {t: len(re.findall(r"\b" + t, text)) for t in TOOL_TERMS}


def material_names():
    d = json.loads((ROOT / "Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json").read_text())
    return {m["id"]: m["name"] for m in d["materials"]}


def build():
    r = rows()
    return {"proposedScales": {str(k): {"hours": v[0], "maxWorkers": v[1], "level": v[2]} for k, v in LADDER_PROPOSED.items()}, "approvedCeiling": max(v[0] for v in LADDER_APPROVED.values()),
            "hpsfMechanized": str(HPSF_MECHANIZED), "hpsfLowMech": str(HPSF_LOW_MECH), "facilities": r,
            "facilitiesAboveApprovedCeiling": sorted(k for k, v in r.items() if v["extendsApprovedLadder"]), "toolTermHits": tool_presence(), "existingTools": EXISTING_TOOLS,
            "competencies": COMPETENCY_NOTES, "unknownMaterialIds": sorted({i for v in FACILITIES.values() for i in v[3]} - set(material_names())), "materialNames": {i: material_names()[i] for i in sorted({i for v in FACILITIES.values() for i in v[3]})}, "serviceUnitConversionDefined": False}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
