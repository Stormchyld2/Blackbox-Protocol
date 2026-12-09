#!/usr/bin/env python3
"""F22G valuation and rental reference procedures (PROPOSED, 2026-12-07), replacing the rejected F22B universal lease formula.

Inputs only from existing or proposed records: F22D hours (era-adjusted, mixed crew), F22C annual upkeep, F22F capacity, F18 market states, F20A yields,
approved Dead Zone labor wages (2/3/5/8/12 BVU per 8-hour day) and, for Core and Signal Lost, the F18A net monthly income bands read as a dollar wage.
Materials are an explicit separate term: until the construction materials block supplies unit values the valuations are LABOR-ONLY LOWER BOUNDS and a
sensitivity row shows a materials share. No dollar is converted to BVU and no BVU to dollars. Parameters marked P are ASSUMPTIONs for approval.
Usage: python3 -I tools/integrity/property_valuation.py
"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import construction_ladder as CL
import construction_crew as CC
import facility_capacity as FC
import agri_model as AM

CONDITION = [D("1.00"), D("0.85"), D("0.65"), D("0.40"), D("0.20")]
MARKET_STATE = {"x0.75": D("0.75"), "x1": D("1"), "x1.25": D("1.25"), "x1.5": D("1.5"), "x2": D("2")}   # approved F18C market states, used as the location/demand factor
# Core / Signal Lost dollar wage per 8-hour day by competency level: F18A net monthly income band (P mapping) / 21.7 working days. Net take-home, employer cost not modelled.
WORK_DAYS_MONTH = D("21.7")
INCOME_BAND = {1: D(2200), 2: D(2600), 3: D(3750), 4: D(5750), 5: D(9000)}   # bottom of Entry, Entry midpoint, Skilled, Experienced, Senior midpoints
SMALL_RESIDENCES = ("shelter hut", "small dwelling", "family house")   # F22C 5: single-household residence, no larger than the family-house mapping
SERVICE_LIFE_YEARS = {"timber frame": 40, "masonry or mortar": 60, "earthen": 30, "concrete": 80}   # P
OWNER_RETURN = D("0.02")      # P, annual return on capital in value terms
MATERIALS_SENSITIVITY = D("0.5")   # materials as a share of labor, SENSITIVITY ONLY, not a valuation
LANDLORD_SHARE = D("0.25")    # P, share of net yield for agricultural land use in Dead Zone
INCOME_CEILING_SHARE = D("0.25")   # P, rent should not exceed this share of annual productive value
USABLE_DAYS = D(266)
PRODUCTIVE_DAYS = USABLE_DAYS * D("0.6")   # RF-86: the 40% household share is charged first, so rent paid in labor draws on 159.6 days
EXAMPLES = {"residential": "family house", "commercial": "kitchen or restaurant", "agricultural": "barn", "industrial": "industrial hall", "small workshop": "workshop"}


def wage(era, level):
    """Wage per 8-hour worker-day. Dead Zone BVU is the approved scale; Core and Signal Lost dollars from the F18A income band."""
    if era == "Dead Zone":
        return CL.WAGES[level]
    return (INCOME_BAND[level] / WORK_DAYS_MONTH).quantize(D("0.01"), ROUND_HALF_UP)   # F22G 9a: cents, halves up (F18C)


def blended(era, level):
    skilled = max(level - 1, 1)
    s = CC.CREW_SHARES
    return (s["lead"] * wage(era, level) + s["skilled"] * wage(era, skilled) + s["labor"] * wage(era, CC.LABOR_LEVEL)).quantize(D("0.01"), ROUND_HALF_UP)


def replacement_labor(era, name):
    r = CL.rows()[name]
    level = CL.LEVEL_NUM[r["requiredLevel"]]
    hours = (D(r["laborHours"]) * CC.ERA_FACTOR[era]).quantize(D("1"))
    return hours, level, (hours / 8 * blended(era, level)).quantize(D("1"))


def land_use_value_dz(acres=1):
    """Dead Zone annual use value of cultivated land: landlord share of net rations at 1 BVU per ration (approved anchor)."""
    mix = {"grain": D("0.6"), "potatoes": D("0.2"), "beans": D("0.2")}
    net = sum(w * D(AM.net_rations_per_acre(k)) for k, w in mix.items())
    return (net * LANDLORD_SHARE * acres).quantize(D("1")), net.quantize(D("1"))


def rent(era, name, condition_index=0, market="x1", materials=D(0), charge_residence_upkeep=False):
    hours, level, labor_value = replacement_labor(era, name)
    cure = CC.FACILITY_CURING[name]
    life = SERVICE_LIFE_YEARS[cure]
    value = (labor_value + materials) * CONDITION[condition_index]
    upkeep = (D(hours) * D("0.10") / 8 * blended(era, level)).quantize(D("1"))  # F22C: 10% of construction labor hours a year, labor only
    if name in SMALL_RESIDENCES and not charge_residence_upkeep:   # charge_residence_upkeep=True reproduces the pre-N-2 figures for audit comparison only
        upkeep = D(0)   # F22C 5, F22B 3, DESIGN-NOTES 8.4: routine upkeep of a single-household residence is met by the household maintenance allowance, never charged in rent (N-2, 2026-12-09)
    capital = value * (D(1) / life + OWNER_RETURN)
    cost_rent = (capital + upkeep) * MARKET_STATE[market]
    return {"hours": str(hours), "replacementLaborOnly": str(labor_value), "valueAfterCondition": str(value.quantize(D("1"))), "serviceLifeYears": life,
            "annualUpkeepF22C": str(upkeep), "costRentPerYear": str(cost_rent.quantize(D("1"))), "costRentPerYearExact": str(cost_rent.quantize(D("0.01"))), "costRentPerMonth": str((cost_rent / 12).quantize(D("1")))}


def productive_value(era, name):
    """Annual productive value of installed workstations: usable days times the wage at competency III. Only workshop-type functions."""
    t = FC.facility_table()[name]["functions"]
    if "workshop" not in t:
        return None
    units = D(t["workshop"]["installedUnits"])
    return (units * USABLE_DAYS * wage(era, 3)).quantize(D("1"))


def example_rows():
    out = {}
    for kind, name in EXAMPLES.items():
        row = {"facility": name}
        for era in ("Core", "Dead Zone"):
            r = rent(era, name)
            pv = productive_value(era, name)
            r["incomeCeilingPerYear"] = None if pv is None else str((pv * INCOME_CEILING_SHARE).quantize(D("1")))
            r["referenceRentPerYear"] = r["costRentPerYear"] if pv is None else str(min(D(r["costRentPerYear"]), D(r["incomeCeilingPerYear"])))
            r["ceilingBinds"] = pv is not None and D(r["incomeCeilingPerYear"]) < D(r["costRentPerYear"])
            m = rent(era, name, materials=D(r["replacementLaborOnly"]) * MATERIALS_SENSITIVITY)
            r["costRentWithMaterialsSensitivityPerYear"] = m["costRentPerYear"]
            r["rentInLevel3WorkerDays"] = str((D(r["referenceRentPerYear"]) / wage(era, 3)).quantize(D("0.1")))
            r["shareOfUsableDays"] = str((D(r["rentInLevel3WorkerDays"]) / USABLE_DAYS).quantize(D("0.01")))   # superseded basis (RF-86): household work takes 40% of the usable days
            r["shareOfProductiveDays"] = str((D(r["rentInLevel3WorkerDays"]) / PRODUCTIVE_DAYS).quantize(D("0.01")))
            r["worn"] = rent(era, name, condition_index=2)["costRentPerYear"]
            r["highDemand"] = rent(era, name, market="x1.5")["costRentPerYear"]
            row[era] = r
        out[kind] = row
    return out


def build():
    land, net = land_use_value_dz()
    return {"wagesPerDay": {era: {str(l): str(wage(era, l)) for l in range(1, 6)} for era in ("Core", "Dead Zone")},
            "blendedWagePerDay": {era: {str(l): str(blended(era, l)) for l in range(1, 6)} for era in ("Core", "Dead Zone")},
            "marketStates": {k: str(v) for k, v in MARKET_STATE.items()}, "serviceLifeYears": SERVICE_LIFE_YEARS, "ownerReturn": str(OWNER_RETURN),
            "landDeadZone": {"netRationsPerAcreMix": str(net), "landlordShare": str(LANDLORD_SHARE), "annualUseValueBVUPerAcre": str(land)},
            "examples": example_rows(), "materialsIncluded": False, "universalLeaseFormula": "none",
            "formula": "reference rent per year = min(cost rent, income ceiling where the facility is productive); cost rent = ((replacement value x condition) x (1/service life + owner return) + annual upkeep) x market state; improvements only; land is a separate term (Core and Signal Lost: recorded land quote, F22G 11; Dead Zone cultivated land: use value, F22G 5 and 10)"}


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
