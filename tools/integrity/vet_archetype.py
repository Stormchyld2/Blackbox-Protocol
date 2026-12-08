#!/usr/bin/env python3
"""O-080 veterinary and animal-handling equipment archetype proposal (2026-12-07). Author decision: O-080 kit unchanged; develop the missing archetype and
submit it, with a proposed O-080 kit adjustment, for approval. A feed bag (EQ-124) is not a substitute. Nothing here changes the approved kit or any
catalogue. Components that already exist (first aid EQ-055, assessment EQ-060, medications EQ-064, hygiene EQ-065, rope EQ-045) are reused by staying in the
kit, not copied into the archetype. Dead Zone BVU is a labor-content value at the approved wage scale, never converted from dollars.
Usage: python3 -I tools/integrity/vet_archetype.py [--write]
"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "World/Equipment-and-Commerce/VETERINARY-ARCHETYPE.proposed.json"
WAGE = {1: D(2), 2: D(3), 3: D(5), 4: D(8), 5: D(12)}
# contents are animal-specific items only (ASSUMPTION: masses and hours)
CONTENTS = [("halter and lead", D(24), D(2)), ("hoof pick and trimming nippers", D(16), D(3)), ("large-animal dosing syringe and drench tube", D(10), D(3)),
            ("animal-safe antiseptic and wound dressings (consumable, 10 uses)", D(24), D(3)), ("restraint cord and twitch", D(12), D(1)), ("examination gloves (consumable, 10 pairs)", D(10), D(1))]
LABOR_LEVEL = 3
REUSED = {"EQ-055": "First aid kit (human): keeps its place in the kit; not for animals' wound care beyond supplies shared by use", "EQ-060": "Stethoscope and thermometer: assessment aid used for animals; no animal-specific copy is added",
          "EQ-064": "Common medications (assorted): nonprescription supplies; the archetype contains no medication", "EQ-065": "Hygiene and sanitation kit", "EQ-045": "Rope 15 m: ordinary handling gear"}
CURRENT = {"weightOz": 198, "minCents": 16500, "maxCents": 49000, "bvu": D(52)}   # DZ-KIT-CORRECTION-DECISIONS-2026-12-07.json, O-080
PRICE_CENTS = (6000, 18000)   # game-reference estimate range for the archetype (ASSUMPTION, comparable to EQ-055 $25-$75 and EQ-060 $25-$100)


def archetype():
    oz = sum(c[1] for c in CONTENTS)
    hours = sum(c[2] for c in CONTENTS)
    bvu = (hours / 8 * WAGE[LABOR_LEVEL]).quantize(D("0.01"))
    return {"id": "EQ-146", "name": "Veterinary and animal-handling kit", "status": "proposed", "saleUnit": "one kit",
            "purpose": "restrains, examines, doses and dresses livestock and working animals; supports Animal Husbandry and Medicine checks for animals only",
            "contents": [{"item": c[0], "weightOz": str(c[1]), "laborHours": str(c[2])} for c in CONTENTS], "weightOz": str(oz), "priceCentsRange": list(PRICE_CENTS),
            "availability": "C/C/Ra", "availabilityBasis": "Core common (farm supply); Signal Lost common; Dead Zone rare, special-order or salvage, never routine retail; proposed",
            "competencies": ["G-019 Livestock care", "DZ-G-015 Herd health observation"], "leadSkills": ["Animal Husbandry", "Medicine"],
            "access": "no licence for the equipment; contains no prescription medication; prescribing and independent veterinary practice follow the occupation's qualification and local law, never the kit",
            "maintenance": "clean and disinfect after each animal; the two consumable items are used up in 10 uses and restocked from EQ-064 style supplies; the tools do not wear in normal use",
            "distinctFrom": {"generalMedicalSupplies": "EQ-055, EQ-060, EQ-064 and EQ-065 are human care and assessment items", "ordinaryHandlingGear": "EQ-045 rope and EQ-124 feed are handling and feeding items; the kit adds restraint, hoof and dosing tools they lack"},
            "reusedComponents": REUSED, "dzBVU": str(bvu), "dzBVUMethod": f"labor content: {hours} hours at level {LABOR_LEVEL} ({WAGE[LABOR_LEVEL]} BVU per 8-hour day); no dollar conversion",
            "erasNote": "Dead Zone date eligibility: hand tools and handling gear exist in every campaign year; the consumables are the rare part (F17B)"}


def adjustment():
    a = archetype()
    new_oz = CURRENT["weightOz"] + int(D(a["weightOz"]))
    return {"approvedKitUnchanged": True, "optionsForApproval": [
        {"option": "A", "change": "add EQ-146 (1 kit) and keep all eight existing items", "weightOz": new_oz, "minCents": CURRENT["minCents"] + PRICE_CENTS[0], "maxCents": CURRENT["maxCents"] + PRICE_CENTS[1],
         "bvu": str(CURRENT["bvu"] + D(a["dzBVU"])), "recommended": True, "why": "closes the catalogue gap; the existing medical items and rope remain useful"},
        {"option": "B", "change": "no change to the kit; keep EQ-146 as a catalogue item and shared-access candidate only", "weightOz": CURRENT["weightOz"], "minCents": CURRENT["minCents"], "maxCents": CURRENT["maxCents"], "bvu": str(CURRENT["bvu"]), "recommended": False,
         "why": "leaves the occupation without its own animal tools, as the author noted"}],
            "notAnOption": "adding EQ-124 Livestock feed (bag): a feed bag does not resolve the deficiency (author decision 2026-12-07)", "kitsAreFree": True, "kitBVUFundsRule": "kits are free; BVU is evaluated as total starting advantage, not against the 100 BVU funds"}


def build():
    return {"archetype": archetype(), "kitAdjustment": adjustment(), "noCatalogueChanged": True, "feedBagRejected": True}


if __name__ == "__main__":
    out = build()
    if "--write" in sys.argv:
        OUT.write_text(json.dumps(out, indent=1) + "\n")
    else:
        print(json.dumps(out, indent=1))
