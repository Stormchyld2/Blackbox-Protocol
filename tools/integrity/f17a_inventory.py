#!/usr/bin/env python3
"""DR-25 (decided 2026-12-09): identifier reconciliation for the former duplicate F17A. The carry capacity and encumbrance document keeps F17A
(Mechanics/Equipment-and-Economy/F17A-Carry-Capacity-and-Encumbrance.md); the availability codes and era access document is F17D
(Rules/World-Systems/F17D-Availability-Codes-and-Era-Access.md). The pre-rename inventory held 141 references: 70 carry, 47 availability, 19 historical records
or the duplicate test, 5 unresolved. The five were read in context and assigned: F28-Complexity lines 466, 511 and 841 and CORE-RULEBOOK line 44 are carry
capacity (F28 defines F17A only as the Mechanics/Equipment-and-Economy document and never cites the availability document; the rulebook line names pound/ounce
capacity with the Athletics adjustment); GLOSSARY line 178 was reworded to name both. This tool scans tracked files and reports what each identifier now means,
and every disagreement as an error. Read-only. Usage: python3 -I tools/integrity/f17a_inventory.py [--write]"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY_DOC = "Mechanics/Equipment-and-Economy/F17A-Carry-Capacity-and-Encumbrance.md"
AVAIL_DOC = "Rules/World-Systems/F17D-Availability-Codes-and-Era-Access.md"
OLD_AVAIL_DOC = "Rules/World-Systems/F17A-Availability-Codes-and-Era-Access.md"
OUT = ROOT / "Development/Audits/F17A-REFERENCE-INVENTORY-2026-12-09.json"
SKIP = ("tools/integrity/mutations.json", "Development/Audits/F17A-REFERENCE-INVENTORY", "Development/Audits/DR-14-25-DECISION-MATRIX", "Development/Audits/FINAL-COMPREHENSIVE-AUDIT",
        "Development/Audits/RF-87-RF-90", "tools/integrity/f17a_inventory.py", "tests/canonical-integrity-f17a-inventory.test.mjs", "tests/canonical-integrity-final-audit-2026-12-09.test.mjs")
BASELINE = {"total": 141, "carry": 70, "availability": 47, "historicalOrRegister": 19, "unresolved": 5}
RESOLVED = {"Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md": [466, 511, 841], "Publications/Players-Handbook/CORE-RULEBOOK.md": [44],
            "Rules/GLOSSARY-AND-RULES-INDEX.md": [178]}
CARRY_FILES = ("Rules/Optional-and-Configuration/F28-module-manifest", "Rules/Optional-and-Configuration/F28-Complexity", "Mechanics/Equipment-and-Economy/F17A", "Publications/Players-Handbook/",
               "Resources/", "tools/sheets/", "Rules/World-Systems/F17-Equipment", "Rules/World-Systems/F19-Travel", "Mechanics/Characters/F07", "tests/handbook-", "tests/canonical-gm-reference",
               "tests/f28-manifest", "tools/c5-path-map")
AVAIL_FILES = ("Rules/World-Systems/F17D", "Rules/World-Systems/F17B", "Rules/World-Systems/F17C", "Rules/World-Systems/F18C", "World/Equipment-and-Commerce/", "data/dead-zone/",
               "tests/canonical-integrity-availability", "tools/integrity/dz_", "tools/integrity/r11_classify")
HISTORICAL = ("Development/", "tools/integrity/readiness_baseline.py", "tests/canonical-integrity-housekeeping")
TOKEN = re.compile(r"F17[AD]")


def files():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
    return [f for f in out if f and not f.startswith(SKIP) and not f.startswith("node_modules")]


def classify(f, line, token):
    if f.startswith(HISTORICAL):
        return "historical or register"
    if f == "Rules/GLOSSARY-AND-RULES-INDEX.md":
        if "numbered F17A before" in line and token == "F17A" and line.count("F17A") == 2:
            return "carry"      # the line names F17A once for carry capacity and once as the former number of F17D (counted below)
        return "carry" if token == "F17A" else "availability"
    if f == "Rules/README.md":
        return "carry" if token == "F17A" else "availability"
    if f == "tests/fixtures/canonical-manifest.json":
        return "availability" if token == "F17D" else "carry"
    if f.startswith(CARRY_FILES):
        return "carry"
    if f.startswith(AVAIL_FILES):
        return "availability"
    return "unassigned"


def token_errors(kind, token, f):
    """A token must match its class: carry uses F17A, availability uses F17D (the glossary alias and historical records are exempt)."""
    out = []
    if kind == "carry" and token == "F17D" and f != "Rules/GLOSSARY-AND-RULES-INDEX.md":
        out.append("F17D in a carry-capacity file")
    if kind == "availability" and token == "F17A":
        out.append("F17A in an availability file")
    if kind == "unassigned":
        out.append(f"{token} not assigned")
    return out


def build():
    refs, errors = [], []
    for f in files():
        try:
            lines = (ROOT / f).read_text(encoding="utf-8").split("\n")
        except Exception:
            continue
        for i, line in enumerate(lines, 1):
            for m in TOKEN.finditer(line):
                token = m.group(0)
                kind = classify(f, line, token)
                for why in token_errors(kind, token, f):
                    errors.append(f"{f}:{i} {why}")
                refs.append({"file": f, "line": i, "token": token, "class": kind})
    for p in (OLD_AVAIL_DOC,):
        if (ROOT / p).exists():
            errors.append(f"{p} still exists")
    for p in (CARRY_DOC, AVAIL_DOC):
        if not (ROOT / p).exists():
            errors.append(f"{p} missing")
    tc = lambda t, k: sum(1 for r in refs if r["token"] == t and r["class"] == k)
    # F17D must not be used for anything but the availability document, and the glossary line must name both documents
    gl = (ROOT / "Rules/GLOSSARY-AND-RULES-INDEX.md").read_text(encoding="utf-8")
    gloss_ok = "Carry capacity and encumbrance: F17A. Availability codes and era access: F17D (numbered F17A before 2026-12-09)." in gl
    # the five formerly unresolved references now read as carry capacity (F28, rulebook) or name both documents (glossary)
    five = {f: [(n, "F17A" in (ROOT / f).read_text(encoding="utf-8").split("\n")[n - 1]) for n in ls] for f, ls in RESOLVED.items() if f != "Rules/GLOSSARY-AND-RULES-INDEX.md"}
    first_line = lambda p: (ROOT / p).read_text(encoding="utf-8").split("\n")[0]
    return {"carryDocument": CARRY_DOC, "availabilityDocument": AVAIL_DOC, "baseline": BASELINE, "f17aCarry": tc("F17A", "carry"), "f17aHistorical": tc("F17A", "historical or register"),
            "f17dAvailability": tc("F17D", "availability"), "f17dHistorical": tc("F17D", "historical or register"), "f17dInCarryFiles": sum(1 for r in refs if r["token"] == "F17D" and r["class"] == "carry"),
            "carryTitle": first_line(CARRY_DOC), "availabilityTitle": first_line(AVAIL_DOC), "glossaryNamesBoth": gloss_ok, "resolvedFiveStillCarry": five, "errors": errors, "references": refs}


if __name__ == "__main__":
    d = build()
    if "--write" in sys.argv:
        OUT.write_text(json.dumps(d, indent=1) + "\n")
    print(json.dumps({k: v for k, v in d.items() if k != "references"}, indent=1))
