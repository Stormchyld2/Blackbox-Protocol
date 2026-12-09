#!/usr/bin/env python3
"""Comprehensive audit evidence (block F, 2026-12-07). Collects the machine facts the audit report rests on by running the existing tools and counting
files. It judges nothing: the report states verdicts and every unresolved finding stays open. Usage: python3 -I tools/integrity/comprehensive_audit.py
"""
import json, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
PY = [sys.executable, "-I"]


def run(args):
    return subprocess.run(PY + args, cwd=ROOT, capture_output=True, text=True, timeout=300).stdout


def classes():
    return json.loads(run(["tools/integrity/proposed_classes.py"]))


def scenarios():
    out = run(["tools/integrity/paper_scenarios.py"])
    st = [m.group(2) for m in re.finditer(r"^([A-Z]\d[0-9a-z]*)\s+(PASS|FLAG|BLOCKED|FAIL)", out, re.M)]
    ids = {m.group(1): m.group(2) for m in re.finditer(r"^([A-Z]\d[0-9a-z]*)\s+(PASS|FLAG|BLOCKED|FAIL)", out, re.M)}
    return {"PASS": st.count("PASS"), "FLAG": st.count("FLAG"), "BLOCKED": st.count("BLOCKED"), "FAIL": st.count("FAIL"), "flags": sorted(k for k, v in ids.items() if v == "FLAG")}


def disclosure():
    d = json.loads(run(["tools/integrity/disclosure_surfaces.py"]))
    return {"filesScanned": d["filesScanned"], "pathLeaks": d["pathLeaks"], "unreviewedOrGrown": d["unreviewedOrGrown"], "gmReferencesMatchPinned": d["gmReferencesMatchPinned"],
            "gmClassifiedNotGmOnly": d["gmClassifiedNotGmOnly"], "underReview": d["underReviewEntries"]}


def placeholders():
    """Remaining GM-authority wording. Quoted replacement notes ('replaces the placeholder', 'not GM-established') are not placeholders."""
    hits = {}
    for rel, pat in {"Rules/World-Systems/F22A-Property-and-Headquarters.md": r"The GM approves any starting asset",
                     "data/dead-zone/DEAD-ZONE-CATALOGUE.json": r"production and actual availability remain GM-established"}.items():
        hits[rel] = len(re.findall(pat, (ROOT / rel).read_text()))
    hits["data/dead-zone/DEAD-ZONE-CATALOGUE.json assessment reference"] = len(re.findall(r"documented assessment and activation procedure \(F17C\)", (ROOT / "data/dead-zone/DEAD-ZONE-CATALOGUE.json").read_text()))
    return hits


def counts():
    muts = json.loads((ROOT / "tools/integrity/mutations.json").read_text())
    tests = sorted((ROOT / "tests").glob("*.test.mjs"))
    reg = (ROOT / "Development/Audits/CICA-REMEDIATION-REGISTER-2026-12-06.md").read_text()
    return {"mutationEntries": len(muts), "realMutations": sum(1 for m in muts if m["expect"] == "caught" and m.get("status") != "retired"), "retiredMutations": sum(1 for m in muts if m.get("status") == "retired"), "testFiles": len(tests), "registerSections": len(re.findall(r"^## ", reg, re.M)),
            "propertyAndAgricultureRuleDocs": sorted(str(p.relative_to(ROOT)) for p in ROOT.glob("Rules/**/F2[0-2][A-E]-*.md")) + sorted(str(p.relative_to(ROOT)) for p in ROOT.glob("Mechanics/Crafting-and-Construction/F22D-*.md"))}


def build():
    return {"classes": {k: v for k, v in classes().items() if k in ("documents", "approved_canonical", "requires_reconciliation", "requires_author_approval", "superseded", "rejected", "reference_only", "unclassified")},
            "scenarios": scenarios(), "disclosure": disclosure(), "authorityPlaceholders": placeholders(), "counts": counts()}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
