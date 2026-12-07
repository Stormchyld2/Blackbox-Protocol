#!/usr/bin/env python3
"""S4 dependency analysis (creator direction 2026-12-07, block 4): why Core crafting recipes cannot all run, and a proposed resolution.

S4 stays BLOCKED until the creator approves D10 and D11; this tool does not unblock it by decree. It identifies each blocking
dependency, tests substitutions against the authoritative Core catalogue, and records a PROPOSED resolution. Nothing is added to the
catalogue and no competency is invented.
Usage: python3 -I tools/integrity/crafting_s4.py [--write]
"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
J = lambda p: json.loads((ROOT / p).read_text())
OUT = ROOT / "Development/Audits/S4-DEPENDENCY-RESOLUTION-2026-12-07.json"
# Substitution verdicts against the CURRENT catalogue (id -> catalogued archetype, verdict). Everything else has no catalogued equivalent.
SUBSTITUTES = {
    "CT-009": {"candidate": "EXP-1052", "name": "Shipping scale, 25 lb capacity", "verdict": "adequate for mass measurement; the tool's scope is mass measurement with no automatic food safety"},
    "CT-013": {"candidate": "TL-0064", "name": "Manual grain scoop", "verdict": "partial: covers the scoop, not the measuring pail; not a full equivalent"},
}
# Proposed availability uses only R11 category rules already approved; never a GM-authority placeholder.
PROPOSED_RULE = {"CT-003": "specialist_power", "CT-016": "facility_specialist_vehicle"}
RULE_CODE = {"durable_general": "C/C", "specialist_power": "C/Ra", "facility_specialist_vehicle": "R/Ra"}


def build():
    recipes = J("Mechanics/Crafting-and-Construction/CRAFTING-RECIPES-CORE.json")["recipes"]
    cand = {x["id"]: x for x in J("Mechanics/Crafting-and-Construction/CRAFTING-PURCHASE-REFERENCES.json")["specialist_tool_candidates"]}
    core = J("World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json")["products"]
    own = {p.get("archetype") for p in core} | {p["id"] for p in core}
    used, blocked = {}, []
    for r in recipes:
        if str(r["status"]).startswith("blocked") or not (r.get("lead_competency") or {}).get("id"):
            blocked.append({"recipe": r["id"], "name": r["name"], "needs": "a governing competency (D10)", "tools": r["tools"]})
        for t in r["tools"]:
            if t not in own:
                used.setdefault(t, []).append(r["id"])
    tools = []
    for t in sorted(used):
        c = cand[t]
        rule = PROPOSED_RULE.get(t, "durable_general")
        tools.append({"id": t, "name": c["name"], "discipline": c["discipline_id"], "recipes": used[t], "priceCents": c["price_cents"], "weightOz": c["weight_oz"],
                      "currentAvailability": c["availability"], "currentAvailabilityIsPlaceholder": c["availability"] == "GM-established",
                      "proposedRule": rule, "proposedAvailability": RULE_CODE[rule], "substitution": SUBSTITUTES.get(t, {"candidate": None, "verdict": "no catalogued equivalent"})})
    runnable = [r["id"] for r in recipes if r["id"] not in {b["recipe"] for b in blocked} and not [t for t in r["tools"] if t not in own]]
    return {"status": "proposed resolution; S4 stays BLOCKED until D10 and D11 are approved", "recipes": len(recipes), "runnable": len(runnable),
            "specialistToolsUsed": len(tools), "recipesBlockedByTool": len({r for t in tools for r in t["recipes"]} - {b["recipe"] for b in blocked}), "toolsWithPlaceholderAvailability": sum(t["currentAvailabilityIsPlaceholder"] for t in tools),
            "toolsWithAdequateSubstitute": sum(t["substitution"]["candidate"] is not None and t["substitution"]["verdict"].startswith("adequate") for t in tools),
            "blockedByCompetency": blocked, "tools": tools}


if __name__ == "__main__":
    b = build()
    if "--write" in sys.argv:
        OUT.write_text(json.dumps(b, indent=1, ensure_ascii=False) + "\n")
    elif "--full" in sys.argv:
        print(json.dumps(b, ensure_ascii=False))
    else:
        print(json.dumps({k: v for k, v in b.items() if k not in ("tools",)}, indent=1, ensure_ascii=False))
