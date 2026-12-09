#!/usr/bin/env python3
"""DR-09: reconcile the generic DESIGN-NOTES 7.4 construction size classes with the approved F22D named-facility mappings.
Reads both sources as written; creates no value. Percent difference = (F22D hours - generic hours) / generic hours. Usage: python3 -I tools/integrity/size_class_reconcile.py"""
import json, re, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import construction_crew as CC
import construction_ladder as CL

ROOT = Path(__file__).resolve().parents[2]
NOTES = (ROOT / "Development/DESIGN-NOTES.md").read_text()
CLASS_RE = re.compile(r"(Small|Medium|Large|Major) \(([^)]*)\) ([\d,]+)\+?( labor hours| h), (?:max )?crew (\d+)")
# Named examples in the generic bullet that have an approved F22D row (same name) or F22D 6.4 item; others are recorded as unmapped or not comparable.
F22D_ROW = {"clinic": "clinic", "barn": "barn", "workshop": "workshop"}
INFRA_ITEM = {"latrine": "latrine pit and shelter"}


def generic_classes():
    line = next(l for l in NOTES.split("\n") if l.startswith("- *Construction (F22).*"))
    out = {}
    for m in CLASS_RE.finditer(line):
        out[m.group(1)] = {"examples": [x.strip() for x in m.group(2).split(",")], "hours": int(m.group(3).replace(",", "")),
                           "openEnded": "+" in line[m.start():m.end()], "crew": int(m.group(5))}
    return out


def pct(a, b):
    return str(((D(b) - D(a)) / D(a) * 100).quantize(D("0.1")))


def generic_era_table():
    """D2 (2026-12-09): the generic hours are the Dead Zone low-mechanization base; era hours = base x approved era factor (whole hours); crew maximum is that of the ladder scale read from the era hours (F22D 6.3b)."""
    g = generic_classes()
    out = {}
    for cls, v in g.items():
        row = {}
        for era, f in CC.ERA_FACTOR.items():
            h = (D(v["hours"]) * f).quantize(D("1"))
            sc = CL.scale_for(h)
            row[era] = {"hours": str(h), "scale": sc, "crew": CL.crew_max_for_scale(sc)}
        out[cls] = row
    return out


def build():
    g = generic_classes()
    rows = CL.rows()
    out = {"generic": g, "named": [], "unmapped": []}
    for cls, v in g.items():
        for ex in v["examples"]:
            if ex in F22D_ROW:
                r = rows[F22D_ROW[ex]]
                eras = {era: str((D(r["laborHours"]) * CC.ERA_FACTOR[era]).quantize(D("1"))) for era in CC.ERA_FACTOR}
                out["named"].append({"facility": ex, "f22dRow": F22D_ROW[ex], "class": cls, "genericHours": v["hours"], "genericCrew": v["crew"],
                                     "f22dHours": r["laborHours"], "f22dCrew": r["maxWorkers"], "f22dScale": r["scale"],
                                     "diff": str(D(r["laborHours"]) - D(v["hours"])), "pct": pct(v["hours"], r["laborHours"]),
                                     "eraHours": eras, "eraPct": {era: pct(v["hours"], h) for era, h in eras.items()}, "authority": "approved F22D named-facility mapping"})
            elif ex in INFRA_ITEM:
                name = INFRA_ITEM[ex]
                rate = CC.INFRA[name][1]
                eras = {era: str((rate * CC.ERA_FACTOR[era]).quantize(D("1"))) for era in CC.ERA_FACTOR}
                out["named"].append({"facility": ex, "f22dRow": "F22D 6.4 item: " + name, "class": cls, "genericHours": v["hours"], "genericCrew": v["crew"],
                                     "f22dHours": str(rate.quantize(D("1"))), "f22dCrew": None, "f22dScale": None,
                                     "diff": str(rate.quantize(D("1")) - D(v["hours"])), "pct": pct(v["hours"], rate),
                                     "eraHours": eras, "eraPct": {era: pct(v["hours"], h) for era, h in eras.items()},
                                     "authority": "F22D 6.4 item (rate provisional under DR-08; example quantity one)"})
            else:
                why = {"shed": "no F22D row or item named shed", "cabin": "no F22D row named cabin (small dwelling and shelter hut are not declared equivalents)",
                       "water system": "F22D 6.4 has per-unit items only (well, line, septic); comparison needs a quantity that no source states",
                       "defensive wall": "no F22D row or per-length item for a defensive wall (the post-and-rail fence is not one)"}[ex]
                out["unmapped"].append({"structure": ex, "class": cls, "genericHours": v["hours"], "genericCrew": v["crew"], "openEnded": v["openEnded"], "reason": why})
    out["genericEra"] = generic_era_table()
    out["ladderMaxWorkers"] = max(r["maxWorkers"] for r in rows.values())
    out["eraFactor"] = {k: str(x.quantize(D("0.01"))) for k, x in CC.ERA_FACTOR.items()}
    return out


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
