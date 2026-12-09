#!/usr/bin/env python3
"""RF-62 and RF-64 wage authority investigation (2026-12-09). READ-ONLY: reproduces the Core wage conversion and the effect of competing interpretations,
and checks that each cited source statement still exists. It changes no wage, table, finding or rule and is not canon.
Usage: python3 -I tools/integrity/wage_authority_review.py
"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import property_valuation as P

# (id, file, exact phrase that must still be present, what it establishes, authority class)
SOURCES = [
    ("S01", "Mechanics/Equipment-and-Economy/F18A-Lifestyle-and-Income-Calibration.md", "**Net** means take-home pay.", "F18A bands are net monthly take-home pay", "approved calibration (playtest pending)"),
    ("S02", "Mechanics/Equipment-and-Economy/F18A-Lifestyle-and-Income-Calibration.md", "Use the row that matches the occupation, experience and place, not the occupation title alone.", "bands attach to occupation, experience and place, not to competency levels", "approved calibration"),
    ("S03", "Mechanics/Equipment-and-Economy/F18A-Lifestyle-and-Income-Calibration.md", "Apprentice, trainee, junior staff, part-time or gig work", "the Entry band includes part-time and gig work", "approved calibration"),
    ("S04", "Mechanics/Equipment-and-Economy/F18A-Lifestyle-and-Income-Calibration.md", "There is no automatic grant and no fixed lifestyle cost.", "F18A section 4: Signal Lost has no income ladder; prices use F18C states in dollars", "approved calibration"),
    ("S05", "Mechanics/Equipment-and-Economy/F18A-Lifestyle-and-Income-Calibration.md", "Multiply the lifestyle costs and the income ladder by one local factor the GM sets once for the campaign.", "one campaign-wide local factor adjusts the income ladder", "approved calibration"),
    ("S06", "Rules/World-Systems/F18-Economics-and-Trade.md", "Blackbox Protocol and Signal Lost labor stays in dollars.", "Core and Signal Lost labor is valued in dollars; Dead Zone labor uses the BVU baselines", "approved (2026-12-06/07)"),
    ("S07", "Rules/World-Systems/F18-Economics-and-Trade.md", "2, 3, 5, 8 and 12", "Dead Zone BVU per labor day by competency level I to V", "approved (2026-12-06/07)"),
    ("S08", "Rules/World-Systems/F18C-Signal-Lost-Market-Procedure.md", "Prices, funds, wages and purchases stay in dollars (cents) as in F18.", "F18C scope: Signal Lost wages stay in dollars; no wage values given", "approved"),
    ("S09", "Rules/World-Systems/F18C-Signal-Lost-Market-Procedure.md", "then round once at the end to whole cents, halves up", "F18C rounding convention: whole cents, halves up", "approved"),
    ("S10", "Development/DESIGN-NOTES.md", "Labor as value:* employment and labor exchange use the F18 employment record. The book gives example local rates as illustrations only.", "7.2: labor value comes from the F18 employment record; example rates are illustrations only", "approved 2026-11-25"),
    ("S11", "Development/DESIGN-NOTES.md", "no automatic new $2,500 grant", "7.2: Signal Lost and Dead Zone have no automatic replacement funds", "approved 2026-11-25"),
    ("S12", "Development/DESIGN-NOTES.md", "government, emergency services and utilities degrade as workers go unpaid (Signal Lost eligible)", "unpaid workers are an expected Signal Lost condition; no rate or probability is stated", "approved stage description"),
    ("S13", "Rules/World-Systems/F23A-Followers-Allies-and-Hirelings.md", "relative to the hirer's own daily earning", "hireling pay is a ratio to the hirer's own earning, not a wage table", "approved"),
    ("S14", "Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md", "daily wage = F18A net monthly take-home income ÷ 21.7 working days", "the Core and Signal Lost reference wage formula", "DR-12 Option B, provisional (2026-12-09)"),
    ("S15", "Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md", "No canonical rule authorizes converting an occupational band into the wage of a competency level I to V", "the finding itself (RF-62)", "audit finding"),
    ("S16", "Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md", "No source sets Signal Lost wages independently of Core", "the finding itself (RF-64)", "audit finding"),
    ("S17", "Rules/World-Systems/F22B-Property-Acquisition-and-Operating-Costs.md", "construction labor hours at the occupation wage", "F22B purchase cost uses an occupation wage without defining it for Core or Signal Lost", "proposed (P)"),
    ("S18", "Rules/World-Systems/F22C-Property-Maintenance-and-Deterioration.md", "Core and Signal Lost cost in dollars at F18 quotes", "maintenance costs stay in dollars; nothing converts between systems", "proposed (P)"),
]


def source_checks():
    out = []
    for i, f, phrase, what, cls in SOURCES:
        t = (ROOT / f).read_text(encoding="utf-8")
        out.append({"id": i, "file": f, "present": phrase in t, "establishes": what, "authority": cls})
    return out


def wages(income, divisor):
    return {k: (D(v) / D(divisor)).quantize(D("0.01"), ROUND_HALF_UP) for k, v in income.items()}


CURRENT = dict(P.INCOME_BAND)
ONE_BAND_PER_LEVEL = {1: D(2600), 2: D(3750), 3: D(5750), 4: D(9000), 5: D(11000)}   # five bands: Entry, Skilled, Experienced, Senior midpoints and the Top floor
BAND_FLOORS = {1: D(2200), 2: D(3000), 3: D(4500), 4: D(7000), 5: D(11000)}


def house(era, income, divisor, premium=D(1)):
    """Labor-only replacement value of the F22D family house under an alternative wage reading; the module state is restored afterwards."""
    old = (P.INCOME_BAND, P.WORK_DAYS_MONTH)
    try:
        P.INCOME_BAND = {k: v * premium for k, v in income.items()}
        P.WORK_DAYS_MONTH = D(divisor)
        hours, level, cost = P.replacement_labor(era, "family house")
        return {"hours": str(hours), "level": level, "blendedDailyWage": str(P.blended(era, level)), "replacementLaborOnly": str(cost)}
    finally:
        P.INCOME_BAND, P.WORK_DAYS_MONTH = old


def pct(a, b):
    return str(((D(a) - D(b)) / D(b) * 100).quantize(D("0.1")))


def build():
    base = house("Core", CURRENT, "21.7")
    sl = house("Signal Lost", CURRENT, "21.7")
    variants = {}
    for key, inc, div, prem in (("A_current_DR12", CURRENT, "21.7", D(1)), ("C_divisor_266_over_12", CURRENT, D(266) / 12, D(1)), ("C2_divisor_260_over_12", CURRENT, D(260) / 12, D(1)),
                                ("B_one_band_per_level", ONE_BAND_PER_LEVEL, "21.7", D(1)), ("B2_band_floors", BAND_FLOORS, "21.7", D(1)), ("E_employer_cost_plus_10pct_illustrative", CURRENT, "21.7", D("1.10"))):
        w = wages(inc, div) if prem == 1 else wages({k: v * prem for k, v in inc.items()}, div)
        h = house("Core", inc, div, prem)
        variants[key] = {"wages": {str(k): str(v) for k, v in w.items()}, "familyHouseCoreLaborOnly": h["replacementLaborOnly"], "changeAgainstCurrent": pct(h["replacementLaborOnly"], base["replacementLaborOnly"])}
    # Signal Lost: wage scaled by the approved F18C market-state factor would keep purchasing power constant against a price scaled by the same factor
    sl_states = {}
    for st, f in P.MARKET_STATE.items():
        w1 = (CURRENT[1] / D("21.7") * f).quantize(D("0.01"))
        sl_states[st] = {"level1DailyWageIfScaled": str(w1), "priceFactorOnGoods": str(f), "wageToPriceRatioUnscaled": str((D(1) / f).quantize(D("0.001"))), "wageToPriceRatioScaled": "1.000"}
    ratio = {"DZ": {str(k): str((D(v) / D(2)).quantize(D("0.01"))) for k, v in P.CL.WAGES.items()}, "Core": {str(k): str((v / (CURRENT[1] / D("21.7")).quantize(D("0.01"))).quantize(D("0.01"))) for k, v in wages(CURRENT, "21.7").items()}}
    lifestyle = {"level1MonthlyNet": "2200", "Poverty": "1400", "Modest": "2600", "level1AgainstModest": pct(2200, 2600)}
    days = {"divisor21_7_annual": str((D("21.7") * 12).quantize(D("0.1"))), "usableDaysF20A": "266", "usableDaysUnrounded": str((D(365) * 6 / 7 * D("0.85")).quantize(D("0.01"))), "usablePerMonth": str((D(266) / 12).quantize(D("0.0001"))),
            "differenceDays": str((D(266) - D("21.7") * 12).quantize(D("0.1"))), "differencePercent": str(((D(266) - D("21.7") * 12) / (D("21.7") * 12) * 100).quantize(D("0.01"))),
            "level3AnnualOn260_4": str((CURRENT[3] * 12).quantize(D("1"))), "level3AnnualOn266": str((wages(CURRENT, "21.7")[3] * 266).quantize(D("1"))),
            "whereEachIsUsed": {"21.7": "Core and Signal Lost reference wage (F22G 3, DR-12)", "266": "F20A usable agricultural days; F22G productive-value ceiling; Dead Zone only otherwise (RF-86 shared budget 159.6)"}}
    rounding = {"cents": "tool: half to even; F18C: halves up", "bothModesAgree": all(((CURRENT[k] / D("21.7")).quantize(D("0.01"), ROUND_HALF_UP)) == (CURRENT[k] / D("21.7")).quantize(D("0.01")) for k in CURRENT)}
    return {"sources": source_checks(), "currentTable": {str(k): str(v) for k, v in wages(CURRENT, "21.7").items()}, "familyHouse": {"Core": base, "SignalLost": sl}, "variants": variants, "days": days,
            "structureRatios": ratio, "lifestyle": lifestyle, "signalLostScaling": sl_states, "rounding": rounding, "unchanged": "no wage, band, divisor, table, finding status or rule was changed; this is an investigation"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
