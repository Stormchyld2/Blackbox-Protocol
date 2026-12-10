#!/usr/bin/env python3
"""RF-106 pricing-class PROPOSAL (not applied). Reads settlement-pricing.proposed.json, applies the proposed
ordered rules (water, food, materials, general) via explicit per-item overrides, reports differences from the
current `category`. Writes nothing to data. Factors for water, materials and general stay inactive."""
import json
import os
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# item id -> proposed pricing class, only where it differs from the current category
LOCAL_CHANGES = {
    "DZ-LOCAL-020": "general", "DZ-LOCAL-024": "materials", "DZ-LOCAL-025": "general", "DZ-LOCAL-049": "general",
    "DZ-LOCAL-051": "general", "DZ-LOCAL-054": "general", "DZ-LOCAL-055": "general", "DZ-LOCAL-056": "general",
    "DZ-LOCAL-057": "general", "DZ-LOCAL-067": "materials", "DZ-LOCAL-070": "general", "DZ-LOCAL-129": "materials",
    "DZ-LOCAL-136": "general", "DZ-LOCAL-137": "general", "DZ-LOCAL-158": "general", "DZ-LOCAL-159": "general",
    "DZ-LOCAL-160": "general", "DZ-LOCAL-161": "general", "DZ-LOCAL-165": "general", "DZ-LOCAL-166": "general",
    "DZ-LOCAL-167": "general", "DZ-LOCAL-168": "general", "DZ-LOCAL-169": "general", "DZ-LOCAL-170": "general",
    "DZ-LOCAL-172": "general", "DZ-LOCAL-173": "general",
}
# legacy Core archetypes whose products are not 'general' under the proposed rules
LEGACY_ARCHETYPE = {"EQ-089": "food", "EQ-124": "food", "EQ-141": "food", "EQ-145": "materials"}


def load(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return json.load(f)


def report():
    pr = load("data/dead-zone/settlement-pricing.proposed.json")
    cat = load("data/dead-zone/equipment-catalogue.proposed.json")
    arch = {i["id"]: i["coreArchetype"] for i in cat["legacyItems"]}
    cur, new = Counter(), Counter()
    changes = []
    for it in pr["items"]:
        iid = it["itemId"]
        p = LOCAL_CHANGES.get(iid) or LEGACY_ARCHETYPE.get(arch.get(iid)) or it["category"]
        cur[it["category"]] += 1
        new[p] += 1
        if p != it["category"]:
            changes.append({"id": iid, "from": it["category"], "to": p, "quoteMode": it["quoteMode"]})
    return {"items": len(pr["items"]), "current": dict(sorted(cur.items())), "proposed": dict(sorted(new.items())),
            "changed": len(changes), "localChanged": sum(1 for c in changes if c["id"].startswith("DZ-LOCAL")),
            "legacyChanged": sum(1 for c in changes if not c["id"].startswith("DZ-LOCAL")), "changes": changes}


if __name__ == "__main__":
    json.dump(report(), sys.stdout, sort_keys=True)
    print()
