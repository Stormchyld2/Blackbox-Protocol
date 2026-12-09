#!/usr/bin/env python3
"""DR-25: read-only inventory of every reference to the duplicated identifier F17A. Classifies each reference as carry capacity and encumbrance
(Mechanics/Equipment-and-Economy/F17A-Carry-Capacity-and-Encumbrance.md), availability codes and era access
(Rules/World-Systems/F17A-Availability-Codes-and-Era-Access.md), or ambiguous (needs a human reading), and checks that F17D is unassigned.
Changes nothing. Usage: python3 -I tools/integrity/f17a_inventory.py [--write]"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY_DOC = "Mechanics/Equipment-and-Economy/F17A-Carry-Capacity-and-Encumbrance.md"
AVAIL_DOC = "Rules/World-Systems/F17A-Availability-Codes-and-Era-Access.md"
OUT = ROOT / "Development/Audits/F17A-REFERENCE-INVENTORY-2026-12-09.json"
SKIP = ("tools/integrity/mutations.json", "Development/Audits/F17A-REFERENCE-INVENTORY", "Development/Audits/DR-14-25-DECISION-MATRIX", "Development/Audits/FINAL-COMPREHENSIVE-AUDIT", "Development/Audits/RF-87-RF-90", "tools/integrity/f17a_inventory.py", "tests/canonical-integrity-f17a-inventory.test.mjs", "tests/canonical-integrity-final-audit-2026-12-09.test.mjs")
AV = re.compile(r"availability|access|restricted|era|catalogue|legend|category default|code|shortage|market", re.I)
CA = re.compile(r"carry|encumbr|load|capacity|athletics|mass|pound|lb\b|ounce|band|sheet|burden|STR", re.I)


def files():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
    return [f for f in out if f and not f.startswith(SKIP) and not f.startswith("node_modules")]


def classify(path, line):
    if "F17A-Carry" in line or "Equipment-and-Economy/F17A" in line:
        return "carry", "path to carry document"
    if "F17A-Availability" in line or "World-Systems/F17A" in line:
        return "availability", "path to availability document"
    a, c = bool(AV.search(line)), bool(CA.search(line))
    if re.search(r"F17A (carry|mass|encumbrance|Athletics|derived|four)|F17/F17A (determine|travel|load|derived)|F17A (Athletics|effective|encumbrance)", line):
        return "carry", "named subject"
    if re.search(r"F17A (access|availability|codes?|definitions|category|owner|restricted)|F17A availability", line):
        return "availability", "named subject"
    if a and not c:
        return "availability", "keyword"
    if c and not a:
        return "carry", "keyword"
    return "ambiguous", "mixed or no context"


# Individual reconciliation (2026-12-09): every reference was read in context. "historical" records keep their wording. "unresolved" references cannot be assigned to
# one document confidently, so DR-25 stays pending until the author or rule owner says which document each means.
UNRESOLVED = {
    ("Rules/GLOSSARY-AND-RULES-INDEX.md", 178): "inventory, lots, custody and shared stock: neither F17A document defines lots or custody",
    ("Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md", 466): "F36 playtesting of F17A/F18A/economic assumptions: carry numbers or availability",
    ("Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md", 511): "F36 playtesting of F17A/F18A/economic assumptions: carry numbers or availability",
    ("Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md", 841): "F17A/F18A economic and workload playtests: carry numbers or availability",
    ("Publications/Players-Handbook/CORE-RULEBOOK.md", 44): "chapters 3, 4, 11 and 12 cite F17A: carry capacity or availability not stated",
}
CARRY_FILES = ("Rules/Optional-and-Configuration/F28-module-manifest", "Rules/Optional-and-Configuration/F28-Complexity", "Mechanics/Equipment-and-Economy/F17A", "Publications/Players-Handbook/00-OUTLINE",
               "Resources/", "tools/sheets/", "Rules/World-Systems/F17-Equipment", "Rules/World-Systems/F19-Travel", "Mechanics/Characters/F07", "tests/handbook-", "tests/canonical-gm-reference",
               "tests/f28-manifest", "tools/c5-path-map", "tests/fixtures/canonical-manifest.json")
AVAIL_FILES = ("Rules/World-Systems/F17A-Availability", "Rules/World-Systems/F17B", "Rules/World-Systems/F17C", "Rules/World-Systems/F18C", "World/Equipment-and-Commerce/", "data/dead-zone/",
               "tests/canonical-integrity-availability", "tools/integrity/dz_", "tools/integrity/r11_classify", "tools/integrity/readiness_baseline")


def final(r):
    f = r["file"]
    if (f, r["line"]) in UNRESOLVED:
        return "unresolved", UNRESOLVED[(f, r["line"])]
    if f.startswith(("Development/", "tests/canonical-integrity-housekeeping")):
        return "historical or register", "audit record, governance record or the duplicate test itself; wording preserved"
    if f.startswith("Rules/README.md"):
        return ("carry" if "Carry" in r["text"] else "availability"), "link names its own document"
    if f.startswith("tests/fixtures/canonical-manifest.json"):
        return ("availability" if "Availability" in r["text"] or "availability" in r["text"] else "carry"), "manifest fixture entry names its own document"
    if f.startswith(CARRY_FILES):
        return "carry", "owner document, manifest, sheet or carry-load context"
    if f.startswith(AVAIL_FILES):
        return "availability", "availability codes, access or provenance context"
    return "unresolved", "no rule matched"


def build():
    refs = []
    f17d = []
    for f in files():
        p = ROOT / f
        try:
            text = p.read_text(encoding="utf-8")
        except Exception:
            continue
        for i, line in enumerate(text.split("\n"), 1):
            if "F17D" in line:
                f17d.append(f"{f}:{i}")
            n = line.count("F17A")
            if not n:
                continue
            if f == CARRY_DOC and i == 1:
                kind, why = "carry", "own title"
            elif f == AVAIL_DOC and i == 1:
                kind, why = "availability", "own title"
            else:
                kind, why = classify(f, line)
            refs.append({"file": f, "line": i, "count": n, "class": kind, "basis": why, "text": line.strip()[:160]})
    for r in refs:
        r["finalClass"], r["finalBasis"] = final(r)
    finals = {k: sum(r["count"] for r in refs if r["finalClass"] == k) for k in ("carry", "availability", "historical or register", "unresolved")}
    by = {k: sum(r["count"] for r in refs if r["class"] == k) for k in ("carry", "availability", "ambiguous")}
    files_by = {k: sorted({r["file"] for r in refs if r["class"] == k}) for k in by}
    return {"carryDocument": CARRY_DOC, "availabilityDocument": AVAIL_DOC, "referencesTotal": sum(r["count"] for r in refs), "byClass": by, "finalByClass": finals, "unresolved": [{"file": r["file"], "line": r["line"], "why": r["finalBasis"]} for r in refs if r["finalClass"] == "unresolved"],
            "filesByClass": {k: len(v) for k, v in files_by.items()}, "f17dOccurrences": f17d, "f17dUnassigned": all(x.startswith("Development/Audits/CONSOLIDATED-DECISION-REGISTER") or x.startswith("Development/Audits/F17A") for x in f17d),
            "references": refs}


if __name__ == "__main__":
    d = build()
    if "--write" in sys.argv:
        OUT.write_text(json.dumps(d, indent=1) + "\n")
    print(json.dumps({k: v for k, v in d.items() if k != "references"}, indent=1))
