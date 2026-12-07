#!/usr/bin/env python3
"""Campaign-date applicability of the Dead Zone catalogue (creator decision 2026-12-07).

One authoritative catalogue (baseline 2051) is filtered by campaign year (Dead Zone begins 2046). Only dates already
established in canon are used: settlement founding years in `History/Dead-Zone/08B-DEAD-ZONE-SETTLEMENT-FORMATION.md`.
Nothing here invents a date; every missing date is counted as a registered chronology gap.
Usage: python3 -I tools/integrity/dz_history.py [--summary | --year YYYY]
"""
import json, pathlib, re, sys, collections
ROOT = pathlib.Path(__file__).resolve().parents[2]
CAT = json.loads((ROOT / "data/dead-zone/DEAD-ZONE-CATALOGUE.json").read_text())
H = (ROOT / "History/Dead-Zone/08B-DEAD-ZONE-SETTLEMENT-FORMATION.md").read_text()
ERA_START, BASELINE = 2046, 2051


def founded():
    """settlement id -> founding year, exactly as the approved history states it."""
    out = {}
    for m in re.finditer(r"### (DZ-SET-\d+) .*?\n\n\*\*Location:\*\*[^\n]*?\*\*Founded:\*\* (\d{4})", H):
        out[m.group(1)] = int(m.group(2))
    return out


def era_label_mismatches():
    """The history labels each founding year with its era; the parsed year must agree with the label."""
    bad = []
    for m in re.finditer(r"### (DZ-SET-\d+) .*?\*\*Founded:\*\* (\d{4}) \(([^)]*)\)", H):
        y, lab = int(m.group(2)), m.group(3)
        want = "Dead Zone" if y >= 2046 else "Signal Lost" if y >= 2031 else None
        if want and want != lab:
            bad.append(m.group(1))
    return bad


F = founded()
SET = {s["settlementId"]: s for s in CAT["settlements"]}
CHAIN = {c["id"]: c for c in CAT["chains"]}


def settlement_exists(sid, year):
    return F[sid] <= year


def branch_status(op, year):
    """Eligibility of one supplier branch at a campaign year.
    'ineligible': its settlement, or the settlement that founded its chain, does not yet exist.
    'eligible_chain_date_unestablished': both exist; the chain's own founding date is a registered gap, so only a lower bound is known."""
    if not settlement_exists(op["settlementId"], year):
        return "ineligible"
    if not settlement_exists(CHAIN[op["chainId"]]["foundingSettlementId"], year):
        return "ineligible"
    return "eligible_chain_date_unestablished"


def at_year(year):
    ops = CAT["supplierOperations"]
    st = collections.Counter(branch_status(o, year) for o in ops)
    return {"year": year, "settlementsExisting": sum(1 for s in SET if settlement_exists(s, year)),
            "settlementsNotYetFounded": sum(1 for s in SET if not settlement_exists(s, year)),
            "branchesEligible": st["eligible_chain_date_unestablished"], "branchesIneligible": st["ineligible"]}


def summary():
    yrs = sorted(F.values())
    gaps = {"chainFoundingDates": len(CAT["chains"]), "localItemProductionStart": len(CAT["localItems"]),
            "productClassTransitionDates": 3}
    # exact boundaries: each settlement is absent the year before its founding year and present in it
    bad = [s for s, y in F.items() if settlement_exists(s, y - 1) or not settlement_exists(s, y)]
    return {"settlementsWithEstablishedDate": len(F), "settlements": len(SET), "foundedBeforeEra": sum(y < ERA_START for y in F.values()),
            "foundedInEra": sum(ERA_START <= y <= BASELINE for y in F.values()), "foundedAfterBaseline": sum(y > BASELINE for y in F.values()),
            "earliestFounded": min(yrs), "latestFounded": max(yrs), "foundedByYear": {str(k): v for k, v in sorted(collections.Counter(yrs).items()) if k >= ERA_START},
            "boundaryViolations": bad, "eraLabelMismatches": era_label_mismatches(), "chronologyGaps": gaps, "byCampaignYear": [at_year(y) for y in range(ERA_START, BASELINE + 1)],
            "branches": len(CAT["supplierOperations"]), "chains": len(CAT["chains"])}


if __name__ == "__main__":
    a = sys.argv[1:]
    print(json.dumps(at_year(int(a[a.index("--year") + 1])) if "--year" in a else summary(), indent=1))
