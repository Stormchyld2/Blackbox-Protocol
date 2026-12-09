#!/usr/bin/env python3
"""DR-26B: household food production procedure (B2) built only from existing mechanics: F20 ration, F20A crop rates, sizing, labor and 5b shortage ledger, F18 catalogue
price, the approved wage scale and the F22G 25% landlord share. Creates no rate, wage, price, share or entitlement. The tenant payment base and medium are NOT
authorized by any source; the two readings below are labeled conditional illustrations, never rules.
Usage: python3 -I tools/integrity/household_production.py"""
import json, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import agri_model as AM
import agri_reconcile as AR
import food_affordability as FA
import property_valuation as PV
import land_value_review as LV

WAGE = FA.WAGE
DAYS = FA.PAID_DAYS    # RF-86: paid-day ceiling 159.6 (266 usable days less the 40% household share)
PRICE = FA.basket_costs()["B1 grain only"]          # BVU per ration equivalent, catalogue grain reference (1.3333); F20A 5d: a reference, not a standard
SHARE = PV.LANDLORD_SHARE
MARGIN = D("1.2")                                   # F20A section 5 planning margin (existing assumption)
YEAR = 365


def q(x, p="0.01"):
    return str(D(x).quantize(D(p)))


def net_per_acre():
    """Two readings of the 60/20/20 mix that exist in the repository. F20A sizing treats the weights as shares of RATIONS; F22G 5 and DR-13 treat them as shares of ACRES."""
    ration_share = 1 / sum(w / AM.net_rations_per_acre(k) for k, w in AM.MIX.items())
    acre_share = sum(w * AM.net_rations_per_acre(k) for k, w in AM.MIX.items())
    return ration_share, acre_share


def basis():
    rs, as_ = net_per_acre()
    return {"rationShareNetPerAcre": q(rs, "0.1"), "acreShareNetPerAcre": q(as_, "0.1"), "differencePercent": q((as_ / rs - 1) * 100, "0.1"),
            "landlord25PercentRationShare": q(rs * SHARE, "0.1"), "landlord25PercentAcreShare": q(as_ * SHARE, "0.1"),
            "f20aSizingUses": "ration-share (acres_for)", "f22gAndDr13Use": "acre-share (575.7 net, 144 BVU)"}


def acres(rations, cond="normal"):
    a = AM.acres_for(D(rations), cond)
    return a["cultivated"], a["byCrop"]


def plan(persons=4, workers=2, wage_levels=(), employment=D(1), store=D(0), tenant=None, margin=False, period=YEAR, land=True):
    """Steps 1-7 of the procedure for one year. tenant: None (owner or custodian), 'share' (25% of the net rations actually harvested, in kind) or 'fixed'
    (the F22G use value of one reference acre, in rations, whether or not the harvest meets it). Both tenant readings are ASSUMPTIONS awaiting approval."""
    need = D(persons) * period
    income = sum(WAGE[l] * DAYS * D(employment) for l in wage_levels)
    purchased = income / PRICE
    deficit = max(D(0), need - D(store) - purchased)
    target = deficit * (MARGIN if margin else 1)
    rs, _ = net_per_acre()
    if tenant == "share":
        harvest_needed = target / (1 - SHARE)
    elif tenant == "fixed":
        harvest_needed = None
    else:
        harvest_needed = target
    if tenant == "fixed":
        per_acre_kept = rs - D(PV.land_use_value_dz()[0])
        cultivated = target / per_acre_kept
        byCrop = {k: cultivated * (AM.MIX[k] / AM.net_rations_per_acre(k)) / sum(w / AM.net_rations_per_acre(c) for c, w in AM.MIX.items()) for k in AM.MIX}
    else:
        cultivated, byCrop = acres(harvest_needed)
    if not land:
        cultivated, byCrop = D(0), {k: D(0) for k in AM.MIX}
    held = cultivated * AM.FALLOW
    f = AM.farm(persons, workers, byCrop) if land else {"production": D(0), "fieldDaysYear": D(0), "peakQuarterDays": D(0), "peakQuarterCapacity": D(0), "peakFits": True, "spareDaysYear": D(0)}
    obligation = D(0)
    if tenant == "share":
        obligation = cultivated * rs * SHARE
    elif tenant == "fixed":
        obligation = cultivated * D(PV.land_use_value_dz()[0])
    return {"persons": persons, "workersFarming": workers, "need": str(need), "wageIncomeBVU": q(income, "1"), "purchasedRations": q(purchased, "1"), "store": str(store),
            "deficit": q(deficit, "1"), "plannedRations": q(target, "1"), "landHeld": land, "tenant": tenant or "none (owner or custodian)", "cultivatedAcres": q(cultivated), "heldAcresIfFallowIncluded": q(held),
            "tenantObligationRations": q(obligation, "1"), "production": str(f["production"]), "fieldDaysYear": str(f["fieldDaysYear"]), "peakQuarterDays": str(f["peakQuarterDays"]),
            "peakQuarterCapacity": str(f["peakQuarterCapacity"]), "peakFits": f["peakFits"], "spareDaysYear": str(f["spareDaysYear"]),
            "_cultivated": cultivated, "_byCrop": byCrop, "_obligation_per_year": obligation}


def public(p):
    return {k: v for k, v in p.items() if not k.startswith("_")}


def ledger(p, sequence, persons=4):
    """Years of N (normal) and P (poor: every crop unfavorable, multiplier 0.60). Production net of the tenant obligation; wages buy rations; F20A 5b ledger."""
    need = D(persons) * YEAR
    purchased = D(p["purchasedRations"])
    rows = []
    store = D(0)
    for ch in sequence:
        cond = "unfavorable" if ch == "P" else "normal"
        prod = sum(AM.net_rations_per_acre(k, cond) * a for k, a in p["_byCrop"].items())
        if p["tenant"] == "share":
            prod = prod * (1 - SHARE)
        elif p["tenant"] == "fixed":
            prod = prod - p["_obligation_per_year"]
        prod = max(D(0), prod)
        y = AR.household_year(store, prod, purchased, need)
        store = D(y["closingStore"])
        rows.append({"year": ch, "production": q(prod, "1"), "unmet": q(y["unmet"], "1"), "closingStore": q(store, "1")})
    return rows


def counters(supply_per_person_day):
    s = [D(supply_per_person_day)] * YEAR
    out = {}
    for mode in ("standard", "advanced"):
        c = AR.food_counter(s, mode)
        out[mode] = {"finalCounter": q(c["finalCounter"], "0.1"), "dayReached": c["dayReached"]}
    return out


def examples():
    rs, as_ = net_per_acre()
    A = plan(4, 2, (), margin=True)
    A0 = plan(4, 2, ())
    B_share = plan(4, 2, (), tenant="share", margin=True)
    B_fixed = plan(4, 2, (), tenant="fixed", margin=True)
    C = {str(e): plan(4, 1, (1,), D(e)) for e in ("1", "0.5", "0")}
    C_tenant = plan(4, 1, (1,), tenant="share")
    # the reported verification case on the acre-share basis (575.7 net a year)
    deficit = D(1460) - WAGE[1] * DAYS / PRICE
    verification = {"deficit": q(deficit, "1"), "acreShareBasis": q(deficit / as_, "0.01"), "rationShareBasis": q(deficit * sum(w / AM.net_rations_per_acre(k) for k, w in AM.MIX.items()), "0.01")}
    Dl = plan(4, 0, (1,), D(1), land=False)
    Dl["unmet"] = q(D(1460) - D(Dl["purchasedRations"]), "1")
    Dl["perPersonDayRation"] = q(D(Dl["purchasedRations"]) / 1460, "0.001")
    E = {"need": "1460", "unmet": "1460", "perPersonDayRation": "0"}
    return {"A": {"plan": public(A), "noMargin": public(A0), "years": ledger(A, "NPN")},
            "B": {"share": public(B_share), "fixed": public(B_fixed), "yearsShare": ledger(B_share, "NPN"), "yearsFixed": ledger(B_fixed, "NPN")},
            "C": {"plans": {k: public(v) for k, v in C.items()}, "tenantShareFullEmployment": public(C_tenant), "years": ledger(C["1"], "NPN"), "verification": verification},
            "D": {"plan": public(Dl), "counters": counters(D(Dl["purchasedRations"]) / 1460), "years": [{"year": "N", "unmet": Dl["unmet"]}, {"year": "N", "unmet": Dl["unmet"]}]},
            "E": {"plan": E, "counters": counters(D(0))}}


def tenant_payment_readings():
    rs, _ = net_per_acre()
    fixed = D(PV.land_use_value_dz()[0])
    out = {}
    for name, mult in (("normal", D(1)), ("unfavorable", D("0.60")), ("failure", D("0.20"))):
        net = rs * mult
        out[name] = {"netPerAcre": q(net, "0.1"), "shareReading": q(net * SHARE, "0.1"), "tenantKeepsShare": q(net * (1 - SHARE), "0.1"),
                     "fixedReading": q(min(fixed, net), "0.1"), "tenantKeepsFixed": q(max(D(0), net - fixed), "0.1"), "fixedAsPercentOfNet": q(fixed / net * 100, "0.1")}
    return {"base": "F22G section 5: use value = 25% of net rations a cultivated acre yields in a normal year, valued at 1 BVU a ration; no source says whether a tenant pays that share of the harvest actually taken, a fixed 144 BVU per acre, or cash",
            "readings": out, "authorized": False}


def build():
    return {"basis": basis(), "examples": examples(), "tenantPaymentReadings": tenant_payment_readings(),
            "steps": ["need = persons x 1 ration x days (F20, F20A 5)", "less store, then purchases = wage income / catalogue price per ration (F18; wages as approved)",
                      "deficit = need - store - purchases, never negative", "planned rations = deficit (x 1.2 where the F20A planning margin is used)",
                      "if tenant: harvest needed = planned rations after the tenant obligation (payment procedure NOT authorized: RF-79)",
                      "cultivated acres = F20A acres_for(harvest needed); held acres = cultivated x 1.5 where the holding includes fallow (undefined for tenancy: RF-72)",
                      "labor: F20A farm() field-days by quarter against workers farming; household obligations 60 days", "year ledger: F20A 5b household_year; unmet food is a shortage, never debt",
                      "insufficient land or labor: unmet rations stay unmet; F20 counters apply per character (distribution among members has no rule: RF-82)"],
            "unchanged": "no yield, consumption, acreage multiplier, wage, price, share, rent or kit value is altered; no tenancy payment, plot entitlement or relief is created"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
