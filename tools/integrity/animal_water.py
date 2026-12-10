#!/usr/bin/env python3
"""RF-104 (author decision 2026-12-10): the one authoritative animal water reference table.

World/Equipment-and-Commerce/ANIMAL-WATER-REFERENCE.json holds quarts per animal per day. F19A section 6a and F20A both read it.
Daily consumption is separate from transported water: only water actually loaded counts for C3 mass (2.1 lb per US quart).
Fractions are kept exactly (Decimal); nothing here rounds.
"""
import json
import os
import sys
from decimal import Decimal as D

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LB_PER_QUART = D("2.1")
DAYS_YEAR = D(365)
ALIASES = {"draft animal": "draft cattle", "dairy cow": "milking cow"}


def table():
    with open(os.path.join(ROOT, "World/Equipment-and-Commerce/ANIMAL-WATER-REFERENCE.json"), encoding="utf-8") as f:
        return json.load(f)


def quarts_per_day(species):
    sid = ALIASES.get(species, species)
    for r in table()["records"]:
        if r["id"] == sid:
            return D(r["quartsPerDay"])
    raise KeyError(f"no approved animal water reference for {species}")


def daily(species, head=1, conditions=0):
    """Quarts for `head` animals in one day. `conditions` is how many of heat, cold, heavy work apply: the day doubles once if any apply."""
    q = quarts_per_day(species) * D(str(head))
    return q * 2 if conditions else q


def annual(species, head=1):
    """Annual planning quarts at reference conditions, from the same daily value."""
    return quarts_per_day(species) * D(str(head)) * DAYS_YEAR


def carried_mass_lb(quarts_loaded):
    """C3 mass of water actually loaded (container empty mass is counted separately). Consumption alone has no mass."""
    return D(str(quarts_loaded)) * LB_PER_QUART


def day_supply(species, head, carried_quarts, at_source=False):
    """One day: an animal at a suitable source drinks there and takes nothing from carried stock. Returns (quarts_drawn_from_carried, carried_left, short)."""
    need = daily(species, head)
    if at_source:
        return D(0), D(str(carried_quarts)), D(0)
    drawn = min(need, D(str(carried_quarts)))
    return drawn, D(str(carried_quarts)) - drawn, need - drawn


def validate():
    t = table()
    errs = []
    ids = [r["id"] for r in t["records"]]
    if sorted(ids) != sorted(["horse", "draft cattle", "milking cow", "dog", "goat", "sheep", "laying hen"]):
        errs.append("species set")
    want = {"horse": "36", "draft cattle": "44", "milking cow": "100", "dog": "1.5", "goat": "8", "sheep": "6", "laying hen": "0.3"}
    for r in t["records"]:
        if r["quartsPerDay"] != want[r["id"]]:
            errs.append(r["id"] + " value")
    return {"records": len(ids), "errors": errs}


if __name__ == "__main__":
    json.dump(validate(), sys.stdout)
    print()
