#!/usr/bin/env python3
"""Advanced/Simulation carried-water mass (author decision 2026-12-10, RF-103 C3).

2.1 lb per US quart (33.6 oz), a simplified gameplay mass. One quart = one F20 water ration unit.
Filled container = listed empty mass + quarts actually held x 33.6 oz, never above stated capacity.
A record sold filled counts at its gross mass (no water added). Standard counts items, not pounds.
"""
from decimal import Decimal

OZ_PER_QUART = Decimal("2.1") * 16


def filled_container_oz(empty_oz, quarts_held, capacity_quarts=None, preset="Advanced"):
    if preset == "Standard":
        return None  # items, not pounds
    q = Decimal(str(quarts_held))
    if q < 0 or (capacity_quarts is not None and q > Decimal(str(capacity_quarts))):
        raise ValueError("quarts held outside 0..capacity")
    return Decimal(str(empty_oz)) + q * OZ_PER_QUART


def sold_filled_oz(gross_oz):
    return Decimal(str(gross_oz))  # counted once at gross mass; no water mass added


if __name__ == "__main__":
    print(filled_container_oz(6, 1, 1), filled_container_oz(16, 20, 20))
