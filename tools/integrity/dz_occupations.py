#!/usr/bin/env python3
"""Dead Zone occupation-kit holistic review (creator direction 2026-12-07, block 3).

Reads all 121 Dead Zone kits and classifies every kit item by Dead Zone access code, occupational alignment, power / consumable /
maintenance dependency and historical eligibility. NOTHING is removed or changed: kits stay free (D1), rare and restricted items
stay, and the output is a PROPOSED review record. Dependency classes below are derived from the catalogue's own gameplay notes
(World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md) and are review flags, not new rules.
Usage: python3 -I tools/integrity/dz_occupations.py [--summary | --kit O-015 | --write]
"""
import json, pathlib, re, sys, collections
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from dz_kits import dz_kits, evaluate, dz_access, FUNDS, ROOT

CAT = (ROOT / "World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md").read_text()
PKG = (ROOT / "Mechanics/Characters/OCCUPATION-PACKAGES.md").read_text()
OUT = ROOT / "Development/Audits/DZ-OCCUPATION-KIT-REVIEW-2026-12-07.json"

# dependency classes, keyed by archetype, taken from the catalogue gameplay notes (review flags only)
ELECTRIC = {"EQ-001", "EQ-002", "EQ-003", "EQ-005", "EQ-006", "EQ-012", "EQ-013", "EQ-017", "EQ-021", "EQ-023", "EQ-024", "EQ-025", "EQ-038", "EQ-039",
            "EQ-040", "EQ-061", "EQ-081", "EQ-109", "EQ-126", "EQ-130", "EQ-131", "EQ-133", "EQ-134", "EQ-139"}
POWER_SOURCE = {"EQ-007", "EQ-013", "EQ-014", "EQ-015", "EQ-017", "EQ-018", "EQ-019", "EQ-021", "EQ-022"}
FUEL = {"EQ-015", "EQ-026", "EQ-042", "EQ-054", "EQ-074", "EQ-114", "EQ-110", "EQ-111", "EQ-112", "EQ-113", "EQ-115"}
CONSUMABLE = {"EQ-011", "EQ-016", "EQ-027", "EQ-028", "EQ-046", "EQ-055", "EQ-056", "EQ-057", "EQ-058", "EQ-064", "EQ-066", "EQ-071", "EQ-075", "EQ-077",
              "EQ-078", "EQ-088", "EQ-089", "EQ-094", "EQ-105", "EQ-124", "EQ-127", "EQ-129", "EQ-135", "EQ-141", "EQ-142", "EQ-143", "EQ-144", "EQ-145"}
MAINTENANCE = {"EQ-003", "EQ-015", "EQ-042", "EQ-054", "EQ-101", "EQ-102", "EQ-103", "EQ-104", "EQ-110", "EQ-111", "EQ-112", "EQ-113", "EQ-114", "EQ-115",
               "EQ-119", "EQ-122", "EQ-123", "EQ-125", "EQ-063"}
GENERAL_SECTIONS = {"Lighting", "Protection", "Survival and shelter", "Trade goods", "Power"}


def archetypes():
    sec, skill, out = None, None, {}
    for l in CAT.splitlines():
        m = re.match(r"### (.*)", l)
        if m:
            sec, skill = m.group(1), None
        m = re.match(r"Required skill \(typical\): ([^.]*)\.", l)
        if m:
            skill = m.group(1)
        m = re.match(r"\| (EQ-\d+) \| ([^|]*) \| ([^|]*) \| ([^|]*) \|", l)
        if m and m.group(1) not in out and sec and skill is not None:
            out[m.group(1)] = {"name": m.group(2).strip(), "notes": m.group(3).strip(), "section": sec, "skill": skill}
    return out


def profiles():
    out = {}
    for m in re.finditer(r"### (O-\d+) — (.*?) \((.*?)\)\n(.*?)(?=\n### |\Z)", PKG, re.S):
        body = m.group(4)
        a = re.search(r"primary general allocation[^:]*: ([^\n]*)", body)
        q = re.search(r"Qualified baseline: ([^\n]*)", body)
        out[m.group(1)] = {"setting": m.group(3),
                           "allocationSkills": [s.split(" +")[0].strip() for s in a.group(1).split(";") if " +" in s] if a else [],
                           "baselineCompetencies": re.findall(r"\b([GP]-\d{3})\b", q.group(1)) if q else []}
    return out


ARCH, PROF, ACC = archetypes(), profiles(), dz_access()


def item_review(i, skills):
    a = ARCH[i]
    need = [s.strip() for s in a["skill"].split("/")] if a["skill"] != "none" else []
    aligned = bool(set(need) & skills)
    cls = "general-support" if (a["section"] in GENERAL_SECTIONS or not need) else "aligned" if aligned else "cross-skill"
    return {"id": i, "name": a["name"], "section": a["section"], "dzAccess": ACC.get(i, ""), "alignment": cls,
            "needsSkill": need, "electric": i in ELECTRIC, "fuel": i in FUEL, "consumable": i in CONSUMABLE, "maintenance": i in MAINTENANCE,
            "powerSource": i in POWER_SOURCE}


def baseline_items():
    """Items present in every Dead Zone kit: the universal Dead Zone baseline (water bottle, oil lamp, wool blanket)."""
    sets = [set(k["items"]) for k in dz_kits().values()]
    return set.intersection(*sets)


def review_kit(o, k, ev):
    p = PROF[o]
    skills = set(k["leadSkills"]) | set(p["allocationSkills"])
    items = [item_review(i, skills) for i in k["items"]]
    ids = set(k["items"])
    electric = [x["id"] for x in items if x["electric"]]
    covered = bool(ids & POWER_SOURCE) or not electric
    flags = []
    if any(x["alignment"] == "cross-skill" for x in items):
        flags.append("cross-skill-items")
    if electric and not covered:
        flags.append("electric-items-external-power")
    if any(x["fuel"] and x["id"] not in baseline_items() for x in items):
        flags.append("fuel-dependent")
    if any(x["maintenance"] for x in items):
        flags.append("maintenance-dependent")
    if any(x["dzAccess"] == "U" for x in items):
        flags.append("unavailable-item")
    return {"id": o, "name": k["name"], "family": k["family"], "bvu": f"{ev['total']:.2f}", "provisionalBvu": bool(ev["proposedItems"]),
            "atOrAboveFunds": ev["total"] >= FUNDS, "leadSkills": k["leadSkills"], "allocationSkills": p["allocationSkills"],
            "baselineCompetencies": p["baselineCompetencies"], "items": items,
            "counts": {"items": len(items), "rare": sum(x["dzAccess"] == "Ra" for x in items), "restricted": sum(x["dzAccess"] == "R" for x in items),
                       "electric": len(electric), "consumable": sum(x["consumable"] for x in items), "maintenance": sum(x["maintenance"] for x in items)},
            "flags": flags, "holisticStatus": "package-review-flagged" if flags else "package-coherent"}


def build():
    ev = evaluate()
    kits = {o: review_kit(o, k, ev[o]) for o, k in dz_kits().items()}
    return kits


def summary(kits):
    c = collections.Counter(f for k in kits.values() for f in k["flags"])
    idx = [o for o, k in kits.items() if k["atOrAboveFunds"]]
    return {"kits": len(kits), "universalBaselineItems": sorted(baseline_items()), "kitsWithRare": sum(k["counts"]["rare"] > 0 for k in kits.values()),
            "kitsWithRestricted": sum(k["counts"]["restricted"] > 0 for k in kits.values()),
            "kitsWithLaptop": sum(any(x["id"] == "EQ-130" for x in k["items"]) for k in kits.values()),
            "kitsAtOrAboveFunds": [kits[o]["name"] for o in idx], "flagCounts": dict(sorted(c.items())),
            "kitsCoherent": sum(k["holisticStatus"] == "package-coherent" for k in kits.values()),
            "kitsWithoutBaselineCompetencies": sum(not k["baselineCompetencies"] for k in kits.values()),
            "itemsRemovedByReview": 0, "unavailableItemsInKits": sum("unavailable-item" in k["flags"] for k in kits.values())}


if __name__ == "__main__":
    kits = build()
    a = sys.argv[1:]
    if "--write" in a:
        OUT.write_text(json.dumps({"status": "proposed review record; no kit changed", "summary": summary(kits), "kits": kits}, indent=1, ensure_ascii=False) + "\n")
    elif "--kit" in a:
        print(json.dumps(kits[a[a.index("--kit") + 1]], indent=1, ensure_ascii=False))
    else:
        print(json.dumps(summary(kits), indent=1, ensure_ascii=False))
