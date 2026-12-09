#!/usr/bin/env python3
"""Apply the creator-approved Dead Zone kit corrections of 2026-12-07 (decisions on the six-kit decision table).

Approved: O-225 Beekeeper lists the beehive kit EQ-125, and O-222 Dairy Farmer and O-335 Teamster list the feed bag EQ-124, as SHARED ACCESS
(not carried); O-247 Community Safety Inspector adds binoculars EQ-082 to the carried kit (70 to 82.5 BVU, Dead Zone Restricted, unchanged
acquisition rules); O-342 General Laborer and O-080 Livestock Healthcare Practitioner: no change. The thirteen specialist tools are not used.
Usage: python3 -I tools/integrity/kit_corrections_apply.py [--apply | --check]
"""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
JS = ROOT / "World/Equipment-and-Commerce/STARTING-INVENTORIES.json"
MD = ROOT / "World/Equipment-and-Commerce/STARTING-INVENTORIES.md"
CAT = (ROOT / "World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md").read_text()
ACCESS = {"O-225": "EQ-125", "O-222": "EQ-124", "O-335": "EQ-124"}
CARRY = {"O-247": "EQ-082"}
NO_CHANGE = ["O-342"]
BUNDLED = {"O-080": "EQ-146"}   # DR-17, 2026-12-09: the bundled veterinary field kit (applied by eq146_vet_kit.py)
REASON = "bulky shared equipment; shared access, not carried (creator decision 2026-12-07)"


def item(a):
    m = re.search(rf"\| {a} \| ([^|]*) \| ([^|]*) \| ([^|]*) \| ([^|]*) \| \$([\d,]+)–\$([\d,]+) \|", CAT)
    wt = m.group(4).strip()
    oz = sum(int(n) * (16 if u == "lb" else 1) for n, u in re.findall(r"(\d+) (lb|oz)", wt))
    return {"avail": m.group(3).split("/")[2], "oz": oz, "min": int(m.group(5).replace(",", "")) * 100, "max": int(m.group(6).replace(",", "")) * 100}


def apply():
    k = json.loads(JS.read_text())
    b = k["byOccupation"]
    for o, a in ACCESS.items():
        if all(c["id"] != a for c in b[o]["accessCandidates"]):
            b[o]["accessCandidates"].append({"id": a, "source": "ordinary", "reason": REASON})
    for o, a in CARRY.items():
        if a not in b[o]["items"]:
            it = item(a)
            b[o]["items"].append(a)
            b[o]["availabilityReview"].insert(len([r for r in b[o]["availabilityReview"] if r["id"] in b[o]["items"][:-1]]), {"id": a, "availability": it["avail"], "requiresGM": True})
            for key in ("ordinary", "wellSupported"):
                t = b[o]["referenceTotals"][key]
                t["weightOz"] += it["oz"]
                t["weightKg"] = round(t["weightOz"] * 0.028349523125, 3)
                t["referenceMinCents"] += it["min"]
                t["referenceMaxCents"] += it["max"]
    k["reconciliation"]["restrictedFlags"] = sum(1 for v in b.values() for r in v["availabilityReview"] if r["availability"] == "R")
    k["reconciliation"]["correctionNote"] = "2026-12-07 creator-approved corrections: O-225 EQ-125, O-222 and O-335 EQ-124 as shared access; O-247 adds EQ-082; O-342 and O-080 unchanged."
    JS.write_text(json.dumps(k, indent=1, ensure_ascii=False) + "\n")
    md = MD.read_text()
    for o, a in {**ACCESS, **CARRY}.items():
        m = re.search(rf"^(\| {o} \|[^\n]*?)( \|)$", md, re.M)
        line = m.group(1)
        if a not in line:
            md = md.replace(line + " |", line + f", {a} |", 1) if True else md
    MD.write_text(md)


def check():
    k = json.loads(JS.read_text())["byOccupation"]
    md = MD.read_text()
    return {"sharedAccess": {o: any(c["id"] == a and c["source"] == "ordinary" for c in k[o]["accessCandidates"]) and a not in k[o]["items"] for o, a in ACCESS.items()},
            "carried": {o: a in k[o]["items"] for o, a in CARRY.items()}, "bundledKit": {o: k[o]["items"].count(a) for o, a in BUNDLED.items()}, "noChangeItems": {o: len(k[o]["items"]) for o in NO_CHANGE},
            "inspectorTotals": k["O-247"]["referenceTotals"]["ordinary"], "mdListsAccess": {o: bool(re.search(rf"^\| {o} \|[^\n]*{a}", md, re.M)) for o, a in {**ACCESS, **CARRY}.items()},
            "toolsInKits": sorted({i for v in k.values() for i in v["items"] if i.startswith("CT-")})}


if __name__ == "__main__":
    if "--apply" in sys.argv:
        apply()
    print(json.dumps(check(), indent=1))
