"""Generate the readiness baseline (markdown + json) from one data table. Scores are assessor judgments, not test output."""
import json, sys
W = {"D": .10, "M": .30, "C": .20, "R": .10, "E": .30}   # paper-completeness composite; excludes playtest and publication
# name: (prev, D, M, C, R, E, P, U, projected, confidence, weight, evidence, outstanding)
CATS = {
 "Foundational game mechanics": (90, 100, 95, 90, 90, 85, 10, 70, 96, "High", 12,
   "R01-R06 owner document with drift test; scenarios S1/S2 (ladder, degrees, probabilities) pass; protected by mutation tests.",
   "Quick Start/F28 preset consistency; no human play."),
 "Worldbuilding and historical continuity": (85, 85, 80, 55, 65, 60, 0, 40, 90, "Medium", 6,
   "Core, Signal Lost and Dead Zone histories exist; D3 disclosure boundary enforced by tests; Zero Day structure scenario passes.",
   "EX-06 to EX-15 individually unreviewed; master timeline not yet classified/separated; player timeline unvalidated; Global History branches active."),
 "Character creation and advancement": (85, 90, 80, 75, 80, 70, 10, 55, 93, "Medium", 10,
   "Creation and derived-statistic scenarios pass; all 145 Core kits fit the $2,500 baseline; 10 pregenerated characters present.",
   "D1 SL $1,500 / DZ 100 BVU not implemented; advancement scenarios not built; Crop Farmer playability unverified."),
 "Combat and injury mechanics": (85, 90, 85, 75, 80, 75, 10, 45, 93, "Medium (balance: Low)", 12,
   "Combat, injury, recovery and stress scenarios C1-C9 pass; F12A numbers owner-approved but flagged playtest required.",
   "D9 generic weapon/armor tables (12.7, 15.6); D14 fall bands unresolved; two balance flags (C5b, C9a)."),
 "Equipment and inventory": (80, 85, 75, 65, 70, 60, 0, 50, 90, "Medium", 10,
   "Two authoritative catalogues plus supporting reference; F17A availability codes owner document; data-dependency tests.",
   "16 specialist tools (CT-001..016) uncatalogued; R11 stock defaults (#42) unreconciled; DZ historical availability gating; stale MARKET-TOOLS-PRODUCTS.json references."),
 "Competencies and occupations": (80, 90, 80, 65, 70, 65, 5, 50, 90, "Medium-Low", 8,
   "F28 matrix merged 2026-12-06; occupation index present.",
   "I have not audited merged F28 content in depth; candle making (CR-BP-045) unassigned; occupation/competency mappings unverified post-merge."),
 "Economic and market mechanics": (65, 75, 40, 45, 50, 35, 0, 25, 85, "Medium", 10,
   "Core $2,500 economy verified; D1/D4/D5/D13 approved; BVU arithmetic implemented and pinned by test.",
   "No BVU price table; no salvage or merchant-capacity tables; SL shortage/restocking procedure and GM worksheet absent; SL/DZ start funds untested. Approval is not implementation."),
 "Crafting and manufacturing": (60, 85, 60, 55, 65, 40, 0, 35, 88, "Medium", 8,
   "Full progressive design approved (D6); 23 of 50 Core recipes runnable; F21 restored with archived history.",
   "26 recipes need uncatalogued tools; CR-BP-045 blocked; SL/DZ crafting tiers incomplete; recipe disposition register not built."),
 "Agriculture and livestock": (45, 70, 30, 35, 25, 20, 0, 10, 82, "Medium-Low", 6,
   "F20 ration foundation (1 unit/day); D2 design approved.",
   "No production, livestock, preservation or spoilage tables; research not started; era variants and Crop Farmer playability unverified."),
 "Property and settlement management": (50, 70, 40, 45, 35, 30, 0, 15, 82, "Low", 5,
   "F22/F22A service units exist; D7 design approved.",
   "Facility capacity tables, tiers, upkeep and conversion procedures not built."),
 "Canonical documentation and reconciliation": (70, 95, 65, 60, 75, 55, 0, 40, 92, "Medium", 8,
   "Blocks 1-6 merged; manifest, link, constants, data, resolution and move-preservation tests plus a 31-entry mutation catalogue.",
   "63 proposed documents unreviewed; F28 references to reconcile; D13 methodology pending."),
}
PLAY = (10, 3, 10)  # human playtesting: prev, current, projected (package ready, sessions not run)
ERAS = {"Core": (74, 92), "Signal Lost": (50, 86), "Dead Zone": (38, 80)}

def comp(v): return sum(W[k]*v[i] for k, i in zip("DMCRE", range(1, 6)))
def bar(p, n=20): return "#" * round(p/100*n) + "." * (n - round(p/100*n))

def build():
    rows, tw, cw, pw = [], 0, 0, 0
    for name, v in CATS.items():
        c = comp(v); rows.append((name, v, c)); tw += v[10]; cw += c*v[10]; pw += v[8]*v[10]
    return rows, cw/tw, pw/tw

if __name__ == "__main__":
    rows, cur, proj = build()
    prev = sum(v[0]*v[10] for _, v, _ in rows) / sum(v[10] for _, v, _ in rows)
    out = {"date": "2026-12-06", "method": "composite = 0.10 design + 0.30 implementation + 0.20 reconciliation + 0.10 regression + 0.30 paper executability; playtest and publication reported separately",
           "categories": {n: {"previous": v[0], "current": round(c), "projected": v[8], "confidence": v[9], "dims": dict(zip("DMCREPU", v[1:8]))} for n, v, c in rows},
           "overall": {"previous": round(prev), "current": round(cur), "projected": round(proj)}, "playtesting": dict(zip(("previous", "current", "projected"), PLAY)),
           "eras": {k: {"current": a, "projected": b} for k, (a, b) in ERAS.items()}}
    json.dump(out, open("Development/Audits/READINESS-BASELINE-2026-12-06.json", "w"), indent=1)
    print(json.dumps(out["overall"]), [ (n[:12], round(c)) for n, _, c in rows])
