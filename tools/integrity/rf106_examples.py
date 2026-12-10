#!/usr/bin/env python3
"""Worked before/after examples for the RF-106 record (computed from the committed data, never typed)."""
import json
import os
import sys
from decimal import Decimal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import settlement_price as S  # noqa: E402

SET = "DZ-SET-001"  # food 115, water 115, materials 85, general 110
SET2 = "DZ-SET-002"  # food 85, water 115, materials 115, general 110


def before(item, settlement, qty, merchant=None):
    """Rule before RF-106: the food factor applied to functional category food (quote mode conditional reference); nothing else."""
    if item["quoteMode"] != "conditional_reference":
        return Decimal(str(merchant)) * qty
    base = Decimal(item["basePoints"]) / 4
    if item["category"] == "food":
        return base * Decimal(S.profiles()[settlement]["food"]) / 100 * qty
    return base * qty


CASES = [
    ("Clean water, 4 US qt", SET, [("DZ-LOCAL-027", 4, None)]),
    ("Edible food (carrots), 3 lb", SET2, [("DZ-LOCAL-018", 3, None)]),
    ("Planting stock (bean seed), 2 oz", SET, [("DZ-LOCAL-007", 2, None)]),
    ("Fishing gear (fishing hooks), 5", SET, [("DZ-LOCAL-054", 5, None)]),
    ("Raw materials (scrap iron), 10 lb", SET, [("DZ-LOCAL-132", 10, None)]),
    ("Finished wooden container (wooden buckets), 2", SET, [("DZ-LOCAL-166", 2, None)]),
    ("GM-quoted lot (fasteners, merchant quotes 3 BVU)", SET, [("DZ-LOCAL-049", 1, 3)]),
    ("GM-quoted legacy product (signal mirror, merchant quotes 4 BVU)", SET, [("SKU-0033", 1, 4)]),
    ("Mixed-class purchase (water 2 qt, carrots 1 lb, scrap iron 3 lb, wooden bucket 1)", SET,
     [("DZ-LOCAL-027", 2, None), ("DZ-LOCAL-018", 1, None), ("DZ-LOCAL-132", 3, None), ("DZ-LOCAL-166", 1, None)]),
]


def examples():
    it = S.items()
    rows = []
    for name, st, ls in CASES:
        lines = [{"item_id": i, "quantity": q, **({"merchant_price": m} if m is not None else {})} for i, q, m in ls]
        after = S.purchase(lines, st)
        b = sum((before(it[i], st, Decimal(str(q)), m) for i, q, m in ls), Decimal(0))
        rows.append({"case": name, "settlement": st, "before": str(S.quarter_round(b)), "afterExact": after["exact"], "afterFinal": after["final"],
                     "factorApplications": sum(l["factorApplications"] for l in after["lines"])})
    rows.append({"case": "Explicit BVU price (EQ-146 veterinary field kit, 5.62 BVU; not a pricing record)", "settlement": SET,
                 "before": str(S.quarter_round("5.62")), "afterExact": "5.62", "afterFinal": str(S.quarter_round(S.line(explicit_bvu="5.62")["exact"])), "factorApplications": 0})
    return rows


if __name__ == "__main__":
    json.dump(examples(), sys.stdout, indent=1)
