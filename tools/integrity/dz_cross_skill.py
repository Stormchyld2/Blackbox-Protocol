#!/usr/bin/env python3
"""Individual validation of the 53 cross-skill Dead Zone kits (creator decision 2026-12-07).

Cross-skill kits are acceptable and are NOT redesigned for spanning disciplines. Each of the 53 is validated against the creator's criteria:
functional relevance of every cross-skill item (with a stated justification class), canonical equipment references, quantity and era
availability, duplicate allocation and economic advantage, sufficiency to execute the occupation's activities (power and supply paths), and
the rule that owning equipment confers no skill. Deficiencies are listed per kit; nothing is removed.
Usage: python3 -I tools/integrity/dz_cross_skill.py [--summary | --write]
"""
import json, pathlib, sys, collections
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import dz_occupations as occ
from dz_kits import dz_kits, ROOT
from bvu_anchors import points, K

OUT = ROOT / "Development/Audits/DZ-CROSS-SKILL-KIT-VALIDATION-2026-12-07.json"
# justification classes for an item outside the occupation's own skills
GENERAL_UTILITY = {"EQ-029": "claw hammer", "EQ-030": "hand saw", "EQ-044": "tape measure and level", "EQ-045": "rope", "EQ-046": "duct tape and zip ties",
                   "EQ-048": "work gloves", "EQ-050": "utility knife", "EQ-051": "multitool", "EQ-055": "first aid kit", "EQ-138": "notebook and printed forms"}
SKILL_ALIAS = {"Mechanics": {"Crafting", "Construction", "Mechanics", "Resource Management"},
               "Computing": {"Research", "Computing", "Search", "Forensics", "Surveillance", "Communications", "Science"},
               "Search": {"Research", "Computing", "Search", "Forensics", "Surveillance"},
               "Medicine": {"Medicine", "Science"}, "Survival": {"Survival", "Navigation", "Endurance"}}
FAMILY_PURPOSE = {("Law Enforcement", "Communications"): "law-enforcement patrol and dispatch communication"}
POWER_SOURCES_PURCHASABLE = ["EQ-019", "EQ-014", "EQ-017", "EQ-018"]
ELECTRIC_PACKAGED = {"EQ-001", "EQ-023", "EQ-133"}  # catalogue package already includes batteries
STARTING_FUNDS = 100
# lead skills whose practice needs equipment in the kit, and the catalogue items that serve each; skills not listed need no kit equipment
LEAD_EQUIPMENT = {"Animal Husbandry": {"EQ-119", "EQ-123", "EQ-124", "EQ-125", "EQ-122", "EQ-146"},  # EQ-146 (veterinary field kit, DR-17 2026-12-09) supports Animal Husbandry checks for animals
                   "Search": {"EQ-137", "EQ-082", "EQ-135", "EQ-136", "EQ-079", "EQ-081"}}
# Vehicle Operation is exempt: a vehicle is not a kit item (STARTING-INVENTORIES.md, rules this implements)


def lead_equipment_missing(lead_skills, reach):
    """Lead skills whose designated equipment is neither carried nor ordinarily shared."""
    return [sk for sk in lead_skills if sk in LEAD_EQUIPMENT and not (LEAD_EQUIPMENT[sk] & set(reach))]


DECISIONS = {"O-225": "approved: Option A, hive EQ-125 as shared access", "O-222": "approved: Option A, feed bag EQ-124 as shared access", "O-335": "approved: Option A, feed bag EQ-124 as shared access",
             "O-247": "approved: add binoculars EQ-082 (70 to 82.5 BVU)", "O-342": "approved: no change", "O-080": "approved 2026-12-09 (DR-17): add the bundled EQ-146 veterinary field kit (57.62 BVU); previously approved no change until a canonical catalogue item existed"}
# proposed corrections for author approval: the kit record itself is an author-approved canonical file and is NOT edited by this review
PROPOSED_CORRECTIONS = {
    "O-225": {"add": ["EQ-125"], "why": "a Beekeeper kit has no beehive kit (EQ-125, common in all eras, 560 oz class modest); the seed packet set is a family-template carry-over"},
    "O-222": {"add": ["EQ-124"], "why": "a Dairy Farmer kit has no animal-care supply; one feed bag (EQ-124, consumable) serves the Animal Husbandry lead skill"},
    "O-335": {"add": ["EQ-124"], "why": "a Teamster kit has no animal-care supply; the animal itself is an asset reached by funds or GM-free access rules, not a kit item"},
    "O-080": {"add": ["EQ-146"], "why": "applied 2026-12-09 (DR-17): the bundled veterinary field kit EQ-146 closes the catalogue gap for the Animal Husbandry lead skill; the medical items and rope stay"},
    "O-342": {"add": ["EQ-137"], "why": "a General Laborer kit has no observation aid for the Search lead skill; the magnifier and UV light serves, or the author may accept the lead skill as unequipped"},
    "O-247": {"add": ["EQ-137"], "why": "a Community Safety Inspector kit has no inspection aid for the Search lead skill; the magnifier and UV light serves"},
}
RAW = json.loads((ROOT / "World/Equipment-and-Commerce/STARTING-INVENTORIES.json").read_text())["byOccupation"]


def justify(item, kit):
    if item["id"] in GENERAL_UTILITY:
        return "general-utility"
    skills = set(kit["leadSkills"]) | set(kit["allocationSkills"])
    al = set().union(*[SKILL_ALIAS.get(s, {s}) for s in item["needsSkill"]]) if item["needsSkill"] else set()
    if al & skills:
        return "skill-alias"
    for s in item["needsSkill"]:
        if (kit["family"], s) in FAMILY_PURPOSE:
            return "family-purpose"
    return "unjustified"


def validate():
    kits = occ.build()
    _, eq = points()
    arch = set(occ.ARCH)
    cheapest = min(eq[a] / K for a in POWER_SOURCES_PURCHASABLE)
    groups = collections.Counter(tuple(sorted(v["items"])) for v in dz_kits().values())
    out = {}
    for o, kit in kits.items():
        if "cross-skill-items" not in kit["flags"]:
            continue
        raw = RAW[o]
        ids = [x["id"] for x in kit["items"]]
        cross = [{"id": x["id"], "name": x["name"], "needs": x["needsSkill"], "justification": justify(x, kit)} for x in kit["items"] if x["alignment"] == "cross-skill"]
        electric = [x["id"] for x in kit["items"] if x["electric"] and x["id"] not in ELECTRIC_PACKAGED]
        has_source = any(x["powerSource"] for x in kit["items"])
        deficiencies = []
        if any(c["justification"] == "unjustified" for c in cross):
            deficiencies.append("unjustified-cross-skill-item")
        if any(i not in arch for i in ids):
            deficiencies.append("unknown-equipment-reference")
        if len(ids) != len(set(ids)):
            deficiencies.append("duplicate-item-in-kit")
        if set(ids) & set(raw["wellSupportedExtras"]):
            deficiencies.append("kit-item-repeated-in-extras")
        if any(x["dzAccess"] == "U" for x in kit["items"]) or raw["unavailableInEra"]:
            deficiencies.append("unavailable-in-era")
        reach = set(ids) | {a["id"] for a in raw["accessCandidates"] if a["source"] == "ordinary"}  # carried or ordinary shared access
        lead_missing = lead_equipment_missing(kit["leadSkills"], reach)
        if lead_missing:
            deficiencies.append("lead-skill-equipment-missing")
        if float(kit["bvu"]) >= STARTING_FUNDS:
            deficiencies.append("kit-value-at-or-above-funds")
        out[o] = {"name": kit["name"], "family": kit["family"], "bvu": kit["bvu"], "crossSkillItems": cross,
                  "references": {"allCanonical": all(i in arch for i in ids), "quantityPerItem": 1, "duplicates": len(ids) != len(set(ids))},
                  "era": {"unavailableItems": [x["id"] for x in kit["items"] if x["dzAccess"] == "U"], "unavailableInEra": raw["unavailableInEra"]},
                  "sharedFamilyBundle": groups[tuple(sorted(ids))] > 1,
                  "execution": {"electricItemsNeedingExternalPower": electric, "powerSourceInKit": has_source,
                                "purchasablePowerPath": f"cheapest listed power source {cheapest:g} BVU against {STARTING_FUNDS} BVU funds" if electric and not has_source else None},
                  "leadSkillEquipmentMissing": lead_missing, "proposedCorrection": PROPOSED_CORRECTIONS.get(o), "creatorDecision": DECISIONS.get(o), "ownershipConfersCompetency": False, "deficiencies": deficiencies, "verdict": "validated" if not deficiencies else ("accepted-no-change" if DECISIONS.get(o, "").endswith("no change") or "no change" in DECISIONS.get(o, "") else "deficiency-found")}
    return out


def summary(v):
    just = collections.Counter(c["justification"] for k in v.values() for c in k["crossSkillItems"])
    return {"kitsValidated": len(v), "validated": sum(k["verdict"] == "validated" for k in v.values()), "deficiencyFound": sum(k["verdict"] == "deficiency-found" for k in v.values()), "acceptedNoChange": sum(k["verdict"] == "accepted-no-change" for k in v.values()),
            "crossSkillItems": sum(len(k["crossSkillItems"]) for k in v.values()), "justification": dict(sorted(just.items())),
            "kitsSharingFamilyBundle": sum(k["sharedFamilyBundle"] for k in v.values()),
            "kitsWithElectricNeedingExternalPower": sum(bool(k["execution"]["electricItemsNeedingExternalPower"]) and not k["execution"]["powerSourceInKit"] for k in v.values()),
            "itemsRemoved": 0, "kitsEditedByReview": 0, "deficientKits": sorted(o for o, k in v.items() if k["verdict"] == "deficiency-found"), "acceptedNoChangeKits": sorted(o for o, k in v.items() if k["verdict"] == "accepted-no-change")}


if __name__ == "__main__":
    v = validate()
    if "--write" in sys.argv:
        OUT.write_text(json.dumps({"status": "proposed validation record; no kit changed", "summary": summary(v), "kits": v}, indent=1, ensure_ascii=False) + "\n")
    elif "--full" in sys.argv:
        print(json.dumps(v, ensure_ascii=False))
    else:
        print(json.dumps(summary(v), indent=1, ensure_ascii=False))
