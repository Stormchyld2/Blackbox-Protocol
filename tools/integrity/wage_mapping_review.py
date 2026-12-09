#!/usr/bin/env python3
"""DR-12: review of the F22G Core wage mapping. Reproduces every existing Core daily wage from the F18A income bands and records the source facts for the
competency-level, Signal Lost and working-day questions. Creates no value and changes no formula; inputs come from property_valuation.py and the canonical text.
Usage: python3 -I tools/integrity/wage_mapping_review.py"""
import json, re, sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_HALF_EVEN
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import property_valuation as PV
import agri_model as AM

ROOT = Path(__file__).resolve().parents[2]
F18A = (ROOT / "Mechanics/Equipment-and-Economy/F18A-Lifestyle-and-Income-Calibration.md").read_text()
RULE = {1: "bottom of Entry", 2: "Entry midpoint", 3: "Skilled midpoint", 4: "Experienced midpoint", 5: "Senior midpoint"}
BAND = {1: "Entry", 2: "Entry", 3: "Skilled", 4: "Experienced", 5: "Senior"}


def band_range(name):
    m = re.search(r"\| \*\*" + name + r"\*\* \| \$([\d,]+) – \$([\d,]+) \|", F18A)
    return D(m.group(1).replace(",", "")), D(m.group(2).replace(",", ""))


def table():
    rows = []
    for lvl in range(1, 6):
        lo, hi = band_range(BAND[lvl])
        monthly = PV.INCOME_BAND[lvl]
        expect = lo if RULE[lvl].startswith("bottom") else (lo + hi) / 2
        calc = monthly / PV.WORK_DAYS_MONTH
        mapped = PV.wage("Core", lvl)
        rows.append({"level": lvl, "band": BAND[lvl], "bandRange": f"${lo:,.0f} – ${hi:,.0f}", "rule": RULE[lvl], "monthly": str(monthly),
                     "ruleReproducesMonthly": monthly == expect, "divisor": str(PV.WORK_DAYS_MONTH), "calculatedUnrounded": str(calc.quantize(D("0.0001"))),
                     "mappedWage": str(mapped), "difference": str((mapped - calc).quantize(D("0.0001"))),
                     "roundHalfUp": str(calc.quantize(D("0.01"), ROUND_HALF_UP)), "roundHalfEven": str(calc.quantize(D("0.01"), ROUND_HALF_EVEN)),
                     "onHalfCentBoundary": (calc * 100) % 1 == D("0.5")})
    return rows


def day_basis():
    usable = AM.annual_usable_days()
    monthly_days = PV.WORK_DAYS_MONTH
    annual = monthly_days * 12
    w3 = PV.wage("Core", 3)
    return {"monthlyDivisor": str(monthly_days), "annualFromDivisor": str(annual), "usableDaysUnrounded": str(usable.quantize(D("0.01"))), "usableDaysUsed": str(PV.USABLE_DAYS),
            "usableDaysPerMonth": str((PV.USABLE_DAYS / 12).quantize(D("0.0001"))), "differenceDays": str(PV.USABLE_DAYS - annual),
            "differencePercent": str(((PV.USABLE_DAYS / annual - 1) * 100).quantize(D("0.01"))),
            "level3AnnualAtDivisorDays": str((w3 * annual).quantize(D("1"))), "level3AnnualAtUsableDays": str((w3 * PV.USABLE_DAYS).quantize(D("1"))),
            "level3MonthlyIncome": str(PV.INCOME_BAND[3] * 12),
            "workweekImplied": {"divisor": "five-day week (260 / 12 = 21.67)", "usable": "six working days in seven, 15% lost (F20A assumption)"},
            "constructionHourCostUsesDayCount": False}


def blended_and_rent():
    return {"blendedCore": {str(l): str(PV.blended("Core", l)) for l in range(1, 6)},
            "familyHouseCoreCostRent": PV.rent("Core", "family house")["costRentPerYear"]}


def build():
    t = table()
    return {"table": t, "level1And2ShareBand": BAND[1] == BAND[2], "level2MinusLevel1": str(PV.wage("Core", 2) - PV.wage("Core", 1)),
            "level2OverLevel1Percent": str(((PV.wage("Core", 2) / PV.wage("Core", 1) - 1) * 100).quantize(D("0.1"))),
            "roundingModeInTool": "ROUND_HALF_UP (F22G 9a, approved 2026-12-09; the F18C convention)", "roundingConventionStatedInSource": True, "anyHalfCentBoundary": any(r["onHalfCentBoundary"] for r in t),
            "bothRoundingModesAgree": all(r["roundHalfUp"] == r["roundHalfEven"] for r in t),
            "divisorFromRatio": str((D(260) / 12).quantize(D("0.01"))), "dayBasis": day_basis(), **blended_and_rent(),
            "formulaUnchanged": "daily wage = F18A monthly take-home income / 21.7 working days"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
