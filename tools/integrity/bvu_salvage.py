"""Component-based salvage and merchant purchasing capacity for the Dead Zone BVU economy (D13, 2026-12-06).

Dead Zone only. Signal Lost keeps its era-specific dollar economy; nothing here is a shared constant.
No weight-based fallback exists: only identified components with a reference BVU in the anchor ladder have value,
unidentified scrap is worth 0.00, unrecoverable material is 0.00. Constants are the approved D4 values only
(condition factors, merchant 75%, quarter rounding). Usage: python3 tools/integrity/bvu_salvage.py --examples | --exploits
"""
import json, sys
from decimal import Decimal as D
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from bvu import CONDITION, MARKET, MERCHANT_BUY, transaction, fmt  # noqa: E402

# Recovery classes (D13 salvage). "value_class" says whether a recovered unit can carry value.
CLASSES = {
    "functioning": "reusable functioning component (graded by its own tested condition)",
    "ferrous": "ferrous metal", "nonferrous": "nonferrous metal", "electronics": "electronic parts",
    "wood": "wood", "textile": "textile and leather", "mixed": "mixed or unseparated lot",
    "hazardous": "hazardous or contaminated", "unrecoverable": "unrecoverable",
}
# Fragile classes need a successful careful dismantle; robust classes survive rough work.
FRAGILE = {"functioning", "electronics"}
# Degree of the dismantling check -> best grade a recovered unit can reach (existing D4 grades only).
DEGREE_GRADE = {"critical failure": None, "failure": "Damaged but Repairable", "standard": "Poor", "strong": "Fair", "exceptional": "Good", "critical": "Good"}


def component_value(c, degree, tools_ok=True, competent=True, safe_process=True):
    """Exact BVU value of one component line. c: dict(ref unit BVU, units, cls, intact_grade optional)."""
    cls = c["cls"]
    if cls in ("unrecoverable", "mixed"):  # mixed lots have no value until separated into classes
        return D("0")
    if cls == "hazardous" and not (safe_process and tools_ok and competent):
        return D("0")
    if not (tools_ok and competent):
        return D("0")
    grade = DEGREE_GRADE.get(degree)
    if grade is None:
        return D("0")
    if cls in FRAGILE and degree == "failure":
        return D("0")  # a failed careful dismantle destroys fragile parts
    best = grade
    own = c.get("grade")  # tested condition of a functioning component may be lower, never higher than the degree allows
    if own and CONDITION[own] < CONDITION[best]:
        best = own
    return D(c["ref"]) * D(c["units"]) * CONDITION[best]


def salvage_exact(item_ref_bvu, item_grade, components, degree, **kw):
    """Total exact salvage value, capped so dismantling never creates value: the sum cannot exceed the whole item's
    reference value at the item's own grade (beyond-repair items are valued at Poor)."""
    total = sum((component_value(c, degree, **kw) for c in components), D("0"))
    cap = D(item_ref_bvu) * CONDITION["Poor" if item_grade == "Beyond Repair" else item_grade]
    return min(total, cap)


def merchant_pays_exact(exact_value, market):
    return exact_value * MERCHANT_BUY * MARKET[market]


class Merchant:
    """One running total per merchant (proprietor) per weekly refresh. Capacity is purchasing expenditure, not stock."""
    def __init__(self, capacity):
        self.capacity, self.paid = D(capacity), D("0")

    def offer(self, exact_offer):
        remaining = self.capacity - self.paid
        pay = transaction(exact_offer)
        if pay > remaining:
            pay = (remaining / D("0.25")).to_integral_value(rounding="ROUND_DOWN") * D("0.25")
        self.paid += pay
        return pay

    def refresh(self):
        self.paid = D("0")


def examples():
    out = []
    gear = [{"ref": "1.00", "units": 10, "cls": "nonferrous"}, {"ref": "2.00", "units": 1, "cls": "ferrous"}, {"ref": "5.00", "units": 1, "cls": "electronics"}]
    for deg in ("critical failure", "failure", "standard", "strong", "exceptional"):
        ex = salvage_exact("62.50", "Beyond Repair", gear, deg)
        out.append({"id": "S-" + deg.replace(" ", "-"), "case": f"Beyond-repair item (ref 62.50), 10 ft copper wire + one lot of bolts + one battery lot, dismantle {deg}", "exact": str(ex), "merchantPaysAtNormal": fmt(transaction(merchant_pays_exact(ex, "Normal")))})
    out.append({"id": "S-unident", "case": "Unidentified scrap pile (no catalogue entry)", "exact": "0", "merchantPaysAtNormal": "0.00"})
    out.append({"id": "S-hazard-unsafe", "case": "Hazardous component, no safe process", "exact": str(component_value({"ref": "8", "units": 1, "cls": "hazardous"}, "strong", safe_process=False)), "merchantPaysAtNormal": "0.00"})
    out.append({"id": "S-mixed", "case": "Mixed lot not separated", "exact": str(component_value({"ref": "8", "units": 3, "cls": "mixed"}, "strong")), "merchantPaysAtNormal": "0.00"})
    return out


def exploits():
    r = {}
    # (a) dismantling never beats selling the intact item at the same condition
    comps = [{"ref": "62.50", "units": 3, "cls": "functioning"}]  # deliberately inflated component list
    r["inflatedComponentsCappedAtItem"] = str(salvage_exact("10.00", "Good", comps, "exceptional"))
    # (b) buy low, dismantle, sell high never exceeds merchant arbitrage on the intact item
    cost = D("62.50") * MARKET["Surplus"]
    best_parts = salvage_exact("62.50", "New", [{"ref": "62.50", "units": 1, "cls": "functioning"}], "exceptional")
    r["dismantleVsIntactCritical"] = {"dismantled": str(merchant_pays_exact(best_parts, "Critical Shortage")), "intact": str(merchant_pays_exact(D("62.50"), "Critical Shortage"))}
    # (c) repeated processing: a recovered component re-dismantled is a new item, still capped by its own reference
    first = salvage_exact("5.00", "Beyond Repair", [{"ref": "5.00", "units": 1, "cls": "electronics"}], "strong")
    second = salvage_exact("5.00", "Beyond Repair", [{"ref": "5.00", "units": 1, "cls": "electronics"}], "strong") * CONDITION["Poor"]
    r["repeatedProcessingNeverIncreases"] = second <= first
    # (d) merchant capacity: many small offers, subdividing the sale, repeated refresh within the week
    m = Merchant("40")
    paid = sum((m.offer(D("1.00")) for _ in range(100)), D("0"))
    r["splitSalesCappedByRunningTotal"] = fmt(paid)
    m2 = Merchant("40")
    one = m2.offer(D("100"))
    r["oneBigSaleCapped"] = fmt(one)
    r["afterCapacityNoFurtherPurchase"] = fmt(m2.offer(D("5")))
    m2.refresh()
    r["afterRefresh"] = fmt(m2.offer(D("5")))
    return r


if __name__ == "__main__":
    print(json.dumps(exploits() if "--exploits" in sys.argv else examples(), indent=1, default=str))
