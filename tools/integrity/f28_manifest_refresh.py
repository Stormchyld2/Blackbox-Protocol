#!/usr/bin/env python3
"""Keep the F28 module manifest's pinned source versions equal to the current owner files (N-010 reconciliation).

The manifest pins each rule source by git blob. When an owner file changes, its pin goes stale. --check lists stale pins;
--apply re-pins them (only after the change has been checked against the options that cite the rule) and re-points R01-R06 to
their rule owner `Rules/Foundation/R01-R06-CORE-RESOLUTION.md`. DESIGN-NOTES.md is not pinned any more for R01-R06.
Usage: python3 -I tools/integrity/f28_manifest_refresh.py --check | --apply
"""
import json, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
MF = ROOT / "Rules/Optional-and-Configuration/F28-module-manifest.v1.json"
OWNER = "Rules/Foundation/R01-R06-CORE-RESOLUTION.md"
RCORE = {f"R0{i}" for i in range(1, 7)}


def blob(path):
    return subprocess.check_output(["git", "hash-object", path], cwd=ROOT, text=True).strip()


def stale(m):
    out = []
    for r in m["ruleSources"]:
        for f in r["sourceFiles"]:
            p = OWNER if r["ruleId"] in RCORE else f["path"]
            if p != f["path"] or blob(p) != f["blobSha"]:
                out.append((r["ruleId"], f["path"], p, f["blobSha"], blob(p)))
    return out


if __name__ == "__main__":
    text = MF.read_text()
    m = json.loads(text)
    st = stale(m)
    if "--apply" in sys.argv:
        for rid, old_path, new_path, old, new in st:
            text = text.replace(f"git:{old}", f"git:{new}").replace(old, new)
        m = json.loads(text)
        for r in m["ruleSources"]:
            if r["ruleId"] in RCORE:
                for f in r["sourceFiles"]:
                    f["path"] = OWNER
        MF.write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n")
        st = stale(json.loads(MF.read_text()))
    print(json.dumps({"stalePins": [s[0] for s in st], "count": len(st), "sources": len(m["ruleSources"])}, indent=1))
