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

# Recovery classes (D13 salvage). Fragile classes can be damaged or destroyed by extraction; robust classes cannot be damaged.
CLASSES = {
    "functioning": "reusable functioning component (kept at its verified actual condition when recovered undamaged)",
    "ferrous": "ferrous metal", "nonferrous": "nonferrous metal", "electronics": "electronic parts",
    "wood": "wood", "textile": "textile and leather", "mixed": "mixed or unseparated lot",
    "hazardous": "hazardous or contaminated", "unrecoverable": "unrecoverable",
}
FRAGILE = {"functioning", "electronics"}
GRADES = ["New", "Good", "Fair", "Poor", "Damaged but Repairable"]  # the existing D4 condition scale, best to worst
UNVERIFIED = "Poor"  # a recovered line whose record states no verified condition is valued at Poor
# Degree of the dismantling check -> (extraction succeeds, share of the units recovered, damage to fragile lines).
# Damage: "destroyed" = lost; "one step" = condition falls one grade step on the D4 scale (below Damaged = destroyed); None = none.
DEGREE = {
    "critical failure": {"success": False, "share": D("0"), "fragile": "destroyed"},
    "failure": {"success": False, "share": D("0.5"), "fragile": "destroyed"},
    "standard": {"success": True, "share": D("1"), "fragile": "one step"},
    "strong": {"success": True, "share": D("1"), "fragile": None},
    "exceptional": {"success": True, "share": D("1"), "fragile": None},
    "critical": {"success": True, "share": D("1"), "fragile": None},
}


def step_down(grade):
    i = GRADES.index(grade)
    return GRADES[i + 1] if i + 1 < len(GRADES) else None


def recovered(c, degree, tools_ok=True, competent=True, safe_process=True):
    """Recovered units (integer) and final grade of one recorded content line, or (0, None). c: dict(ref unit BVU, units, cls,
    grade = verified actual condition, optional). The check cannot add lines or units; it only decides what of the record survives."""
    cls = c["cls"]
    if cls in ("unrecoverable", "mixed"):
        return 0, None
    if not (tools_ok and competent):
        return 0, None
    if cls == "hazardous" and not safe_process:
        return 0, None
    d = DEGREE[degree]
    grade = c.get("grade") or UNVERIFIED
    if cls in FRAGILE:
        if d["fragile"] == "destroyed":
            return 0, None
        units = int(D(c["units"]) * d["share"])
        if d["fragile"] == "one step":
            grade = step_down(grade)
            if grade is None:
                return 0, None
        return units, grade
    return int(D(c["units"]) * d["share"]), grade


def component_value(c, degree, **kw):
    """Exact BVU value of one content line after the check."""
    units, grade = recovered(c, degree, **kw)
    return D("0") if units == 0 or grade is None else D(c["ref"]) * D(units) * CONDITION[grade]


class Item:
    """An item with its recorded recoverable contents. One dismantling per item: contents not recovered are lost."""
    def __init__(self, ref_bvu, contents):
        self.ref, self.contents, self.dismantled = D(ref_bvu), contents, False

    def dismantle(self, degree, **kw):
        if self.dismantled:
            raise ValueError("already dismantled: no second recovery from the same item")
        self.dismantled = True
        return salvage_exact(self.ref, self.contents, degree, **kw)


def salvage_exact(item_ref_bvu, components, degree, **kw):
    """Total exact salvage value. Lines come only from the item's record. Cap: the total never exceeds the whole item's reference
    BVU at New condition (the best intact sale), so dismantling cannot create value, while functioning components of damaged or
    unusable equipment are still recovered at their own verified condition."""
    total = sum((component_value(c, degree, **kw) for c in components), D("0"))
    return min(total, D(item_ref_bvu))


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
    gear = [{"ref": "1.00", "units": 10, "cls": "nonferrous", "grade": "Fair"}, {"ref": "2.00", "units": 1, "cls": "ferrous"},
            {"ref": "5.00", "units": 1, "cls": "electronics", "grade": "Good"}]
    for deg in ("critical failure", "failure", "standard", "strong", "exceptional"):
        ex = salvage_exact("62.50", gear, deg)
        out.append({"id": "S-" + deg.replace(" ", "-"), "case": f"Item (ref 62.50): 10 ft copper wire (Fair), one lot of bolts (no verified condition), one battery lot (Good), dismantle {deg}", "exact": str(ex), "merchantPaysAtNormal": fmt(transaction(merchant_pays_exact(ex, "Normal")))})
    keep = salvage_exact("30.00", [{"ref": "20.00", "units": 1, "cls": "functioning", "grade": "New"}], "strong")
    out.append({"id": "S-keeps-condition", "case": "Beyond-repair item (ref 30.00) holding one New functioning component (ref 20.00), strong success: component keeps New", "exact": str(keep), "merchantPaysAtNormal": fmt(transaction(merchant_pays_exact(keep, "Normal")))})
    out.append({"id": "S-unident", "case": "Unidentified scrap pile (no catalogue entry)", "exact": "0", "merchantPaysAtNormal": "0.00"})
    out.append({"id": "S-hazard-unsafe", "case": "Hazardous component, no safe process", "exact": str(component_value({"ref": "8", "units": 1, "cls": "hazardous"}, "strong", safe_process=False)), "merchantPaysAtNormal": "0.00"})
    out.append({"id": "S-mixed", "case": "Mixed lot not separated", "exact": str(component_value({"ref": "8", "units": 3, "cls": "mixed"}, "strong")), "merchantPaysAtNormal": "0.00"})
    return out


def exploits():
    r = {}
    # (a) inflated component lists never exceed the item's reference value at New
    comps = [{"ref": "62.50", "units": 3, "cls": "functioning", "grade": "New"}]
    r["inflatedComponentsCappedAtItem"] = str(salvage_exact("10.00", comps, "exceptional"))
    # (b) dismantling then selling never beats selling the intact item at the same market
    best = salvage_exact("62.50", [{"ref": "62.50", "units": 1, "cls": "functioning", "grade": "New"}], "exceptional")
    r["dismantleVsIntactCritical"] = {"dismantled": str(merchant_pays_exact(best, "Critical Shortage")), "intact": str(merchant_pays_exact(D("62.50"), "Critical Shortage"))}
    # (c) one dismantling per item: a second attempt on the same record is refused
    it = Item("5.00", [{"ref": "5.00", "units": 1, "cls": "electronics", "grade": "Good"}])
    it.dismantle("strong")
    try:
        it.dismantle("strong")
        r["secondDismantleRefused"] = False
    except ValueError:
        r["secondDismantleRefused"] = True
    # (d) a legitimate recovery from a beyond-repair item is not suppressed
    r["functioningComponentFromWreck"] = str(salvage_exact("30.00", [{"ref": "20.00", "units": 1, "cls": "functioning", "grade": "New"}], "strong"))
    # (e) merchant capacity: many small offers, subdividing the sale, repeated refresh within the week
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
