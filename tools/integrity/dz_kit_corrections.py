#!/usr/bin/env python3
"""Decision table for the six deficient cross-skill kits (creator request 2026-12-07).

Computes, from the catalogue and the kit records, what each proposed option would change (cost range, weight, BVU, era codes). The kit records
themselves are author-approved and are NOT modified: this is a decision aid only, generated from data so the numbers cannot drift.
Usage: python3 -I tools/integrity/dz_kit_corrections.py [--write]
"""
import json, pathlib, re, sys
from decimal import Decimal as D
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from dz_kits import evaluate, ROOT
import dz_occupations as occ

OUT = ROOT / "Development/Audits/DZ-KIT-CORRECTION-DECISIONS-2026-12-07.json"
INV = json.loads((ROOT / "World/Equipment-and-Commerce/STARTING-INVENTORIES.json").read_text())["byOccupation"]
CAT = (ROOT / "World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md").read_text()
RES = json.loads((ROOT / "Development/Audits/D13-DZ-KIT-ARCHETYPE-RESOLUTION-2026-12-06.json").read_text())["archetypes"]
from bvu_anchors import points, K
_, EQP = points()
# option: ("kit", id) adds a carried item; ("access", id) lists it as shared access, no carried change; None = no change
OPTIONS = {
    "O-225": [("A", "access", "EQ-125", "recommended: the hive is stationary apiary equipment, so list it as shared access"), ("B", "kit", "EQ-125", "carry it in the kit"), ("C", None, None, "no change")],
    "O-222": [("A", "access", "EQ-124", "recommended: a 50 lb feed bag is a bulk consumable, so list it as shared access"), ("B", "kit", "EQ-124", "carry one bag"), ("C", None, None, "no change")],
    "O-335": [("A", "access", "EQ-124", "recommended: bulk consumable as shared access; the animal itself is an asset reached through funds"), ("B", "kit", "EQ-124", "carry one bag"), ("C", None, None, "no change")],
    "O-247": [("A", "kit", "EQ-082", "recommended: binoculars (Surveillance, Search), Restricted rather than Rare in the Dead Zone"), ("B", "kit", "EQ-137", "magnifier and UV light, Rare in the Dead Zone"), ("C", None, None, "no change")],
    "O-342": [("A", None, None, "recommended: no change, general labor needs no observation aid"), ("B", "kit", "EQ-082", "add binoculars"), ("C", "kit", "EQ-137", "add magnifier and UV light")],
    "O-080": [("A", None, None, "recommended: no change, the medical items and rope already serve the practice; a veterinary archetype would be a catalogue addition"), ("B", "kit", "EQ-124", "carry one feed bag")],
}
APPROVED = {"O-225": "A", "O-222": "A", "O-335": "A", "O-247": "A", "O-342": "A", "O-080": "A"}  # creator decisions 2026-12-07
APPLIED_CARRIED = {"O-247": "EQ-082", "O-080": "EQ-146"}  # O-080: DR-17 (2026-12-09) added the bundled EQ-146 after the 2026-12-07 decision  # carried additions already in the kit record; the table shows the state before them
NAME = {"O-225": "Beekeeper", "O-222": "Dairy Farmer", "O-335": "Teamster", "O-247": "Community Safety Inspector", "O-342": "General Laborer", "O-080": "Livestock Healthcare Practitioner"}


def item(a):
    if a == "EQ-146":   # bundled kit, dollar price unset: no price bounds, valued by its own documented labor content
        rec = json.loads((ROOT / "World/Equipment-and-Commerce/EQ-146-VETERINARY-FIELD-KIT.json").read_text())
        return {"id": a, "name": rec["name"], "avail": rec["availability"], "weightOz": int(D(rec["weightOz"])), "minCents": 0, "maxCents": 0, "bvu": D(rec["dzBVU"]), "provisionalBvu": True}
    m = re.search(rf"\| {a} \| ([^|]*) \| ([^|]*) \| ([^|]*) \| ([^|]*) \| \$([\d,]+)–\$([\d,]+) \|", CAT)
    wt = m.group(4).strip()
    oz = sum(int(n) * (16 if u == "lb" else 1) for n, u in re.findall(r"(\d+) (lb|oz)", wt))
    pts = EQP.get(a) or RES[a]["points"]
    return {"id": a, "name": m.group(1), "avail": m.group(3), "weightOz": oz, "minCents": int(m.group(5).replace(",", "")) * 100, "maxCents": int(m.group(6).replace(",", "")) * 100,
            "bvu": D(pts) / K, "provisionalBvu": a not in EQP}


def build():
    ev = evaluate()
    kits = occ.build()
    out = {}
    for o, opts in OPTIONS.items():
        k, raw = kits[o], INV[o]
        base = {"weightOz": raw["referenceTotals"]["ordinary"]["weightOz"], "minCents": raw["referenceTotals"]["ordinary"]["referenceMinCents"], "maxCents": raw["referenceTotals"]["ordinary"]["referenceMaxCents"], "bvu": ev[o]["total"]}
        applied = APPLIED_CARRIED.get(o)
        if applied and applied in raw["items"]:
            it0 = item(applied)
            base = {"weightOz": base["weightOz"] - it0["weightOz"], "minCents": base["minCents"] - it0["minCents"], "maxCents": base["maxCents"] - it0["maxCents"], "bvu": base["bvu"] - it0["bvu"]}
        rows = []
        for key, mode, a, why in opts:
            r = {"option": key, "mode": mode, "why": why}
            if a:
                it = item(a)
                carried = mode == "kit"
                r.update({"item": {x: (str(it[x]) if x == "bvu" else it[x]) for x in it}, "quantity": 1 if carried else 0,
                          "kitDelta": {"weightOz": it["weightOz"] if carried else 0, "minCents": it["minCents"] if carried else 0, "maxCents": it["maxCents"] if carried else 0,
                                       "bvu": str(it["bvu"] if carried else D(0))},
                          "newKitBvu": str(base["bvu"] + (it["bvu"] if carried else 0)), "newKitWeightOz": base["weightOz"] + (it["weightOz"] if carried else 0),
                          "eraCodes": dict(zip(("blackboxProtocol", "signalLost", "deadZone"), it["avail"].split("/")))})
            else:
                r.update({"item": None, "quantity": 0, "kitDelta": {"weightOz": 0, "minCents": 0, "maxCents": 0, "bvu": "0"}, "newKitBvu": str(base["bvu"]), "newKitWeightOz": base["weightOz"]})
            rows.append(r)
        out[o] = {"name": NAME[o], "family": k["family"], "leadSkills": k["leadSkills"], "existingItems": [{"id": x["id"], "name": x["name"]} for x in k["items"] if x["id"] != applied], "existingAccessCandidates": [a["id"] for a in raw["accessCandidates"] if not (o in ("O-225", "O-222", "O-335") and a["source"] == "ordinary" and a["id"] in ("EQ-125", "EQ-124"))],
                  "approvedOption": APPROVED[o], "approvedBy": "creator, 2026-12-07",
                  "currentKit": {"weightOz": base["weightOz"], "minCents": base["minCents"], "maxCents": base["maxCents"], "bvu": str(base["bvu"])}, "options": rows}
    return out


if __name__ == "__main__":
    b = build()
    if "--write" in sys.argv:
        OUT.write_text(json.dumps({"status": "decision aid; kit records unchanged", "kits": b}, indent=1, ensure_ascii=False) + "\n")
    elif "--full" in sys.argv:
        print(json.dumps(b, ensure_ascii=False))
    else:
        for o, v in b.items():
            print(o, v["name"], v["currentKit"], [(r["option"], r["newKitBvu"], r["newKitWeightOz"]) for r in v["options"]])
