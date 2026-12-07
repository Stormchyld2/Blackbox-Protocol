#!/usr/bin/env python3
"""Property audit evidence (2026-12-07). Reproduces the numeric and catalogue facts the property audit report relies on.
No economic anchor is introduced: wages are the approved DZ labor wages and the lease formula is the PROPOSED F22B formula; both are used only
to expose their consequences. Usage: python3 -I tools/integrity/property_audit.py [--full]"""
import json, re, sys
from decimal import Decimal as D
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
LADDER = {1: 2, 2: 6, 3: 16, 4: 40, 5: 120, 6: 400, 7: 1200}   # DESIGN-NOTES 7.4 labor hours by scale
LEVEL = {1: 0, 2: 1, 3: 2, 4: 3, 5: 3, 6: 4, 7: 5}            # required competency level
WAGE = {0: D(2), 1: D(2), 2: D(3), 3: D(5), 4: D(8), 5: D(12)}  # approved DZ BVU per 8-hour labor day (level 1..5)
UPKEEP = D("0.10")
LEASE_MONTHS = 120
TERMS = ["lumber", "plywood", "nail", "concrete", "shingle", "insulation", "brick", "mortar", "cement", "timber"]
FILES = ["World/Equipment-and-Commerce/MARKET-PRODUCTS.json", "World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json", "World/Equipment-and-Commerce/MARKET-TOOLS-PRODUCTS.json"]


def upkeep_rows():
    rows = {}
    for scale, h in LADDER.items():
        wage = WAGE[LEVEL[scale]]
        labor_bvu = D(h) / 8 * wage
        up_h = D(h) * UPKEEP
        up_bvu = up_h / 8 * wage
        rows[str(scale)] = {"constructionHours": h, "upkeepHoursPerMonth": str(up_h), "upkeepFullTimeWeeksPerMonth": str((up_h / 40).quantize(D("0.01"))),
                            "upkeepPerYearVsBuild": str(UPKEEP * 12), "monthsUntilUpkeepEqualsBuildLabor": str((D(1) / UPKEEP).quantize(D("0.1"))),
                            "laborOnlyBuildBVU": str(labor_bvu), "upkeepBVUPerMonth": str(up_bvu.quantize(D("0.01"))),
                            "leasePriceShareBVU": str((labor_bvu / LEASE_MONTHS).quantize(D("0.01"))),
                            "upkeepShareOfLease": str((up_bvu / (up_bvu + labor_bvu / LEASE_MONTHS)).quantize(D("0.01")))}
    return rows


def catalogue_terms():
    out = {}
    for f in FILES:
        text = (ROOT / f).read_text(errors="ignore").lower()
        out[f] = {t: len(re.findall(r"\b" + t, text)) for t in TERMS}
    return out


def build():
    ft = {t: sum(v[t] for v in catalogue_terms().values()) for t in TERMS}
    return {"constructionLadderMaxHours": max(LADDER.values()), "upkeep": upkeep_rows(), "buildingMaterialProductHits": ft,
            "f22FileExists": (ROOT / "Mechanics/Crafting-and-Construction/F22-Construction-and-Settlements.md").exists(),
            "f22bUsesUndefinedFacilityHours": "Construction labor hours per facility type are not defined" in (ROOT / "Rules/World-Systems/F22B-Property-Acquisition-and-Operating-Costs.md").read_text()}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
