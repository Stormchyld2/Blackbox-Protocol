#!/usr/bin/env python3
"""Individual review of every document awaiting author approval (2026-12-08). Reads the classification record and attaches, per document, what approval would decide,
what it depends on, and a recommendation. Nothing is approved or promoted. Usage: python3 -I tools/integrity/approval_review.py [--write]"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CLS = ROOT / "Development/Audits/PROPOSED-DOCUMENT-CLASSIFICATION-2026-12-07.json"
OUT = ROOT / "Development/Audits/AUTHOR-APPROVAL-DOCUMENT-REVIEW-2026-12-08.json"
# per-path decision text; an explicit entry for every document. (decides, depends on, recommendation)
SPECIFIC = {
 "Rules/World-Systems/F17B-Dead-Zone-Campaign-Date-Applicability.md": ("campaign-year filtering of the one Dead Zone catalogue", "176 local-item production dates and 15 chain dates (chronology gaps)", "approve the rule; keep the gaps open"),
 "Rules/World-Systems/F17C-Dead-Zone-Local-Candidates.md": ("seven-factor assessment and five activation states for 173 local candidates", "settlement resource data; production dates", "approve in principle; add settlement resource data later"),
 "Rules/World-Systems/F18C-Signal-Lost-Market-Procedure.md": ("Signal Lost market states, crisis pricing, category limits, 75% merchant baseline", "category purchase limits per market", "approve; limits stay category-specific"),
 "Rules/World-Systems/F20A-Agricultural-Production-Procedure.md": ("conversion table, shortage handling and livestock defaults (parameters already approved)", "energy basis for 26 foods; livestock date eligibility", "approve sections 5a and 5b; review livestock defaults"),
 "Rules/World-Systems/F22B-Property-Acquisition-and-Operating-Costs.md": ("acquisition routes after the lease formula was withdrawn", "F22G and materials values", "approve the routes; decide the purchase basis after material values"),
 "Rules/World-Systems/F22C-Property-Maintenance-and-Deterioration.md": ("backlog and recovery procedure (annual 10% already approved)", "DESIGN-NOTES 8.4 now reconciled", "approve"),
 "Rules/World-Systems/F22E-Ownership-and-Claims.md": ("Dead Zone claim ladder details (bases of holding already approved)", "settlement authority recognition", "approve"),
 "Rules/World-Systems/F22F-Facility-Service-Capacity.md": ("function-specific capacities, densities, staffing ratios", "playtest of densities", "approve the structure; adjust densities after play"),
 "Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md": ("reference valuation and rent procedure", "Core dollar package prices; wire valuation; land procedure for Core and Signal Lost", "hold the numbers; approve the procedure shape"),
 "Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md": ("crew mix, era factors, site factors, infrastructure rates (scales already approved)", "playtest", "approve the structure; adjust rates after play"),
 "Mechanics/Crafting-and-Construction/F22H-Construction-Materials-and-Equipment.md": ("17 material forms, trade units, six equipment records, DZ BVU", "Core dollar prices; date eligibility; wire valuation", "approve forms; hold prices and the wire value"),
 "Mechanics/Crafting-and-Construction/CONSTRUCTION-MATERIALS-FAMILIES.proposed.json": ("the data behind F22H", "F22H", "approve with F22H"),
 "World/Equipment-and-Commerce/DZ-FOOD-ENERGY-BASIS.proposed.json": ("researched energy bases for 26 catalogue foods (DR-01 Option B)", "author review of each value; jam jar size; dried meat reference; hard bread unit weight", "review value by value; RF-12 stays open until accepted"),
 "World/Equipment-and-Commerce/DZ-FOOD-PRICE-COMPARISON.proposed.json": ("observed food price comparison table (DR-04; prices and anchor unchanged)", "Proposed energy values (RF-12); unresolved dried food and in-shell shellfish", "review with the 26 food records; no price change"),
 "World/Equipment-and-Commerce/DZ-FOOD-AFFORDABILITY.proposed.json": ("data behind the DR-04 affordability analysis", "wage and price decision DR-26; playtest", "review with DR-26; observation only, no adjustment approved"),
 "Mechanics/Crafting-and-Construction/CRAFTING-RECIPES-CORE.json": ("50 Core recipes (D8)", "gameplay validation of recipes", "approve after a human crafting playtest"),
 "Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json": ("85 materials with R11 availability", "material BVU values", "approve for Core and Signal Lost; hold Dead Zone values"),
 "Mechanics/Crafting-and-Construction/CRAFTING-PURCHASE-REFERENCES.json": ("85 reference packages and 15 tool candidates", "package price review", "approve as reference quotes only"),
 "Mechanics/Crafting-and-Construction/CRAFTING-MARKETPLACE-CROSSWALK.json": ("marketplace mapping of crafting records", "none beyond the crafting data", "approve with the crafting data"),
 "Mechanics/Equipment-and-Economy/F18B-Cindrix-Financial-and-Purchase-Financing.md": ("numerical financing defaults (design direction approved)", "software owner's confirmation", "ratify defaults or revise"),
 "Rules/Optional-and-Configuration/F28A-Hero-Resource-and-Shared-Resolve.md": ("optional Resolve module", "playtest", "leave Proposed and disabled in every preset until playtested"),
}
OWNER_DEFAULT = {"Global History owner": ("canon history content", "Global History handoff and EX-06..EX-15 disclosure reconciliation", "decide in the Global History workstream; no mechanical effect"),
                 "manuscript workstream": ("frozen manuscript or scenario text", "publication approval and human playtest", "out of scope for this audit; creator publication decision"),
                 "creator": ("proposed content", "playtest where it is a rule or GM aid", "approve after playtest or hold")}


def build():
    c = json.loads(CLS.read_text())
    rows = []
    for path, r in sorted(c["documents"].items()):
        if r["class"] != "requires_author_approval":
            continue
        d, dep, rec = SPECIFIC.get(path) or OWNER_DEFAULT.get(r["decisionOwner"], OWNER_DEFAULT["creator"])
        if path.startswith("data/dead-zone/"):
            d, dep, rec = ("Dead Zone economy source file feeding the audited coupling checks", "dates (D4) and F17C assessment", "approve as internal data with the Dead Zone economy review")
        if path.startswith("data/visibility/"):
            d, dep, rec = ("internal disclosure governance data", "under-review exceptions (EX-06 to EX-15)", "approve as internal tooling only; under-review entries stay unapproved")
        if path.startswith("Resources/GM-Support/GM-1") or path.startswith("Resources/Reference/"):
            d, dep, rec = ("GM aid text and tables", "tabletop playtest", "approve after playtest or hold")
        rows.append({"path": path, "owner": r["decisionOwner"], "decides": d, "dependsOn": dep, "recommendation": rec, "rationale": r["rationale"]})
    return {"status": "Review record; nothing is approved or promoted", "count": len(rows), "documents": rows}


if __name__ == "__main__":
    out = build()
    if "--write" in sys.argv:
        OUT.write_text(json.dumps(out, indent=1) + "\n")
    else:
        print(json.dumps(out, indent=1))
