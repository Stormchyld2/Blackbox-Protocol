#!/usr/bin/env python3
"""RF-70 economic reconciliation (2026-12-09): reconstructs the owner and tenant agricultural-return comparison from canonical values, separates gross output,
household consumption, marketable surplus, tenant obligation, operating costs, land, tools and capital, labor, risk and net return, and quantifies each candidate
explanation of the disparity with existing data. Investigation only: it changes no wage, yield, price, share, land value or cost, and it assigns no amount the
canon does not contain (a gap is reported as a gap).
Reads: F20A crop yields and field-days (agri_model), the ration-share mix (labor_budget.per_acre), the approved wage 2 BVU (level 1), 5 BVU (level 3), the
catalogue grain price, the 25% tenant share (F22G), the F22G land use value, DZ catalogue values of hand tools (bvu_anchors), the F20A condition multipliers.
Usage: python3 -I tools/integrity/return_reconcile.py"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import agri_model as AM
import labor_budget as LB
import labor_ledger as LL
import property_valuation as PV
from bvu_anchors import points, K

W1 = LB.W1
W3 = D(5)
PRICE = LB.PRICE
SHARE = LB.SHARE
PROD_DAYS = LL.PRODUCTIVE
NEED = D(1460)


def q(x, p="0.1"):
    return str(D(x).quantize(D(p)))


def per_acre():
    a = LB.per_acre()
    return {"gross": a["gross"], "net": a["net"], "fieldDays": a["fieldDays"], "seedAndLosses": a["gross"] - a["net"]}


def components():
    """The ten separations the instruction asks for, per cultivated acre and for the reference household farm (2.59 acres, four persons)."""
    a = per_acre()
    acres = NEED / a["net"]
    _, eq = points()
    tools = {i: D(eq[i]) / K for i in ("EQ-120", "EQ-121", "EQ-122")}
    land_use_bvu = D(PV.land_use_value_dz()[0])
    return {"perAcre": {"1 gross production (rations)": q(a["gross"]), "operating losses already netted: seed kept back and processing and storage loss (rations)": q(a["seedAndLosses"]),
                        "10 net production (rations)": q(a["net"]), "4 landlord share, 25% of net, in kind (rations)": q(a["net"] * SHARE), "tenant keeps (rations)": q(a["net"] * (1 - SHARE)),
                        "8 field labor (days)": q(a["fieldDays"], "0.01"), "8 field labor at the level 1 wage (BVU)": q(a["fieldDays"] * W1), "8 field labor at the level 3 wage (BVU)": q(a["fieldDays"] * W3),
                        "6 land use value F22G (BVU, acre-share basis)": q(land_use_bvu, "1")},
            "household": {"cultivatedAcres": q(acres, "0.01"), "2 food consumed (rations)": q(NEED, "1"), "3 marketable surplus at need-sized acreage (rations)": "0",
                          "field days": q(acres * a["fieldDays"]), "share of one worker's 159.6 productive days": q(acres * a["fieldDays"] / PROD_DAYS * 100),
                          "household maintenance days (F20A, not priced)": str(LB.MAINT)},
            "7 tools and capital": {"handToolSetBVU": q(tools["EQ-120"], "0.01"), "hoseBVU": q(tools["EQ-121"], "0.01"), "fencingBVU": q(tools["EQ-122"], "0.01"), "oneTimeTotalBVU": q(sum(tools.values()), "0.01"),
                                    "amortization": "gap: no service life, depreciation or interest rule exists for farm tools (F22G service lives cover buildings only)", "animalAndMachineCapital": "outside the human-powered baseline (F20A 4)"},
            "5 operating costs": {"inRationsAlreadyNetted": q(a["seedAndLosses"]), "inBVUOtherThanTools": "gap: no fertilizer, seed purchase, repair or fuel cost exists for the human-powered baseline",
                                  "inDaysOther": "60 maintenance days per household (F20A 5): building, tool and fence repair and trade trips, not all attributable to farming"},
            "9 risk": {"conditionMultipliers": {k: str(v) for k, v in AM.CONDITION.items()}, "probabilities": "gap: conditions are declared by world-state indicators (F24), never rolled; no frequency exists, so no expected return can be computed"},
            "physicalVersusMoney": "net rations are physical output (food security); realized money income needs a sale, and the Dead Zone has no procedure that sells a household's surplus (RF-89 and the settlement stock record); the need-sized farm has no surplus to sell"}


def ratios():
    a = per_acre()
    net_day = a["net"] / a["fieldDays"]
    gross_day = a["gross"] / a["fieldDays"]
    owner = net_day / W1
    tenant = net_day * (1 - SHARE) / W1
    return {"netRationsPerFieldDay": q(net_day), "grossRationsPerFieldDay": q(gross_day), "wageLevel1": str(W1), "ownerNetOverWage": q(owner), "tenantNetOverWage": q(tenant),
            "landlordOverWage": q(net_day * SHARE / W1), "unit": "rations per field-day at the 1 BVU anchor against BVU per day; the comparison is physical output per day, not money",
            "periodsMatch": "both sides are one field-day; the earlier 14.5 times compared 159.6 field-days of output with 266 paid days and is superseded (not authoritative)",
            "householdBasisInvariant": "a household of any number of workers has the same output per field-day"}


def explanations():
    a = per_acre()
    net_day = a["net"] / a["fieldDays"]
    owner = net_day / W1
    out = []

    def add(eid, title, status, owner_ratio, tenant_ratio, note):
        out.append({"id": eid, "explanation": title, "status": status, "ownerRatio": q(owner_ratio) if owner_ratio is not None else None,
                    "tenantRatio": q(tenant_ratio) if tenant_ratio is not None else None, "note": note})
    t = lambda x: x * (1 - SHARE)
    add("X1", "reproduced comparison (net rations per field-day over the level 1 wage)", "verified", owner, t(owner), "the baseline; equal days, net of seed and losses")
    add("X2", "gross output compared with a wage", "verified: not the cause (net is already used)", a["gross"] / a["fieldDays"] / W1, None, "gross would make the ratio larger")
    add("X3", "landlord and tenant obligation", "verified: owner and tenant differ by the 25% share only", owner, t(owner), "the share does not change the disparity (the owner is 24.9, the tenant 18.7)")
    tools = sum((D(points()[1][i]) / K for i in ("EQ-120", "EQ-121", "EQ-122")), D(0))
    acres = NEED / a["net"]
    net_hh = NEED - tools
    add("X4", "tools charged in full every year (worst case, no service life rule)", "verified bound: cannot explain", net_hh / (acres * a["fieldDays"]) / W1, None, f"{q(tools, '0.01')} BVU of hand tools against 1,460 rations a year")
    maint = LB.MAINT
    add("X5", "the 60 household maintenance days charged to farming", "hypothesis (F20A does not say they are farm labor)", NEED / (acres * a["fieldDays"] + maint) / W1, None, "building, fence and tool repair and trade trips; reduces the ratio to about a third")
    unfav = AM.CONDITION["unfavorable"]
    fail = AM.CONDITION["failure"]
    add("X6", "unfavorable year (x0.60)", "verified: stays far above the wage", owner * unfav, t(owner * unfav), "risk is declared, not rolled; no frequency exists")
    add("X7", "failure year (x0.20)", "verified: still above the wage", owner * fail, t(owner * fail), "the lowest condition multiplier")
    add("X8", "yield multiplier at which the owner equals the wage", "verified arithmetic", D(1), None, f"x{q(1 / owner, '0.001')}: far below the lowest approved multiplier (0.20)")
    add("X9", "output valued at the catalogue grain price (1.3333 BVU a ration)", "verified: direction opposite", owner * PRICE, t(owner * PRICE), "valuing food at its retail price enlarges the ratio")
    add("X10", "level 3 farm labor (5 BVU a day)", "sensitivity", net_day / W3, t(net_day / W3), "approved wage scale; competencies do not change field labor (RF-90)")
    add("X11", "labor omitted from F20A (processing, hauling, storage, marketing): multiple of field-days that would equalize", "verified arithmetic; the amount is a gap", D(1), None,
        f"field labor would have to be {q(owner)} times larger ({q(a['fieldDays'] * owner)} days an acre) for parity")
    add("X12", "household production spread over several workers", "verified: not a cause", owner, t(owner), "output per field-day does not depend on the number of workers")
    add("X13", "land contribution (landlord share, the canonical valuation of land)", "verified", None, None,
        f"{q(a['net'] * SHARE)} rations an acre, {q(a['net'] * SHARE / a['fieldDays'])} rations per field-day = {q(a['net'] * SHARE / a['fieldDays'] / W1)} times the wage; the share needed for land alone to absorb the gap is {q((1 - W1 / net_day) * 100)}%")
    return out


def anchor_labor_content():
    a = per_acre()
    days_per_ration = a["fieldDays"] / a["net"]
    return {"fieldDaysPerRation": q(days_per_ration, "0.0001"), "directFieldLaborValuePerRationLevel1": q(days_per_ration * W1, "0.001"), "directFieldLaborValuePerRationLevel3": q(days_per_ration * W3, "0.001"),
            "anchorBVUPerRation": "1", "anchorOverFieldLaborLevel1": q(1 / (days_per_ration * W1)), "anchorOverFieldLaborLevel3": q(1 / (days_per_ration * W3)),
            "share_of_anchor_not_direct_field_labor_level1": q((1 - days_per_ration * W1) * 100),
            "reading": "the two approved anchors (1 BVU = a ration; level 1 day = 2 BVU) with the F20A labor figures imply that direct field labor is about 4% of a ration's anchor value; land, tools, seed, risk, processing, storage and distribution would carry the rest; the canon prices none of them except land (25%) and seed and losses (netted)"}


def consequences():
    a = per_acre()
    net_day = a["net"] / a["fieldDays"]
    rows = []
    for k in (D(1), D(2), D(4), D(10)):
        rows.append({"extraFieldLaborMultiple": str(k), "fieldDaysPerAcre": q(a["fieldDays"] * k), "ownerRatio": q(net_day / k / W1), "tenantRatio": q(net_day * (1 - SHARE) / k / W1),
                     "householdFieldDays": q(NEED / a["net"] * a["fieldDays"] * k), "shareOfOneWorkersDays": q(NEED / a["net"] * a["fieldDays"] * k / PROD_DAYS * 100),
                     "peakQuarterAcresOneFarmer": q(LL.FIELD_CAP / (max(LB.per_acre()["byQuarter"].values()) * k), "0.01")})
    wages = []
    for w in (D(2), D(5), D(10)):
        earn = PROD_DAYS * w
        wages.append({"level1WageBVU": str(w), "ownerRatio": q(net_day / w), "tenantRatio": q(net_day * (1 - SHARE) / w), "annualEarnings": q(earn), "rationsBought": q(earn / PRICE, "1"),
                      "shareOfFourPersonGrain": q(earn / PRICE / NEED * 100), "houseLaborBVUIfEveryWageScales": q(D(1525) * w / W1, "1")})
    return {"extraLaborOption": rows, "wageOption": wages}


def build():
    return {"status": "investigation; no value changed", "components": components(), "ratios": ratios(), "explanations": explanations(), "anchorLaborContent": anchor_labor_content(),
            "consequences": consequences(),
            "rootCause": "reproduced and verified: the disparity is the arithmetic product of the F20A labor figures (about 11.3 direct field-days an acre for 562.9 net rations, 49.8 rations a field-day) and the two approved anchors (a ration is 1 BVU, a level 1 day is 2 BVU); it is not a period mismatch, not gross-for-net, not the landlord share, not household distribution, not explained by the canonical tool, seed or loss costs, and not removed by any approved condition multiplier; whether it is a genuine imbalance or the intended result of a land-scarce subsistence economy (F20B, DR-26) is an author decision",
            "unchanged": "no wage, yield, food price, tenant share, land value, labor figure or construction cost is altered"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
