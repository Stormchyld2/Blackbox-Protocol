#!/usr/bin/env python3
"""Packaged-food ration units and Dead Zone water-vessel references (author decisions 2026-12-10: C1 Option A, C4).

Ration units = total edible energy (kcal) / 2,000 (F20A 5a). The tables are World/Equipment-and-Commerce/
PACKAGED-FOOD-RATIONS.json and DZ-WATER-VESSELS.json; this module builds, validates and exercises them.
Standard counts items and days of supply; Advanced and Simulation add gross package mass (once) and water mass.
"""
import json
import os
import sys
from decimal import Decimal as D

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KCAL_PER_RATION = D(2000)
OZ_PER_QUART = D("2.1") * 16
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import agri_reconcile as AR  # noqa: E402


def load(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return json.load(f)


def rations(kcal):
    return D(kcal) / KCAL_PER_RATION


def table():
    return load("World/Equipment-and-Commerce/PACKAGED-FOOD-RATIONS.json")


def vessels():
    return {v["id"]: v for v in load("World/Equipment-and-Commerce/DZ-WATER-VESSELS.json")["vessels"]}


def package_rations(archetype, packages=1):
    """Ration units in `packages` whole packages; fractions are kept (no rounding). Archetypes without an approved row raise."""
    row = next((r for r in table()["records"] if r["archetype"] == archetype and r["status"] == "approved"), None)
    if row is None:
        raise ValueError("no approved package-to-ration conversion: no implicit conversion")
    return D(row["rationUnitsPerPackage"]) * D(str(packages))


def days_of_supply(stock_rations, people):
    return D(stock_rations) / D(people)


def deplete(stock_rations, people, days):
    """Daily depletion: each person eats up to one ration unit; a shortage is never negative stock and never debt.
    Returns per-day supplied fraction (per person) and the closing stock."""
    stock = D(stock_rations)
    supplied = []
    for _ in range(days):
        need = D(people)
        eaten = min(need, stock)
        stock -= eaten
        supplied.append(eaten / need)
    return supplied, stock


def mass_oz(gross_oz, packages_remaining_whole):
    """Carried-load mass: a package counts once at gross catalogue mass until it is empty (carry-capacity rule c)."""
    return D(str(gross_oz)) * D(packages_remaining_whole)


def vessel_mass_oz(vessel_id, quarts_held, preset="Advanced"):
    v = vessels()[vessel_id]
    q = D(str(quarts_held))
    if preset == "Standard":
        return None
    if q < 0 or q > D(v["capacityQuarts"]):
        raise ValueError("quarts held outside 0..capacity")
    return D(v["emptyMassOz"]) + q * OZ_PER_QUART


def transfer(source_q, dest_q, dest_capacity, amount):
    """Pour `amount` quarts from source to destination: quantity is conserved; the destination never exceeds capacity."""
    s, d, cap, a = D(str(source_q)), D(str(dest_q)), D(str(dest_capacity)), D(str(amount))
    a = min(a, s, cap - d)
    return s - a, d + a, a


def validate():
    t = table()
    out = {"records": len(t["records"]), "errors": []}
    for r in t["records"]:
        if r["status"] != "approved":
            continue
        calc = D(r["totalKcal"]) / KCAL_PER_RATION
        if D(r["rationUnitsPerPackage"]) != calc:
            out["errors"].append(f"{r['archetype']} ration arithmetic")
    for v in load("World/Equipment-and-Commerce/DZ-WATER-VESSELS.json")["vessels"]:
        full = D(v["emptyMassOz"]) + D(v["capacityQuarts"]) * OZ_PER_QUART
        if D(v["fullMassOz"]) != full or D(v["capacityQuarts"]) != D(v["capacityUsGallons"]) * 4:
            out["errors"].append(f"{v['id']} vessel arithmetic")
    return out


if __name__ == "__main__":
    json.dump(validate(), sys.stdout)
    print()
