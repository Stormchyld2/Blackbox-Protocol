#!/usr/bin/env python3
"""Paper-play verification of the Proposed mechanical foundation across the three eras (2026-12-08).

Each scenario walks one concrete case end to end through the Proposed models (agricultural year, property acquisition, construction, crafting dependencies,
settlement operations, economic transactions) and checks the result against stated expectations. PASS means the arithmetic closes and the rules compose; FLAG means
a gap or tension is reported (never hidden). This is paper arithmetic, not a human playtest and never reported as one. Usage: python3 -I tools/integrity/paper_play_eras.py
"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import agri_model as AM, agri_reconcile as AR, property_model as PM, sl_market as SL
import construction_ladder as CL, construction_crew as CC, facility_capacity as FC, property_valuation as PV, construction_material_families as MF
import dz_local_candidates as LC

RESULTS = []


def add(sid, era, area, title, status, detail):
    RESULTS.append({"id": sid, "era": era, "area": area, "title": title, "status": status, "detail": detail})


def run():
    # 1 Dead Zone agricultural years: two normal years then two poor years, shortage is not debt and recovery follows F20 counters
    seq = AM.run_sequence("NNPP")
    short = D(seq[-1]["shortfallRations"])
    stores_ok = all(D(y["storeAfter"]) >= 0 for y in seq)
    link = AR.shortage_link()
    add("E1", "Dead Zone", "agricultural year", "Household of four, two workers, NNPP", "PASS" if stores_ok and short > 0 and D(link["ifSpreadEvenly"]["critical"]) < 100 else "FAIL",
        f"store never negative; second poor year leaves {short} rations unmet, which spread evenly would reach critical in {link['ifSpreadEvenly']['critical']} days, so the household must ration, trade or forage under F20 (no new hunger system)")
    # 2 Dead Zone construction and labor value of a family house with a mixed crew
    hh = CC.facility_rows()["family house"]["Dead Zone"]
    add("E2", "Dead Zone", "construction", "Family house with a mixed crew", "PASS" if hh["hours"] == "2000" and hh["scale"] == 8 and D(hh["mixedCrewBVU"]) < D(CL.rows()["family house"]["laborOnlyBuildBVUUpperBound"]) else "FAIL",
        f"{hh['hours']} hours, scale {hh['scale']}, {hh['elapsedDaysAtMaxCrew']} elapsed days at the scale crew (N-1), labor value {hh['mixedCrewBVU']} BVU against 100 BVU starting funds: purchase is out of reach, custody and shared construction are the route")
    # 3 Dead Zone property acquisition: reference rent as a share of one worker's productive days (RF-86)
    r = PV.example_rows()["residential"]["Dead Zone"]
    add("E3", "Dead Zone", "property acquisition", "Negotiated lease of a family house", "PASS" if D(r["shareOfProductiveDays"]) <= D("0.45") else "FLAG",
        f"reference rent {r['referenceRentPerYear']} BVU a year is {r['rentInLevel3WorkerDays']} level III worker-days ({r['shareOfProductiveDays']} of a worker's 159.6 productive days, {r['shareOfUsableDays']} of the 266 usable days; household work takes 40% first, RF-86) before land and materials; materials sensitivity {r['costRentWithMaterialsSensitivityPerYear']} BVU")
    # 4 Dead Zone maintenance over three years with a deficit
    y1 = PM.assess_year(200, 100, 0); y2 = PM.assess_year(200, 200, y1["backlogAfter"])
    add("E4", "Dead Zone", "settlement operations", "Annual maintenance with a half-done year and a catch-up year", "PASS" if (not y1["step"]) and y1["backlogAfter"] == 100 and (not y2["step"]) else "FAIL",
        f"year 1 half done carries a backlog of {y1['backlogAfter']}; year 2 full hours pay the requirement and keep the backlog ({y2['backlogAfter']}), no condition step, no double counting")
    # 5 Dead Zone local candidate activation in 2046 and 2051
    c = LC.build()["statesBySettlementItemPairs"]
    add("E5", "Dead Zone", "economic transactions", "Local candidate availability by campaign year", "PASS" if c["2046"].get("excluded", 0) > 0 and "excluded" not in c["2051"] else "FAIL",
        f"2046: {c['2046'].get('active candidate', 0)} active-candidate pairs and {c['2046'].get('excluded', 0)} excluded before founding; 2051: {c['2051'].get('active candidate', 0)} active, none excluded; activation creates no stock")
    # 6 Signal Lost transaction under a strained route
    st = SL.state("Strained", "Partial")
    buy = SL.cents(SL.buy_exact(1000, st, 1)); sell = SL.merchant_offer_exact(1000, st, "Good", 1)
    add("E6", "Signal Lost", "economic transactions", "A $10.00 item bought and sold on a strained route with partial local supply", "PASS" if st == "Limited" and buy == 1250 else "FAIL",
        f"state {st}, buy ${buy/100:.2f}, merchant offer on a good-condition item ${float(sell)/100:.2f}; dollars only, no BVU")
    # 7 Signal Lost construction and rent in dollars
    sl = CC.facility_rows()["family house"]["Signal Lost"]
    add("E7", "Signal Lost", "construction", "Family house with partial mechanization", "PASS" if sl["hours"] == "1400" and sl["scale"] == 8 else "FAIL",
        f"{sl['hours']} hours (factor 0.70), scale {sl['scale']}, {sl['elapsedDaysAtMaxCrew']} elapsed days at the scale crew (N-1); dollar labor value follows the F18A income ladder, materials need F18 quotes")
    # 8 Core transaction and rent: labor-only lower bound is a floor
    core = PV.example_rows()["residential"]["Core"]
    add("E8", "Core", "property acquisition", "Core family house labor value and rent reference", "FLAG",
        f"labor-only value ${core['replacementLaborOnly']}, reference rent ${core['referenceRentPerYear']} a year: a floor only; land and materials are missing, so a quoted or comparable rent governs. Reported, not hidden")
    # 9 Settlement operations: clinic capacity and service rating (all eras)
    cap = FC.scenarios()
    delivered = PM.delivered(4, PM.operational(10, 6, 4)); rating = PM.rating(delivered, 4)
    add("E9", "All eras", "settlement operations", "Clinic with ten installed units, staff for six, supplies for four", "PASS" if cap["clinicF22AExample"]["operational"] == "4" and rating == 6 else "FAIL",
        f"operational {cap['clinicF22AExample']['operational']}; with demand of four the service rating is {rating} (delivered divided by demand); a degraded clinic gives {cap['clinicDegraded']['operational']}")
    # 10 Crafting and construction dependencies: materials for a house exist as records
    tk = MF.takeoff()
    add("E10", "Dead Zone", "crafting", "Materials for a family house are obtainable as records", "FLAG",
        f"{len(MF.TAKEOFF_FAMILY_HOUSE)} material lines now exist as records (17 new forms plus existing); take-off {tk['totalBVU']} BVU ({tk['withoutWiringBVU']} without wire) against {tk['laborOnlyBVU']} BVU labor; the wire valuation and Core prices are open")
    return RESULTS


def summary():
    r = run()
    counts = {k: sum(1 for x in r if x["status"] == k) for k in ("PASS", "FLAG", "FAIL")}
    return {"scenarios": r, "counts": counts, "humanPlaytest": "not conducted; paper arithmetic only", "eras": sorted({x["era"] for x in r}), "areas": sorted({x["area"] for x in r})}


if __name__ == "__main__":
    print(json.dumps(summary(), indent=1))
