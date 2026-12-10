#!/usr/bin/env python3
"""RF-103 resolution (author decision 2026-12-10): physical mass and nutritional energy are separate quantities.

A ration unit is 2,000 kcal of food energy, never a mass. No universal mass per ration exists and none is derived here.
Every food lot carries two independent records: its ration units (approved conversion, or an explicitly declared value)
and, where the preset counts mass, its own physical mass (catalogue record or an explicitly established mass).
Consumption removes rations from lots in order; each lot's own units fall by the lot's own rations-per-unit, and its mass
follows its own units (loose lots) or stays at gross catalogue mass until empty (packages, carry-capacity rule 7.3 (c)).
Standard counts rations and days of supply only and never needs mass. Exact decimals; nothing is rounded.
"""
import json
import math
import sys
from decimal import Decimal as D

PRESETS_WITH_MASS = ("Advanced", "Simulation")


def lot(lot_id, kind, units, rations_per_unit, mass_oz_per_unit=None):
    """kind: 'package' (sold whole; keeps gross mass until empty), 'loose' (mass follows units) or 'abstract' (entered without a catalogue record)."""
    if kind not in ("package", "loose", "abstract"):
        raise ValueError("kind")
    return {"id": lot_id, "kind": kind, "units": D(str(units)), "rationsPerUnit": D(str(rations_per_unit)),
            "massOzPerUnit": None if mass_oz_per_unit is None else D(str(mass_oz_per_unit))}


def rations(lots):
    return sum((l["units"] * l["rationsPerUnit"] for l in lots), D(0))


def days_of_supply(lots, people):
    return rations(lots) / D(str(people))


def mass_oz(lots, preset):
    """Carried food mass. Standard returns None (items, not pounds). Advanced and Simulation need a mass from the lot's own record;
    a lot with no established mass raises: the GM or player establishes it, nothing is derived from ration units."""
    if preset not in PRESETS_WITH_MASS:
        return None
    total = D(0)
    for l in lots:
        if l["units"] <= 0:
            continue
        if l["massOzPerUnit"] is None:
            raise ValueError(f"lot {l['id']} has no established physical mass; none is derived from ration units")
        whole = D(math.ceil(l["units"])) if l["kind"] == "package" else l["units"]
        total += whole * l["massOzPerUnit"]
    return total


def consume(lots, need_rations):
    """Eat up to need_rations from the lots in list order. Returns (new_lots, supplied, shortage). Never negative, never debt."""
    need = D(str(need_rations))
    out, supplied = [], D(0)
    for l in lots:
        l = dict(l)
        if need > 0 and l["units"] > 0 and l["rationsPerUnit"] > 0:
            avail = l["units"] * l["rationsPerUnit"]
            take = min(need, avail)
            l["units"] = l["units"] - take / l["rationsPerUnit"]
            need -= take
            supplied += take
        out.append(l)
    return out, supplied, need


def validate():
    errs = []
    lots = [lot("cans", "package", 2, "2.0655", 192), lot("flour", "loose", 10, "0.9", 16), lot("mystery", "abstract", 1, 3)]
    if mass_oz(lots, "Standard") is not None:
        errs.append("standard mass")
    try:
        mass_oz(lots, "Advanced")
        errs.append("abstract lot without mass accepted")
    except ValueError:
        pass
    return {"errors": errs}


if __name__ == "__main__":
    json.dump(validate(), sys.stdout)
    print()
