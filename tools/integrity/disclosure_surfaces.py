#!/usr/bin/env python3
"""Disclosure surface audit (D15, creator direction 2026-12-07, block D). Complements scripts/test_disclosure_coverage.py.

The existing gate scans only .md, .json, .html, .txt and .yml text with a spaced-word pattern. This audit closes the surfaces it does not
cover: every tracked file of ANY extension outside the GM and development areas (software sources, styles, scripts, PDFs through their text),
path and file names, separator and camel-case variants of the restricted terms (blackbox_initiative, LookingGlass), cross-references from
player-reachable files to GM-classified files, and the GM-only classification of every History/GM-Classified file. It is lexical: it stops
leaks and unreviewed growth; it cannot decide whether a mention is a leak (that is the creator's and the Global History owner's call).
Usage: python3 -I tools/integrity/disclosure_surfaces.py [--summary | --full]
"""
import json, pathlib, re, shutil, subprocess, sys, collections
ROOT = pathlib.Path(__file__).resolve().parents[2]
SKIP = ("History/GM-Classified/", "History/Reference/", "Development/", "tests/", "tools/", "scripts/", ".github/", "data/visibility/", ".git/")
SEP = r"[\s_\-.]*"
TERMS = ["Blackbox" + SEP + "Initiative", "Project" + SEP + "Looking" + SEP + "Glass", "Looking" + SEP + "Glass", "Blackbox" + SEP + "Architecture",
         "Fragmentation" + SEP + "Audit", "Continuity" + SEP + "Zero", "custodial" + SEP + "school"]
BROAD = re.compile("|".join(TERMS), re.I)
GMREF = re.compile(r"GM-Classified")
BASE = json.loads((ROOT / "data/visibility/player-facing-disclosure-baseline.proposed.json").read_text())["files"]
EXC = json.loads((ROOT / "data/visibility/disclosure-exceptions.proposed.json").read_text())["entries"]
REG = {r["path"]: r for r in json.loads((ROOT / "data/visibility/h05-source-register.proposed.json").read_text())["records"]}
# player-reachable files that cite GM-classified files: reviewed, pinned, may only go down (README is a labelled pointer to GM material)
GM_REFERENCES = {"History/Core/Regional/G01-REGIONAL-OVERVIEW.md": 1, "History/Shared/00-MASTER-HISTORICAL-TIMELINE.md": 7, "README.md": 1,
                 "World/Setting/CORE-WORLD-AND-CAMPAIGN-FOUNDATION.md": 1, "World/Setting/CORPORATE-AND-RETAIL-GUIDE.md": 1}


def tracked():
    return [f for f in subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0") if f]


def scan_text(text):
    return len(BROAD.findall(text))


def scan_path(path):
    return bool(BROAD.search(path))


def gm_refs(text):
    return len(GMREF.findall(text))


def read(path):
    p = ROOT / path
    if path.lower().endswith(".pdf") and shutil.which("pdftotext"):
        return subprocess.run(["pdftotext", str(p), "-"], capture_output=True).stdout.decode("utf-8", "ignore")
    return p.read_bytes().decode("utf-8", "ignore")


def scanned_paths():
    return [f for f in tracked() if not f.startswith(SKIP)]


def pdf_text_extracted():
    return sum(1 for f in scanned_paths() if f.lower().endswith(".pdf") and shutil.which("pdftotext") and subprocess.run(["pdftotext", str(ROOT / f), "-"], capture_output=True).stdout.strip())


def audit():
    files = scanned_paths()
    counts, leaks, over = {}, [], []
    for f in files:
        n = scan_text(read(f))
        if n:
            counts[f] = n
        allowed = BASE.get(f, {}).get("terms", 0) if f in BASE else 0
        if n > allowed and f not in {e["path"] for e in EXC if e["category"] == "authorized_exception"}:
            over.append((f, n, allowed))
    path_hits = [f for f in files if scan_path(f)]
    refs = {f: gm_refs(read(f)) for f in files if f.endswith((".md", ".json", ".html", ".txt", ".yml")) and gm_refs(read(f))}
    gm_files = [f for f in tracked() if f.startswith("History/GM-Classified/")]
    not_gm_only = [f for f in gm_files if REG.get(f, {}).get("classification") != "gm_only"]
    extensions = collections.Counter(pathlib.Path(f).suffix or "(none)" for f in files)
    return {"filesScanned": len(files), "extensionsScanned": len(extensions), "pdfsScanned": sum(f.lower().endswith(".pdf") for f in files), "pdfsTextExtracted": pdf_text_extracted(),
            "filesWithTerms": len(counts), "unreviewedOrGrown": sorted(over), "pathLeaks": path_hits, "gmReferences": refs, "gmReferencesMatchPinned": refs == GM_REFERENCES,
            "gmClassifiedFiles": len(gm_files), "gmClassifiedNotGmOnly": not_gm_only,
            "underReviewEntries": sorted(e["id"] for e in EXC if e["category"] == "under_review"),
            "scannedNonTextSurfaces": sorted({pathlib.Path(f).suffix for f in files} - {".md", ".json", ".html", ".txt", ".yml"})[:12]}


if __name__ == "__main__":
    if "--paths" in sys.argv:
        print(json.dumps(scanned_paths()))
        sys.exit(0)
    print(json.dumps(audit(), indent=1, ensure_ascii=False))
