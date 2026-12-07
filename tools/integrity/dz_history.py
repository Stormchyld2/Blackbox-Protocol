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


ARCH = {a["archetype"]: a for a in CAT.get("referenceArchetypes", [])}


def archetype_acquisition(eq, year, route):
    """Whether a unit of an omitted archetype can be obtained in a campaign year by a route.
    'ordinary_marketplace': never while its Dead Zone eligibility is unresolved (settlement founding years are only a lower bound for
    settlement operations, not proof of product availability). 'owned': an owned unit is always kept (F17A/F17B). 'scenario_provenance':
    a scenario may establish provenance; the GM's established source applies, not a catalogue rule."""
    a = ARCH[eq]
    if route == "owned" or route == "scenario_provenance":
        return True
    if route == "ordinary_marketplace":
        return "unresolved" not in a["historicalEligibility"]["status"] and a["acquisitionAuthorization"]["ordinaryMarketplaceAcquisition"] is True
    raise ValueError(route)


def at_year(year):
    ops = CAT["supplierOperations"]
    st = collections.Counter(branch_status(o, year) for o in ops)
    return {"year": year, "settlementsExisting": sum(1 for s in SET if settlement_exists(s, year)),
            "settlementsNotYetFounded": sum(1 for s in SET if not settlement_exists(s, year)),
            "branchesEligible": st["eligible_chain_date_unestablished"], "branchesIneligible": st["ineligible"]}


def summary():
    yrs = sorted(F.values())
    gaps = {"chainFoundingDates": len(CAT["chains"]), "localItemProductionStart": len(CAT["localItems"]),
            "productClassTransitionDates": 3,
            "archetypeEligibilityDates": sum(1 for a in ARCH.values() if "unresolved" in a["historicalEligibility"]["status"])}
    # exact boundaries: each settlement is absent the year before its founding year and present in it
    bad = [s for s, y in F.items() if settlement_exists(s, y - 1) or not settlement_exists(s, y)]
    return {"settlementsWithEstablishedDate": len(F), "settlements": len(SET), "foundedBeforeEra": sum(y < ERA_START for y in F.values()),
            "foundedInEra": sum(ERA_START <= y <= BASELINE for y in F.values()), "foundedAfterBaseline": sum(y > BASELINE for y in F.values()),
            "earliestFounded": min(yrs), "latestFounded": max(yrs), "foundedByYear": {str(k): v for k, v in sorted(collections.Counter(yrs).items()) if k >= ERA_START},
            "boundaryViolations": bad, "eraLabelMismatches": era_label_mismatches(), "chronologyGaps": gaps, "byCampaignYear": [at_year(y) for y in range(ERA_START, BASELINE + 1)],
            "branches": len(CAT["supplierOperations"]), "chains": len(CAT["chains"]),
            "archetypes": {"count": len(ARCH), "ordinaryMarketplaceByYear": {str(y): sorted(e for e in ARCH if archetype_acquisition(e, y, "ordinary_marketplace")) for y in range(ERA_START, BASELINE + 1)},
                           "ownedKeptByYear": {str(y): all(archetype_acquisition(e, y, "owned") for e in ARCH) for y in range(ERA_START, BASELINE + 1)},
                           "inAnySupplierInventory": sorted(e for e in ARCH if any(x["sku"] in (e, "SKU-" + e) for i in CAT["inventories"] for x in i["items"])),
                           "withStockOrSupplier": sorted(e for e, a in ARCH.items() if a["localStock"] is not None or a["supplierAssignments"])}}


if __name__ == "__main__":
    a = sys.argv[1:]
    print(json.dumps(at_year(int(a[a.index("--year") + 1])) if "--year" in a else summary(), indent=1))
