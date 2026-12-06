"""Generate tests/fixtures/canonical-manifest.json from the current tree.

The manifest records, for each canonical file, that it exists, a minimum size, and
(for rule documents) its headings, so deleting a file, deleting a section or truncating
a document fails tests/canonical-integrity-manifest.test.mjs. Regenerate deliberately,
in the same commit as an intentional restructure, and review the diff: a removed
heading or a lowered minimum is a content change.

Files owned by active workstreams are recorded as existence-only so this gate never
blocks that work (see PROTECTED).
"""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "tests/fixtures/canonical-manifest.json"

# Existence-only: owned by active branches (F28 matrix, Quick Start, F29, Players-Handbook outline, global history).
PROTECTED = {
    "Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md",
    "Publications/Quick-Start-Rules/QUICK-START-RULES.md",
    "Publications/Quick-Start-Rules/Manuscript/THE-LATE-RETURN.md",
    "Publications/F29-Publication-Structure.md",
    "Publications/Players-Handbook/00-OUTLINE.md",
    "Publications/Players-Handbook/Chapters/22-history-2001-2010.md",
}
DOC_ROOTS = ("Rules/", "Mechanics/", "Resources/GM-Support/", "Resources/Reference/", "Publications/", "World/Setting/", "World/Characters/", "World/Equipment-and-Commerce/", "Adventures/")
EXTRA = ["AGENTS.md", "Development/DESIGN-NOTES.md", "Development/HANDOFF-PROMPT.md", "Development/GAP-REGISTER.md", "README.md"]
JSON_ROOTS = ("Mechanics/", "World/Equipment-and-Commerce/", "data/dead-zone/")
HUGE = 400_000  # bytes: headings limited to H1-H2, size floor looser
SIZE_FLOOR_MD = 0.85
SIZE_FLOOR_JSON = 0.95
SKIP_JSON = {"World/Equipment-and-Commerce/RETAIL-EXPANSION-DRAFT.json", "World/Equipment-and-Commerce/MARKET-CATALOGUE-R6.json"}


def tracked():
    return [f for f in subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0") if f]


def headings(text, depth):
    out, fence = [], False
    for line in text.split("\n"):
        if line.startswith("```"):
            fence = not fence
        if fence:
            continue
        m = re.match(r"^(#{1,%d})\s+(\S.*?)\s*#*\s*$" % depth, line)
        if m:
            out.append(m.group(2).strip())
    return out


def main():
    files = tracked()
    entries = []
    for f in sorted(files):
        p = ROOT / f
        is_md = f.endswith(".md") and (f.startswith(DOC_ROOTS) or f in EXTRA)
        is_json = f.endswith(".json") and f.startswith(JSON_ROOTS) and f not in SKIP_JSON
        if not (is_md or is_json):
            continue
        size = p.stat().st_size
        e = {"path": f}
        if f in PROTECTED:
            e["existenceOnly"] = True
        elif is_md:
            text = p.read_text(encoding="utf-8")
            e["minBytes"] = int(size * SIZE_FLOOR_MD)
            e["headings"] = headings(text, 2 if size > HUGE else 3)
        else:
            data = json.loads(p.read_text(encoding="utf-8"))
            e["minBytes"] = int(size * SIZE_FLOOR_JSON)
            if isinstance(data, dict):
                e["topLevelKeys"] = sorted(data.keys())
        entries.append(e)
    # DESIGN-NOTES resolution procedures are individually required.
    manifest = {
        "schemaVersion": 1,
        "purpose": "Detects deleted files, deleted sections and large truncations in canonical documents. Regenerate with tools/integrity/generate_manifest.py only for an intentional restructure.",
        "requiredHeadingsInFile": {
            "Development/DESIGN-NOTES.md": [
                "R01 Direct attribute checks", "R02 Assistance, retries and extended checks", "R03 Difficulty and modifier handling",
                "R04 Circumstance D20", "R05 Psychological pressure", "R06 Probability reference",
            ]
        },
        "files": entries,
    }
    OUT.write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(entries)} files")


if __name__ == "__main__":
    sys.exit(main())
