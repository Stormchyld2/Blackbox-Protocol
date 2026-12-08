#!/usr/bin/env python3
"""Dead Zone local-candidate assessment and activation procedure (PROPOSED, 2026-12-07; author-authorized).

The 173 Dead Zone local items whose commerce channel reads 'production and actual availability remain GM-established' stay a distinct class (local
candidates); no Core or Signal Lost R11 default is applied to them. Classification (what kind of candidate) is kept apart from acquisition availability
(whether a settlement actually has stock). Availability is assessed per settlement and campaign year from documented evidence on seven factors; where the
evidence is insufficient the state stays UNRESOLVED, never guessed. The GM keeps campaign authority within canon, but must record the evidence for each
factor. Usage: python3 -I tools/integrity/dz_local_candidates.py [--write]
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]
CAT = ROOT / "data/dead-zone/DEAD-ZONE-CATALOGUE.json"
OUT = ROOT / "World/Equipment-and-Commerce/DZ-LOCAL-CANDIDATE-ASSESSMENT.proposed.json"
PLACEHOLDER = "Local catalogue candidate; production and actual availability remain GM-established."
NEW_REASON = "Local candidate: availability is decided per settlement and campaign year by the documented assessment and activation procedure (F17C); it is not stock."
# resource basis by keyword on the item name (ordered; first match wins). Unmatched items stay 'unresolved basis'.
BASIS = [("medical", r"antiseptic|medical|splint|herbal|instrument"), ("fish", r"fish|net|hook|float|oar|paddle|boat|marine|caulk|hull|shellfish|seaweed"), ("crop", r"seed|grain|flour|cornmeal|oat|bean|pea|potato|carrot|cabbage|onion|corn|wheat|vegetable|apple|berr|fruit|compost|hay|straw|feed|bread|jam|honey"),
         ("livestock", r"egg|milk|cheese|meat|tack|leather|wool|goat|hide|tallow|horse|soap"), ("forest", r"firewood|charcoal|plank|timber|lumber|stake|barrel|crate|handle|drying rack|pitch|resin|wood|stick|peg|plug|rib"),
         ("earth", r"ceramic|crock|clay|brick|gravel|sand|mortar|glass|jar|lid"), ("metal", r"iron|steel|nail|bolt|chain|hinge|fastener|hook|wire|cable|pump|bearing|gasket|clamp|belt|battery|connector|filter|tool|scrap|reclaimed|salvaged|shovel|pulley|pipe|fuse|switch|batter|mechanical"),
         ("textile", r"canvas|cloth|cheesecloth|bandage|needle|thread|blanket|twine|rope|netting|linen|sack|strap|tarpaulin"), ("water", r"water"), ("preserve", r"dried|salted|smoked|fermented|pickled|vinegar|salt|oil")]
# settlement anchor families by keyword on economicAnchor
ANCHOR = {"fish": r"fish|harbor|boat|vessel|ferry|dock|coastal", "crop": r"grain|farm|crop|seed|agricultur|food|harvest|orchard|garden|ranch", "livestock": r"cattle|ranch|livestock|dairy|herd",
          "forest": r"timber|charcoal|wood|lumber|tool handles", "earth": r"brick|clay|pottery|ceramic|quarry|stone|glass", "metal": r"salvage|repair|workshop|hardware|forge|smith|metal|tool|restoration|machin",
          "textile": r"textile|weav|cloth|canvas|rope", "water": r"water|well|drainage|canal", "preserve": r"preserv|dried|smok|salt|storage", "medical": r"clinic|medical|hospital|health|medicine|herb"}
CAPABILITY = {"fish": "fishing and boatwork", "crop": "farming (F20A)", "livestock": "animal husbandry", "forest": "woodcraft", "earth": "masonry, clay or glass work", "metal": "metalwork or repair",
              "textile": "textile and leather work", "water": "water service", "preserve": "food preservation", "medical": "medical practice and supplies", "unresolved basis": "not established"}
NEEDS_MAKING = {"metal", "earth", "textile", "forest"}
FACTORS = ["settlement production", "historical eligibility", "local resources", "manufacturing and repair", "trade networks", "distribution and demand", "F17A access"]


def load():
    d = json.loads(CAT.read_text())
    L = d["localItems"] if isinstance(d["localItems"], list) else list(d["localItems"].values())
    return d, L


def basis_of(name):
    n = name.lower()
    for b, pat in BASIS:
        if re.search(pat, n):
            return b
    return "unresolved basis"


def anchor_families(text):
    t = (text or "").lower()
    return sorted(f for f, pat in ANCHOR.items() if re.search(pat, t))


def candidates():
    d, L = load()
    out = []
    for o in L:
        if (o.get("commerceChannel") or {}).get("reason") != PLACEHOLDER and (o.get("commerceChannel") or {}).get("reason") != NEW_REASON:
            continue
        sc = (o.get("deadZoneEquipment") or {}).get("sourceClass")
        b = basis_of(o["name"])
        out.append({"id": o["id"], "name": o["name"], "candidateClass": sc, "resourceBasis": b, "capabilityNeeded": CAPABILITY[b], "needsMaking": b in NEEDS_MAKING or sc in ("salvage_or_repair", "specified_lot_gm_review", "specialist_gm_review"),
                    "seasonal": sc == "seasonal_local_candidate", "channel": (o.get("commerceChannel") or {}).get("channel"), "category": (o.get("pricing") or {}).get("category"),
                    "historicalEligibility": "unresolved: production start date not established (F17B gap)", "defaultAvailability": "unassessed"})
    return out


def assess(item, settlement, year):
    """State of one candidate for one settlement in one campaign year. Returns (state, per-factor evidence)."""
    founded = settlement.get("foundingYear")
    fam = anchor_families(settlement.get("economicAnchor"))
    ev = {}
    ev["settlement production"] = "evidenced" if item["resourceBasis"] in fam else ("not shown" if item["resourceBasis"] != "unresolved basis" else "unresolved")
    ev["historical eligibility"] = "settlement exists" if (founded is not None and founded <= year) else ("settlement not yet founded" if founded is not None else "unresolved")
    ev["local resources"] = "not recorded"
    ev["manufacturing and repair"] = ("evidenced" if "metal" in fam else "not shown") if item["needsMaking"] else "not needed"
    ev["trade networks"] = "branches recorded" if settlement.get("branches") else "none recorded"
    ev["distribution and demand"] = "channel " + (item["channel"] or "unrecorded")
    ev["F17A access"] = "no code on local items; ordinary access"
    if ev["historical eligibility"] == "settlement not yet founded":
        return "excluded", ev
    if item["resourceBasis"] == "unresolved basis":
        return "unresolved", ev
    if ev["settlement production"] == "evidenced" and ev["manufacturing and repair"] in ("evidenced", "not needed") and ev["trade networks"] == "branches recorded" and item["channel"]:
        return "active candidate", ev
    if ev["settlement production"] == "evidenced":
        return "latent", ev
    return "not shown", ev


def settlements():
    d, _ = load()
    s = d["settlements"] if isinstance(d["settlements"], list) else list(d["settlements"].values())
    import dz_history as H
    founded = {}
    for k, v in H.founded().items():
        founded[k] = v
    out = []
    for x in s:
        out.append({"settlementId": x["settlementId"], "name": x["name"], "economicAnchor": x.get("economicAnchor"), "branches": x.get("branches") or [], "foundingYear": founded.get(x["settlementId"])})
    return out


def summary():
    cands = candidates()
    ss = settlements()
    by_year = {}
    for year in (2046, 2051):
        c = Counter()
        for s in ss:
            for it in cands:
                st, _ = assess(it, s, year)
                c[st] += 1
        by_year[str(year)] = dict(sorted(c.items()))
    return cands, ss, by_year


def build():
    cands, ss, by_year = summary()
    return {"status": "Proposed; author-authorized development 2026-12-07", "placeholderItems": len(cands), "candidateClasses": dict(sorted(Counter(c["candidateClass"] for c in cands).items())),
            "resourceBasis": dict(sorted(Counter(c["resourceBasis"] for c in cands).items())), "factors": FACTORS, "states": ["active candidate", "latent", "not shown", "unresolved", "excluded"],
            "unresolvedBasisItems": sorted(c["name"] for c in cands if c["resourceBasis"] == "unresolved basis"), "settlements": len(ss), "settlementsWithFoundingYear": sum(1 for s in ss if s["foundingYear"] is not None),
            "statesBySettlementItemPairs": by_year, "r11DefaultsApplied": False, "newReason": NEW_REASON, "items": cands}


if __name__ == "__main__":
    out = build()
    if "--write" in sys.argv:
        OUT.write_text(json.dumps(out, indent=1) + "\n")
    elif "--full" in sys.argv:
        print(json.dumps(out, indent=1))
    else:
        print(json.dumps({k: v for k, v in out.items() if k != "items"}, indent=1))
