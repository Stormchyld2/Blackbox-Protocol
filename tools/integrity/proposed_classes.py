#!/usr/bin/env python3
"""Individual classification of every proposed document (creator direction 2026-12-07, block E).

Each document that the approval register finds (own header says proposed, draft, candidate or pending) plus named additions is classified by
hand, with its own evidence, into exactly one of: approved_canonical, requires_reconciliation, requires_author_approval, superseded,
rejected, reference_only. The class RECORDS what the document's own header or an owner ruling already establishes; it never promotes
anything. 'approved_canonical' needs a recorded approval in the document's own header. Nothing is rejected without a creator ruling.
Usage: python3 -I tools/integrity/proposed_classes.py [--write | --full]
"""
import json, pathlib, re, sys, collections
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import proposed_register as reg
OUT = ROOT / "Development/Audits/PROPOSED-DOCUMENT-CLASSIFICATION-2026-12-07.json"
CLASSES = ["approved_canonical", "requires_reconciliation", "requires_author_approval", "superseded", "rejected", "reference_only"]
AC, RR, RA, SU, RJ, RO = CLASSES
EXTRA = ["Rules/Optional-and-Configuration/F28A-Hero-Resource-and-Shared-Resolve.md"]
T = {}
def put(cls, owner, why, *paths):
    for p in paths:
        T[p] = (cls, owner, why)
GH = "Global History owner"
put(RA, GH, "Expanded history draft; the Global History workstream owns it and the creator decides.", "History/Core/05A-CORPORATE-HISTORY-IN-DEPTH.md", "History/Core/05H-CORPORATE-ORGANIZATION-AND-FACTION-INTEGRATION.md", "History/Core/06A-EVERYDAY-LIFE-AND-CULTURE-IN-DEPTH.md", "History/Shared/01A-GLOBAL-EVENTS-IN-DEPTH.md", "History/Shared/02A-NOTABLE-PEOPLE-IN-DEPTH.md", "History/Shared/03A-CONFLICTS-AND-INCIDENTS-IN-DEPTH.md", "History/Shared/04A-HISTORICAL-LOCATIONS-IN-DEPTH.md", "History/Signal-Lost/07A-SIGNAL-LOST-HISTORY-IN-DEPTH.md")
put(RA, GH, "Header: proposed setting canon for editorial approval.", "History/Core/BLACKBOX-PROTOCOL-ALTERNATE-HISTORY.md")
put(RA, GH, "GM-facing proposed canon for review; never player-facing.", "History/GM-Classified/BLACKBOX-PROTOCOL-GM-SECRET-HISTORY.md")
put(RO, GH, "Planning notes that capture directions, not canon.", "History/GM-Classified/HW-10-CLASSIFIED-OPERATIONS-INITIAL-OUTLINE-GM.md")
put(AC, "creator", "Header: the decisions are approved; newly proposed incidents in other drafts stay provisional.", "History/Reference/CORE-SETTING-CANON-DECISIONS.md")
put(RR, GH, "Creative direction approved, but dates and local names are working continuity pending era chronology; also exception EX-12 under review.", "History/Shared/HERITAGE-RANCH-AND-SETTLEMENT-THREE-ERA-HISTORY.md")
put(RO, "auditor", "Verbatim extracts of the world foundation kept as design notes, not an independent source.", "Adventures/Core/BRIAR-HOLLOW-DESIGN-NOTES.md")
put(AC, "creator", "Header: F07.1 approved 2026-12-01; the subsections implement it and carry the canonical numbers.", "Mechanics/Characters/F07.2-F07.12-Character-Creation-Requirements.md")
put(RA, "creator", "Recipes, materials and purchase references are proposed; D10/D11 accepted at validation status only, D8 recipe approval pending.", "Mechanics/Crafting-and-Construction/CRAFTING-MARKETPLACE-CROSSWALK.json", "Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json", "Mechanics/Crafting-and-Construction/CRAFTING-PURCHASE-REFERENCES.json")
put(RA, "creator", "Header corrected 2026-12-07 (50 proposed; CR-BP-045 mapped to DZ-G-096). Recipe approval (D8) remains the creator's.", "Mechanics/Crafting-and-Construction/CRAFTING-RECIPES-CORE.json")
put(RA, "creator", "Design direction approved but numerical defaults proposed; the former F18B name collision was resolved by renumbering the Signal Lost market procedure F18C (2026-12-07).", "Mechanics/Equipment-and-Economy/F18B-Cindrix-Financial-and-Purchase-Financing.md")
put(RA, "creator", "Publication concept approved; the data authority lies elsewhere and the book text awaits approval.", "Publications/Equipment-Compendium/EQUIPMENT-COMPENDIUM.md")
put(RA, "manuscript workstream", "Frozen manuscript or scenario text awaiting creator publication approval and playtest.", "Publications/Quick-Start-Rules/Manuscript/THE-LATE-RETURN.md", "Publications/Quick-Start-Rules/QUICK-START-RULES.md", "Publications/Zero-Day/Manuscript/DEAD-AIR.md", "Publications/Zero-Day/Manuscript/HANDOUT-PAGES.md")
put(RA, "creator", "Proposed GM aid awaiting approval and playtest.", "Resources/GM-Support/GM-11-RANDOM-TABLES-AND-GENERATORS.md", "Resources/GM-Support/GM-13-HANDOUTS-AND-PROPS.md", "Resources/GM-Support/GM-16-SESSION-ZERO.md", "Resources/GM-Support/GM-17-OPTIONAL-CIRCUMSTANCES-AND-ACTIVITY-EXAMPLES.md", "Resources/Reference/RANDOM-TABLES.json")
put(RR, "creator", "Scarcity wording disagrees with the authoritative F18C (publication register PR-002); handbook text is frozen.", "Resources/GM-Support/GM-12-REWARDS-AND-TREASURE-GUIDANCE.md")
put(RA, "creator", "Core and Signal Lost boards approved, Dead Zone board still proposed.", "Resources/Reference/MISSION-BOARDS.md")
put(AC, "creator", "Header: approved by Jason 2026-11-25.", "Resources/Reference/SUPPORTING-CONTENT.md", "World/Setting/HAZARDS-AND-ANIMALS.md", "World/Setting/ORGANIZATIONS.md", "World/Setting/REGIONS-AND-SETTLEMENTS.md", "World/Equipment-and-Commerce/STARTING-INVENTORIES.md")
put(RA, "creator", "Proposed, playtest required.", "Rules/Characters/F07B-Languages.md", "Rules/World-Systems/F19D-Exploration-and-Extended-Activities.md", "Rules/Characters/F10A-Everyday-Life-and-Personal-Development.md")
put(AC, "creator", "Header: approved design philosophy (reconciled 2026-11-27).", "Rules/Foundation/F01-GAME-IDENTITY.md")
put(RR, "auditor", "Definitions approved; the Proposed rule reference table was added 2026-12-07 and must track further changes until the Proposed rules are decided.", "Rules/GLOSSARY-AND-RULES-INDEX.md")
put(RA, "creator", "Proposed by this audit under creator decisions; numbers need creator approval.", "Rules/World-Systems/F17B-Dead-Zone-Campaign-Date-Applicability.md", "World/Equipment-and-Commerce/DZ-FOOD-ENERGY-BASIS.proposed.json", "World/Equipment-and-Commerce/DZ-FOOD-PRICE-COMPARISON.proposed.json", "World/Equipment-and-Commerce/DZ-FOOD-AFFORDABILITY.proposed.json", "Rules/World-Systems/F22C-Property-Maintenance-and-Deterioration.md", "Rules/World-Systems/F22E-Ownership-and-Claims.md", "Rules/World-Systems/F22F-Facility-Service-Capacity.md", "Rules/World-Systems/F17C-Dead-Zone-Local-Candidates.md", "World/Equipment-and-Commerce/DZ-LOCAL-CANDIDATE-ASSESSMENT.proposed.json", "Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md", "Mechanics/Crafting-and-Construction/F22H-Construction-Materials-and-Equipment.md", "Mechanics/Crafting-and-Construction/CONSTRUCTION-MATERIALS-FAMILIES.proposed.json", "Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md", "Rules/World-Systems/F18C-Signal-Lost-Market-Procedure.md", "Rules/World-Systems/F20A-Agricultural-Production-Procedure.md", "Rules/World-Systems/F22B-Property-Acquisition-and-Operating-Costs.md")
put(RR, "auditor", "Approved scope, but 'The GM approves any starting asset' is a GM-authority placeholder; F22B proposes the replacement.", "Rules/World-Systems/F22A-Property-and-Headquarters.md")
put(RO, "auditor", "Software companion concept; software is out of scope.", "World/Characters/CHARACTER-COMPANION.md")
put(SU, "inventory owner", "Legacy per CATALOGUE-AUTHORITY-INDEX.md: superseded by the two authoritative catalogues; kept as provenance.", "World/Equipment-and-Commerce/MARKET-TOOLS-PRODUCTS.json", "World/Equipment-and-Commerce/MARKET-VEHICLES-R9.json", "World/Equipment-and-Commerce/RETAIL-EXPANSION-DRAFT.json")
put(RO, "inventory owner", "Merchandising and authoring plan, not a data authority.", "World/Equipment-and-Commerce/MARKETPLACE-TOOLS-EXPANSION.md")
put(AC, "creator", "Header: approved retailer names; inventory targets are planning targets only, not stock.", "World/Equipment-and-Commerce/RETAILER-REGISTRY.json")
put(RA, GH, "Proposed Core setting expansion for editorial review; also carries reviewed disclosure items.", "World/Setting/CORE-WORLD-AND-CAMPAIGN-FOUNDATION.md")
put(RA, GH, "Approved scope; new individual content remains proposed until reviewed.", "World/Setting/DEAD-ZONE-WORLD-EXPANSION.md")
put(RA, "creator", "Dead Zone economy sources feeding audited H05 couplings; the inventory owner has not classified them; D4 still open for dates.", "data/dead-zone/commerce-channels.proposed.json", "data/dead-zone/equipment-catalogue.proposed.json", "data/dead-zone/proprietor-identities.proposed.json", "data/dead-zone/settlement-payments.proposed.json", "data/dead-zone/settlement-pricing.proposed.json", "data/dead-zone/supplier-operations.proposed.json")
put(RA, "creator", "Internal disclosure governance data; approve only as internal tooling; under-review entries are not approved.", "data/visibility/disclosure-exceptions.proposed.json", "data/visibility/h05-cross-application-contract.proposed.json", "data/visibility/h05-economic-projection.proposed.json", "data/visibility/h05-editorial-decisions.proposed.json", "data/visibility/h05-source-register.proposed.json", "data/visibility/player-facing-disclosure-baseline.proposed.json")
put(RA, "creator", "Resolve is an optional module: Proposed and disabled in every preset; the reference model is not final approval.", "Rules/Optional-and-Configuration/F28A-Hero-Resource-and-Shared-Resolve.md")


put(RA, "creator", "Unapproved B1 and B2 supplemental-subsistence mechanisms for a separate decision (DR-26); no rule, rate or entitlement is authorized.", "Rules/World-Systems/F20C-Dead-Zone-Supplemental-Subsistence-Proposals.md")


put(RA, "creator", "Provisional household food production procedure (DR-26B); not executable for tenants until the tenant payment rule is decided; no rate or entitlement is authorized.", "Rules/World-Systems/F20D-Dead-Zone-Household-Food-Production.md")


put(AC, "creator", "Header: creator-approved cross-era corporate continuity and historical planning baseline (2026-12-09); restricted internal-GM planning material, not player-facing. Biographies, successor identities, dates, regional histories and disclosure review stay unresolved; not a mechanical rule or availability authority.", "History/Shared/CORPORATE-CONTINUITY-MATRIX.md")


put(RO, GH, "Historical handoff only; deferred mechanical review, not a rule or implementation authorization.", "History/Reference/DZ-INF-MECHANICAL-REQUIREMENTS.md")

def header(path):
    p = ROOT / path
    if path.endswith(".md"):
        h = "\n".join(p.read_text(encoding="utf-8").split("\n")[:30])
        m = re.search(r"(?im)^\**status\**:?\**\s*(.{0,200})", h)
        return (m.group(1).strip() if m else h[:200]).replace("\n", " ")
    return json.loads(p.read_text()).get("status", "proposed")


def universe():
    return sorted({f for f, _ in reg.scan()} | set(EXTRA))


def build():
    rows = {}
    for path in universe():
        cls, owner, why = T[path]
        rows[path] = {"class": cls, "decisionOwner": owner, "rationale": why, "headerEvidence": str(header(path))[:160]}
    return rows


def summary(rows):
    c = collections.Counter(v["class"] for v in rows.values())
    return {"documents": len(rows), **{k: c.get(k, 0) for k in CLASSES}, "unclassified": sorted(set(universe()) - set(T)), "classifiedButNotProposed": sorted(set(T) - set(universe()))}


if __name__ == "__main__":
    rows = build()
    if "--write" in sys.argv:
        OUT.write_text(json.dumps({"status": "classification record; records existing approvals, promotes nothing", "summary": summary(rows), "documents": rows}, indent=1, ensure_ascii=False) + "\n")
    elif "--full" in sys.argv:
        print(json.dumps({"summary": summary(rows), "documents": rows}, ensure_ascii=False))
    else:
        print(json.dumps(summary(rows), indent=1))
