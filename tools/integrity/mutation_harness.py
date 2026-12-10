"""Verified mutation testing for the canonical-integrity gates.

Copies the repository to a disposable directory, and for each mutation: resets to
HEAD, applies the mutation, ASSERTS the working tree changed (a mutation that did not
occur is reported as NOT APPLIED, never as caught), runs the node integrity tests,
and records whether they failed. A control mutation (whitespace-only) must NOT be
caught. Usage: python3 tools/integrity/mutation_harness.py
"""
import json, pathlib, re, shutil, subprocess, sys, tempfile

SRC = pathlib.Path(__file__).resolve().parents[2]
MUTS = json.loads((pathlib.Path(__file__).parent / "mutations.json").read_text())
import os
if os.environ.get("MUT_SLICE"):
    _a, _b = os.environ["MUT_SLICE"].split(":")
    MUTS = MUTS[int(_a or 0):int(_b) if _b else None]
TESTS = ["tests/canonical-integrity-group3-property-upkeep.test.mjs", "tests/canonical-integrity-group4-dz-market.test.mjs", "tests/canonical-integrity-c3-water-mass.test.mjs", "tests/canonical-integrity-rf106-pricing-class.test.mjs", "tests/canonical-integrity-c1-c4-package-vessel.test.mjs", "tests/canonical-integrity-group5-ration-water.test.mjs", "tests/canonical-integrity-group2-property-economy.test.mjs", "tests/canonical-integrity-f28-f13-split.test.mjs", "tests/canonical-integrity-m2-reconciliation.test.mjs", "tests/canonical-integrity-combat-chain-corrections.test.mjs", "tests/canonical-integrity-rf105-whole-day-wording.test.mjs", "tests/canonical-integrity-manifest.test.mjs", "tests/canonical-integrity-links.test.mjs",
         "tests/canonical-integrity-constants.test.mjs", "tests/canonical-integrity-data.test.mjs",
         "tests/canonical-integrity-resolution.test.mjs", "tests/canonical-integrity-availability.test.mjs", "tests/canonical-integrity-moves.test.mjs", "tests/canonical-crafting-restoration.test.mjs", "tests/canonical-integrity-bvu-anchors.test.mjs", "tests/canonical-integrity-condition-coverage.test.mjs", "tests/canonical-integrity-bvu-salvage.test.mjs", "tests/canonical-integrity-bvu-labor.test.mjs", "tests/canonical-integrity-dz-kits.test.mjs", "tests/canonical-integrity-proposed.test.mjs", "tests/canonical-integrity-scenarios.test.mjs", "tests/canonical-integrity-outline.test.mjs", "tests/canonical-integrity-r11-gaps.test.mjs", "tests/canonical-integrity-sl-market.test.mjs", "tests/canonical-integrity-r11-classify.test.mjs", "tests/core-inventory-catalogue.test.mjs", "tests/canonical-integrity-dz-history.test.mjs", "tests/canonical-integrity-resolve.test.mjs", "tests/canonical-integrity-f28-manifest-currency.test.mjs", "tests/canonical-integrity-dz-archetypes.test.mjs", "tests/canonical-integrity-dz-occupations.test.mjs", "tests/canonical-integrity-crafting-d10-d11.test.mjs", "tests/canonical-integrity-dz-cross-skill.test.mjs", "tests/canonical-integrity-crafting-materials.test.mjs", "tests/canonical-integrity-agri-model.test.mjs", "tests/canonical-integrity-dz-kit-corrections.test.mjs", "tests/canonical-integrity-property-model.test.mjs", "tests/canonical-integrity-disclosure-surfaces.test.mjs", "tests/canonical-integrity-proposed-classes.test.mjs", "tests/canonical-integrity-property-audit.test.mjs", "tests/canonical-integrity-construction-ladder.test.mjs", "tests/canonical-integrity-construction-materials.test.mjs", "tests/canonical-integrity-lease-validation.test.mjs", "tests/canonical-integrity-comprehensive-audit.test.mjs", "tests/canonical-integrity-agri-reconcile.test.mjs", "tests/canonical-integrity-construction-crew.test.mjs", "tests/canonical-integrity-facility-capacity.test.mjs", "tests/canonical-integrity-property-valuation.test.mjs", "tests/canonical-integrity-construction-material-families.test.mjs", "tests/canonical-integrity-vet-archetype.test.mjs", "tests/canonical-integrity-dz-local-candidates.test.mjs", "tests/canonical-integrity-housekeeping-registers.test.mjs", "tests/canonical-integrity-readiness-2026-12-08.test.mjs", "tests/canonical-integrity-food-energy-basis.test.mjs", "tests/canonical-integrity-shortage-modes.test.mjs", "tests/canonical-integrity-livestock-rules.test.mjs", "tests/canonical-integrity-food-price-policy.test.mjs", "tests/canonical-integrity-f22c-gaps.test.mjs", "tests/canonical-integrity-crew-composition.test.mjs", "tests/canonical-integrity-era-site-factors.test.mjs", "tests/canonical-integrity-infrastructure-rates.test.mjs", "tests/canonical-integrity-size-class-reconcile.test.mjs", "tests/canonical-integrity-facility-capacity-review.test.mjs", "tests/canonical-integrity-rent-reference-review.test.mjs", "tests/canonical-integrity-wage-mapping-review.test.mjs", "tests/canonical-integrity-land-value-review.test.mjs", "tests/canonical-integrity-wage-food-review.test.mjs", "tests/canonical-integrity-household-production.test.mjs", "tests/canonical-integrity-household-cycle.test.mjs", "tests/canonical-integrity-labor-budget.test.mjs", "tests/canonical-integrity-f17a-inventory.test.mjs", "tests/canonical-integrity-partial-labor.test.mjs", "tests/canonical-integrity-dr-decisions-2026-12-09.test.mjs", "tests/canonical-integrity-final-audit-2026-12-09.test.mjs", "tests/canonical-integrity-eq146-vet-kit.test.mjs", "tests/canonical-integrity-labor-ledger.test.mjs", "tests/canonical-integrity-return-reconcile.test.mjs", "tests/canonical-integrity-mutation-manifest.test.mjs", "tests/historical-reference-integrity.test.mjs", "tests/canonical-integrity-wage-authority-review.test.mjs", "tests/canonical-integrity-starting-assets.test.mjs", "tests/canonical-integrity-corporate-continuity-matrix.test.mjs", "tests/canonical-integrity-n1-n2-reconcile.test.mjs", "tests/canonical-integrity-rf57-99-100-101-report.test.mjs", "tests/canonical-integrity-property-economics.test.mjs", "tests/canonical-integrity-f22h-valuation-verification.test.mjs", "tests/canonical-integrity-sprint-d1-d5.test.mjs", "tests/canonical-integrity-rf104-animal-water.test.mjs", "tests/canonical-integrity-rf103-mass-energy.test.mjs", "tests/canonical-integrity-rf05-rf07-construction-pricing.test.mjs"]


def sh(cmd, cwd, **k):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, **k)


def apply(m, wd):
    p = wd / m["file"]
    if m["op"] == "delete_file":
        p.unlink(); return
    t = p.read_text(encoding="utf-8")
    if m["op"] == "replace":
        p.write_text(t.replace(m["old"], m["new"], 1), encoding="utf-8")
    elif m["op"] == "regex":
        p.write_text(re.sub(m["old"], m["new"], t, count=1), encoding="utf-8")
    elif m["op"] == "regex_all":
        p.write_text(re.sub(m["old"], m["new"], t), encoding="utf-8")
    elif m["op"] == "truncate":
        p.write_text(t[: int(len(t) * m["keep"])], encoding="utf-8")
    elif m["op"] == "json_replace":
        p.write_text(t.replace(m["old"], m["new"], 1), encoding="utf-8")


def main():
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="mut-"))
    wd = tmp / "r"
    shutil.copytree(SRC, wd, ignore=shutil.ignore_patterns("node_modules"))
    sh(["git", "add", "-A"], wd); sh(["git", "-c", "user.email=m@x", "-c", "user.name=m", "commit", "-qm", "snap", "--allow-empty"], wd)
    results = []
    for m in MUTS:
        if m.get("status") == "retired":
            results.append((m["id"], "RETIRED", m["desc"])); continue
        sh(["git", "reset", "-q", "--hard", "HEAD"], wd); sh(["git", "clean", "-fdq"], wd)
        assert not sh(["git", "status", "--porcelain"], wd).stdout.strip(), "tree not clean before mutation"
        apply(m, wd)
        changed = bool(sh(["git", "status", "--porcelain"], wd).stdout.strip())
        if not changed:
            results.append((m["id"], "NOT APPLIED", m["desc"])); continue
        sh(["git", "add", "-A"], wd)  # so git ls-files sees it (deletions/new)
        r = sh(["node", "--test", *TESTS], wd)
        caught = r.returncode != 0
        results.append((m["id"], "CAUGHT" if caught else "NOT CAUGHT", m["desc"]))
    shutil.rmtree(tmp, ignore_errors=True)
    bad = 0
    for i, s, d in results:
        exp = next(x for x in MUTS if x["id"] == i)["expect"]
        ok = s == "RETIRED" or {"caught": s == "CAUGHT", "not_caught": s == "NOT CAUGHT", "not_applied": s == "NOT APPLIED"}[exp]
        bad += not ok
        print(f"{i:5} {s:11} expect={exp:7} {'OK ' if ok else 'FAIL'} {d}")
    print(f"\n{len(results)} mutations, {bad} unexpected")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
