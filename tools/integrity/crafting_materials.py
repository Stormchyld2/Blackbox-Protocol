#!/usr/bin/env python3
"""Crafting materials reconciliation (creator direction 2026-12-07, block A).

Audits materials, packages, recipes, output definitions, tools, competencies, times and costs for internal consistency, finds missing
dependencies, circular chains and impossible production, and replaces the placeholder material availability "GM-established" with
availability from the approved R11 category rules (PROPOSED). Derives the Signal Lost and Dead Zone access of every recipe from its inputs
and tools. Dollar prices are never converted to Dead Zone BVU: the BVU reference values of materials remain a registered gap.
Usage: python3 -I tools/integrity/crafting_materials.py [--check | --apply | --full]
"""
import json, math, pathlib, re, sys, collections
ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "Mechanics/Crafting-and-Construction"
J = lambda p: json.loads(p.read_text())
MAT, PUR, REC = D / "CRAFTING-MATERIALS-AND-DISCIPLINES.json", D / "CRAFTING-PURCHASE-REFERENCES.json", D / "CRAFTING-RECIPES-CORE.json"
CORE = ROOT / "World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json"
OUT = ROOT / "Development/Audits/CRAFTING-MATERIALS-RECONCILIATION-2026-12-07.json"
CODE = {"cold_chain": "C/Ra", "durable_general": "C/C", "specialist_power": "C/Ra"}
PERISHABLE = {"MAT-055", "MAT-060", "MAT-061", "MAT-062", "MAT-069", "MAT-075"}  # fresh produce, milk, egg contents, starter, seedling, forage
SPECIALIST_FAMILIES = {"Electronics and service parts"}
ORDER = {"C": 0, "R": 1, "Ra": 2, "U": 3}


def category(m):
    if m["id"] in PERISHABLE:
        return "cold_chain"
    return "specialist_power" if m["family"] in SPECIALIST_FAMILIES else "durable_general"


def era_codes(av):
    parts = (av or "").split("/")
    return tuple(parts[-2:]) if len(parts) >= 2 else None


def worst(codes):
    return max(codes, key=lambda c: ORDER[c]) if codes else None


def audit():
    m, p, r, core = J(MAT), J(PUR), J(REC), J(CORE)
    M = {x["id"]: x for x in m["materials"]}
    P = {x["material_id"]: x for x in p["material_packages"]}
    R, O = r["recipes"], {x["id"]: x for x in r["output_definitions"]}
    skills = (ROOT / "Mechanics/Characters/SKILL-NOTES.md").read_text()
    tools = {t["id"]: t["availability"] for t in core["specialistCraftingTools"]}
    for pr in core["products"]:
        tools.setdefault(pr["id"], pr.get("availability"))
        tools.setdefault(pr.get("archetype"), pr.get("availability"))
    used = collections.Counter(i["material_id"] for x in R for i in x["inputs"])
    prob = collections.defaultdict(list)
    for x in R:
        for i in x["inputs"]:
            if i["material_id"] not in M: prob["unknown-material"].append(x["id"])
            elif M[i["material_id"]]["unit"] != i["unit"] or P[i["material_id"]]["unit"] != i["unit"]: prob["unit-mismatch"].append(x["id"])
        c = sum(i["quantity"] * P[i["material_id"]]["price_cents"] / P[i["material_id"]]["net_quantity"] for i in x["inputs"])
        f = sum(math.ceil(i["quantity"] / P[i["material_id"]]["net_quantity"]) * P[i["material_id"]]["price_cents"] for i in x["inputs"])
        if abs(round(c) - x["estimated_consumed_cost_cents"]) > 1: prob["consumed-cost-arithmetic"].append(x["id"])
        if f != x["estimated_full_package_cost_cents"]: prob["full-package-cost-arithmetic"].append(x["id"])
        if x["output"].get("definition_id") and x["output"]["definition_id"] not in O: prob["missing-output-definition"].append(x["id"])
        if x["labor_minutes"] > x["minimum_elapsed_minutes"] * x["capacity"]["max_workers"]: prob["labor-exceeds-elapsed-capacity"].append(x["id"])
        lead = x.get("lead_competency") or {}
        if not lead.get("id") or lead["id"] not in skills or not 1 <= lead.get("min_level", 0) <= 5: prob["competency"].append(x["id"])
        if x["capacity"]["stations"] < 1 or x["capacity"]["max_workers"] < 1: prob["capacity"].append(x["id"])
    outnames = {o["name"].lower() for o in O.values()}
    circular = [k for k, v in M.items() if v["name"].lower() in outnames]
    era = {}
    for x in R:
        sl, dz = [], []
        for i in x["inputs"]:
            c = era_codes(M[i["material_id"]].get("availability"))
            if c and re.fullmatch(r"[CR]a?", c[0]): sl.append(c[0]); dz.append(c[1])
        for t in x["tools"]:
            c = era_codes(tools.get(t))
            if c: sl.append(c[0]); dz.append(c[1])
        era[x["id"]] = {"signalLost": worst(sl), "deadZone": worst(dz)}
    dzc = collections.Counter(v["deadZone"] for v in era.values())
    return {"materials": len(M), "packages": len(P), "recipes": len(R), "inputs": sum(len(x["inputs"]) for x in R), "outputDefinitions": len(O),
            "materialsWithoutPackage": sorted(set(M) - set(P)), "unusedMaterials": len([k for k in M if not used[k]]),
            "multiPackageRecipes": sorted({x["id"] for x in R for i in x["inputs"] if i["quantity"] > P[i["material_id"]]["net_quantity"]}),
            "problems": {k: sorted(set(v)) for k, v in prob.items()}, "circularMaterialsEqualOutputs": circular,
            "outputModes": dict(collections.Counter(x["output"]["mode"] for x in R)),
            "placeholderMaterialAvailability": sum("GM-established" in v["availability"] or "contextual" in v["availability"] for v in M.values()),
            "placeholderPackageAvailability": sum("GM-established" in v["availability"] for v in P.values()),
            "recipeDeadZoneAccess": dict(sorted(dzc.items(), key=lambda kv: str(kv[0]))), "recipeEra": era,
            "categories": {k: category(v) for k, v in M.items()}, "bvuReferenceValuesForMaterials": 0, "bvuGap": "DZ BVU reference values and per-item component records for materials are not defined; never derive from dollar prices"}


def apply():
    m, p = J(MAT), J(PUR)
    M = {x["id"]: x for x in m["materials"]}
    for x in m["materials"]:
        cat = category(x)
        x["availability_category"] = cat
        x["availability"] = CODE[cat]
        x["availability_basis"] = "R11 category rule (proposed); replaces the placeholder 'contextual GM-established; no fixed era stock'"
    for x in p["material_packages"]:
        cat = category(M[x["material_id"]])
        x["availability_category"] = cat
        x["availability"] = CODE[cat]
        x["availability_basis"] = "R11 category rule (proposed); replaces 'GM-established; modern catalogue reference only'"
    MAT.write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n")
    PUR.write_text(json.dumps(p, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    if "--apply" in sys.argv:
        apply()
    a = audit()
    if "--write" in sys.argv:
        OUT.write_text(json.dumps(a, indent=1, ensure_ascii=False) + "\n")
    elif "--full" in sys.argv:
        print(json.dumps(a, ensure_ascii=False))
    else:
        print(json.dumps({k: v for k, v in a.items() if k not in ("recipeEra", "categories")}, indent=1, ensure_ascii=False))
