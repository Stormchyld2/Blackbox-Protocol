#!/usr/bin/env python3
"""D10 and D11 application (creator decisions 2026-12-07).

D11: the 16 specialist crafting tool candidates (CT-001..016) were compared against the authoritative Core catalogue. Three duplicate
catalogued equipment and are consolidated to canonical ids; thirteen are genuinely missing and are added to the Core catalogue section
`specialistCraftingTools` as PROPOSED records (separate from `products`, so product, listing and retailer counts are unchanged), with
availability taken from the approved R11 category rules instead of the placeholder "GM-established". Functional distinctions are kept.
D10: candle making is retained and mapped to the existing competency DZ-G-096 (CRD-14 already pairs soap and candle making); no new
competency is created.
Usage: python3 -I tools/integrity/crafting_d10_d11.py [--check | --apply]
"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
CORE = ROOT / "World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json"
REC = ROOT / "Mechanics/Crafting-and-Construction/CRAFTING-RECIPES-CORE.json"
PUR = ROOT / "Mechanics/Crafting-and-Construction/CRAFTING-PURCHASE-REFERENCES.json"
DIS = ROOT / "Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json"
J = lambda p: json.loads(p.read_text())
# consolidations: candidate -> canonical catalogued ids, with the reason (functional equivalence verified against the catalogue entries)
CONSOLIDATE = {
    "CT-008": (["EQ-128"], "duplicate of the catalogued hand grain mill (EQ-128); same purpose, one canonical id"),
    "CT-009": (["EXP-1376"], "functional equivalent: the catalogued commercial digital portion scale measures food mass for preparation; EXP-1052 (shipping scale) is an acceptable alternate"),
    "CT-013": (["TL-0064", "EXP-1430"], "set decomposed into catalogued items: manual grain scoop (TL-0064) and food-grade 5 gal bucket (EXP-1430)"),
}
RULE = {"CT-003": "specialist_power", "CT-006": "specialist_power", "CT-016": "facility_specialist_vehicle"}
CODE = {"durable_general": "C/C", "specialist_power": "C/Ra", "facility_specialist_vehicle": "R/Ra"}
D10_LEAD = {"id": "DZ-G-096", "name": "Traditional soap making", "min_level": 2, "governing_skill": "Crafting (DEX)", "canonical_supporting_prerequisites": "none proposed"}
D10_NOTE = "Candle making is retained. Governing competency DZ-G-096 (CRD-14 pairs soap and candle making; prepared-wax work shares the mold, melt and set procedure of the prepared-base soap recipe CR-BP-044). No new competency; workshop safety G-060 remains a safety prerequisite, not the qualification. Proposed."


def products_ids():
    prods = J(CORE)["products"]
    return {p["id"] for p in prods} | {p["archetype"] for p in prods if p.get("archetype")}


def build_section(cands, comp):
    out = []
    for c in cands:
        if c["id"] in CONSOLIDATE:
            continue
        rule = RULE.get(c["id"], "durable_general")
        out.append({"id": c["id"], "name": c["name"], "status": "proposed", "decision": "approved in principle 2026-12-07 (D11); retained Proposed pending formal approval of the record; not promoted to the canonical product catalogue",
                    "retailer": c["retailer"], "discipline_id": c["discipline_id"], "competencies": comp[c["discipline_id"]],
                    "scope": c["scope"], "package": c["package"], "price_cents": c["price_cents"], "weight_oz": c["weight_oz"],
                    "availability": CODE[rule], "availability_category": rule, "availability_basis": "R11 category rule (proposed); not GM-established",
                    "stock_default": None, "inventory_kind": "equipment", "mechanics": c["mechanics"]})
    return out


def build():
    pur, rec, dis, core = J(PUR), J(REC), J(DIS), J(CORE)
    comp = {d["id"]: [x["id"] for x in d["competencies"]] for d in dis["disciplines"]}
    cands = pur["specialist_tool_candidates"]
    section = build_section(cands, comp)
    cons = [{"candidate": k, "canonical": v[0], "reason": v[1]} for k, v in CONSOLIDATE.items()]
    return pur, rec, dis, core, section, cons


def apply():
    pur, rec, dis, core, section, cons = build()
    core["specialistCraftingTools"] = section
    core["specialistToolConsolidations"] = cons
    CORE.write_text(json.dumps(core, separators=(",", ":"), ensure_ascii=False) + "\n")
    for c in pur["specialist_tool_candidates"]:
        if c["id"] in CONSOLIDATE:
            c["disposition"] = "consolidated"
            c["canonical_ids"] = CONSOLIDATE[c["id"]][0]
            c["market_disposition"] = "consolidated into catalogued equipment (D11, 2026-12-07): " + CONSOLIDATE[c["id"]][1]
        else:
            c["disposition"] = "added"
            c["canonical_ids"] = [c["id"]]
            c["market_disposition"] = "added to the Core catalogue section specialistCraftingTools as Proposed (D11, 2026-12-07)"
        c["availability"] = "see CORE-INVENTORY-CATALOGUE.json specialistCraftingTools" if c["id"] not in CONSOLIDATE else "see canonical ids"
    PUR.write_text(json.dumps(pur, indent=2, ensure_ascii=False) + "\n")
    for r in rec["recipes"]:
        new = []
        for t in r["tools"]:
            for u in (CONSOLIDATE[t][0] if t in CONSOLIDATE else [t]):
                if u not in new:
                    new.append(u)
        r["tools"] = new
        if r["id"] == "CR-BP-045":
            r["status"] = "proposed"
            r["lead_competency"] = dict(D10_LEAD)
            r["additional_gates"] = []
            r["quality_acceptance"] = "Fictional usable decorative candles from prepared wax; no chemical process directions"
            r["notes"] = D10_NOTE + " No real-world fabrication instructions; numerical content proposed."
    REC.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n")
    for d in dis["disciplines"]:
        if d["id"] == "CRD-14":
            d["scope"] = "Soap specialty DZ-G-096 also governs prepared-wax candle work (D10, 2026-12-07, proposed); G-003 is not soap/candle qualification; only safe prepared-base project proposals."
    DIS.write_text(json.dumps(dis, indent=2, ensure_ascii=False) + "\n")


def check():
    pur, rec, dis, core, section, cons = build()
    ids = products_ids()
    cur = core.get("specialistCraftingTools", [])
    sect_ids = {x["id"] for x in cur}
    unresolved = sorted({t for r in J(REC)["recipes"] for t in r["tools"] if t not in ids and t not in sect_ids})
    return {"candidates": len(pur["specialist_tool_candidates"]), "consolidated": sorted(CONSOLIDATE), "added": len(cur), "sectionMatchesBuild": cur == section,
            "consolidationsMatch": core.get("specialistToolConsolidations") == cons, "consolidatedTargetsExist": all(u in ids for v in CONSOLIDATE.values() for u in v[0]),
            "unresolvedRecipeTools": unresolved, "products": len(core["products"]), "listings": len(core["listings"]),
            "d10Lead": D10_LEAD["id"], "cr_bp_045": {"status": [r for r in J(REC)["recipes"] if r["id"] == "CR-BP-045"][0]["status"], "lead": ([r for r in J(REC)["recipes"] if r["id"] == "CR-BP-045"][0]["lead_competency"] or {}).get("id")}}


if __name__ == "__main__":
    if "--apply" in sys.argv:
        apply()
    print(json.dumps(check(), indent=1, ensure_ascii=False))
