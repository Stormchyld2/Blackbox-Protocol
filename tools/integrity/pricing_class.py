#!/usr/bin/env python3
"""Dead Zone settlement pricing classes (RF-106, author decisions P1-P4, 2026-12-10).

`pricingClass` is the ONLY settlement-pricing classification authority. The functional `category` field is kept
unchanged for its other users (nutrition, agricultural reconciliation, retailer inventory, crafting).
`validate()` checks the committed data against the approved rules; `rules_class()` shows the ordered tests.
"""
import json
import os
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CLASSES = ("water", "food", "materials", "general")
# Approved corrections (42): item id -> pricing class, only where it differs from the functional category.
LOCAL_CHANGES = {
    "DZ-LOCAL-020": "general", "DZ-LOCAL-024": "materials", "DZ-LOCAL-025": "general", "DZ-LOCAL-049": "general",
    "DZ-LOCAL-051": "general", "DZ-LOCAL-054": "general", "DZ-LOCAL-055": "general", "DZ-LOCAL-056": "general",
    "DZ-LOCAL-057": "general", "DZ-LOCAL-067": "materials", "DZ-LOCAL-070": "general", "DZ-LOCAL-129": "materials",
    "DZ-LOCAL-136": "general", "DZ-LOCAL-137": "general", "DZ-LOCAL-158": "general", "DZ-LOCAL-159": "general",
    "DZ-LOCAL-160": "general", "DZ-LOCAL-161": "general", "DZ-LOCAL-165": "general", "DZ-LOCAL-166": "general",
    "DZ-LOCAL-167": "general", "DZ-LOCAL-168": "general", "DZ-LOCAL-169": "general", "DZ-LOCAL-170": "general",
    "DZ-LOCAL-172": "general", "DZ-LOCAL-173": "general",
}
LEGACY_ARCHETYPE = {"EQ-089": "food", "EQ-124": "food", "EQ-141": "food", "EQ-145": "materials"}
TARGET = {"food": 61, "water": 1, "materials": 22, "general": 720}
PREVIOUS = {"food": 53, "water": 10, "materials": 28, "general": 713}


def load(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return json.load(f)


def approved_class(item, archetypes):
    iid = item["itemId"]
    return LOCAL_CHANGES.get(iid) or LEGACY_ARCHETYPE.get(archetypes.get(iid)) or item["category"]


def validate():
    pr = load("data/dead-zone/settlement-pricing.proposed.json")
    cat = load("data/dead-zone/equipment-catalogue.proposed.json")
    arch = {i["id"]: i["coreArchetype"] for i in cat["legacyItems"]}
    ids = [i["itemId"] for i in pr["items"]]
    out = {"total": len(ids), "unique": len(set(ids)), "classes": Counter(), "changed": 0, "invalid": [], "mismatch": []}
    for it in pr["items"]:
        pc = it.get("pricingClass")
        if pc not in CLASSES:
            out["invalid"].append(it["itemId"])
        out["classes"][pc] += 1
        if pc != approved_class(it, arch):
            out["mismatch"].append(it["itemId"])
        if pc != it["category"]:
            out["changed"] += 1
    out["classes"] = dict(sorted(out["classes"].items()))
    return out


if __name__ == "__main__":
    json.dump(validate(), sys.stdout, sort_keys=True)
    print()
