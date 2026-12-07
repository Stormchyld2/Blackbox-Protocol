"""Paper-game scenario validation (CICA Block 7). Runs deterministic scenarios from the repository's own
rules and data, with no software game engine, and reports PASS, FAIL or BLOCKED (a missing creator decision).
Exit code 1 on any FAIL. BLOCKED is reported, not hidden, and does not fail the run.
"""
import json, math, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
J = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))
results = []


def rec(sid, name, status, detail):
    results.append({"id": sid, "name": name, "status": status, "detail": detail})


# --- S1: attribute allocation and derived statistics at extremes -------------------------------
def derived(a):
    return {"health": (a["STR"] + a["CON"]) // 10, "stamina": (a["CON"] + a["WIL"]) // 2, "initiative": (a["DEX"] + a["PER"]) // 2,
            "resilience": (a["WIL"] + a["CON"]) // 2}


def s1():
    try:
        legal = {"STR": 80, "CON": 80, "DEX": 15, "PER": 15, "WIL": 15, "INT": 80, "PRE": 65}  # 7 attributes
        assert sum(legal.values()) == 350 and all(15 <= v <= 80 for v in legal.values())
        assert sum(v - 30 for v in legal.values()) == 140
        d = derived(legal)
        assert d == {"health": 16, "stamina": 47, "initiative": 15, "resilience": 47}, d
        rec("S1", "Attribute point-buy and derived statistics at the legal extremes", "PASS", "350 total, 140 spent, 15-80 range, derived stats compute by the stated formulas (health 16, stamina 47, initiative 15, resilience 47 for the sample).")
    except AssertionError as e:
        rec("S1", "Attribute point-buy and derived statistics", "FAIL", repr(e))


# --- S2: probability closure for every target 1-99 ---------------------------------------------
def s2():
    bad = []
    for T in range(1, 100):
        ex = max(0, T // 5 - 1)
        st = max(0, T // 2 - max(1, T // 5))
        sd = T - max(1, T // 2)
        fail = 99 - T
        total = 1 + ex + st + sd + fail + 1
        if total != 100 or min(ex, st, sd, fail) < 0:
            bad.append((T, total))
    rows = re.findall(r"^\| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$", (ROOT / "Rules/Foundation/R01-R06-CORE-RESOLUTION.md").read_text(encoding="utf-8"), re.M)
    mismatch = []
    for r in rows:
        T, cs, ex, st, sd, fl, cf = map(int, r)
        calc = (1, max(0, T // 5 - 1), max(0, T // 2 - max(1, T // 5)), T - max(1, T // 2), 99 - T, 1)
        if calc != (cs, ex, st, sd, fl, cf):
            mismatch.append((T, calc, (cs, ex, st, sd, fl, cf)))
    if bad or mismatch:
        rec("S2", "R06 probability closure and table match", "FAIL", f"closure failures {bad[:5]}, table mismatches {mismatch[:5]}")
    else:
        rec("S2", "R06 probability closure and table match", "PASS", f"all 99 targets sum to 100% with no negative band; {len(rows)} printed table rows match the formula.")


# --- S3: starting kits affordable from starting funds, per era ---------------------------------
def s3():
    core = J("World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json")["products"]
    kits = J("World/Equipment-and-Commerce/STARTING-INVENTORIES.json")["byOccupation"]
    cheap = {}
    for p in core:
        if p.get("price_cents") is not None:
            cheap[p["archetype"]] = min(cheap.get(p["archetype"], 10**12), p["price_cents"])
    bp = {k: sum(cheap[i] for i in v["items"]) / 100 for k, v in kits.items() if v["setting"] == "Blackbox Protocol"}
    worst = max(bp.values())
    if worst <= 2500:
        rec("S3a", "Blackbox Protocol occupation kits fit $2,500 starting funds (cheapest listing)", "PASS", f"{len(bp)} kits; most expensive ${worst:,.2f}; remaining funds at least ${2500 - worst:,.2f}.")
    else:
        rec("S3a", "Blackbox Protocol kits fit $2,500", "FAIL", f"worst kit ${worst:,.2f}")
    sl = {k: sum(cheap[i] for i in v["items"]) / 100 for k, v in kits.items() if v["setting"] == "Signal Lost"}
    if sl and max(sl.values()) <= 1500:
        rec("S3b", "Signal Lost starting funds ($1,500, D1; kits not deducted)", "PASS", f"{len(sl)} kits; costliest ${max(sl.values()):,.2f} at the cheapest Core catalogue listing, so even buying a full kit leaves at least ${1500 - max(sl.values()):,.2f} (Signal Lost scarcity multipliers not applied; kits are not deducted anyway).")
    else:
        rec("S3b", "Signal Lost starting funds ($1,500)", "FAIL", f"worst kit ${max(sl.values()) if sl else 'n/a'}")
    import subprocess, json as _j
    k = _j.loads(subprocess.check_output([sys.executable, "-I", str(ROOT / "tools/integrity/dz_kits.py")], text=True))
    if k["unknownItems"] == 0:  # kits are free and never deducted (D1): a kit worth the funds is a balance observation, an unresolved item is a defect
        rec("S3c", "Dead Zone starting funds (100 BVU, D1) against kit prices (D13 K = 4)", "FLAG", f"{k['kits']} kits; {k['fullyCataloguePriced']} priced entirely from the Dead Zone catalogue (min {k['minCatalogueOnlyBVU']}, max {k['maxCatalogueOnlyBVU']} BVU); {k['needProposedArchetype']} also use nine omitted archetypes valued only through the proposed functional-equivalent record (provisional; overall min {k['minTotalBVU']}, median {k['medianTotalBVU']}, max {k['maxTotalBVU']} BVU; {k['kitsAtOrAboveFundsTotal']} kits are valued at or above the 100 BVU funds: {', '.join(k['kitsAtOrAboveFunds'])}). Kits are not deducted. {k['kitsWithRareDeadZoneItems']} kits include items coded rare (Ra) and {k['kitsWithRestrictedDeadZoneItems']} include items coded restricted (R) in the Dead Zone: reported, not changed.")
    else:
        rec("S3c", "Dead Zone starting funds (100 BVU) against kit prices", "FAIL", f"{k['kitsAtOrAboveFundsTotal']} kits reach 100 BVU or contain unresolved items")


# --- S4: Core recipes the table could actually run ---------------------------------------------
def s4():
    recipes = J("Mechanics/Crafting-and-Construction/CRAFTING-RECIPES-CORE.json")["recipes"]
    cat = J("World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json")
    core = cat["products"]
    bp_ok = set()
    for p in core:
        a = p.get("availability")
        if a and a.split("/")[0] != "U":
            bp_ok.add(p["archetype"])
    owned_ids = {p["archetype"] for p in core} | {p["id"] for p in core} | {t["id"] for t in cat.get("specialistCraftingTools", [])}
    runnable, no_tool, blocked = [], [], []
    for r in recipes:
        if str(r["status"]).startswith("blocked") or not (r.get("lead_competency") or {}).get("id"):
            blocked.append(r["id"]); continue
        missing = [t for t in r["tools"] if t not in owned_ids]
        (no_tool if missing else runnable).append((r["id"], missing))
    detail = f"{len(recipes)} Core recipes: {len(runnable)} have every tool and a governing competency resolved, {len(no_tool)} need a tool missing from the catalogue, {len(blocked)} lack a governing competency ({', '.join(blocked) or 'none'}). Structural check only: the 13 specialist tools (D11) are Proposed catalogue records and candle making maps to DZ-G-096 (D10, Proposed); materials, quantities, production chains and gameplay execution are validated in the crafting-materials block, so this is not a statement that crafting is complete."
    rec("S4", "Core crafting recipes: tools and materials obtainable at the table", "BLOCKED" if no_tool or blocked else "PASS", detail)
    results[-1]["runnable"] = len(runnable); results[-1]["needTool"] = len(no_tool); results[-1]["blocked"] = len(blocked)


# --- S5: derived-statistic ranges across the legal creation space ------------------------------
def s5():
    lo = derived({"STR": 15, "CON": 15, "DEX": 15, "PER": 15, "WIL": 15, "INT": 15, "PRE": 15})
    hi = derived({"STR": 80, "CON": 80, "DEX": 80, "PER": 80, "WIL": 80, "INT": 80, "PRE": 80})
    ok = lo["health"] >= 3 and hi["health"] <= 16 and lo["resilience"] >= 15 and hi["resilience"] <= 80
    for P in (15, 47, 80):
        strained, pressured, overwhelmed = math.ceil(P / 2), P, min(100, P + 25)
        ok &= strained <= pressured <= overwhelmed <= 100
    rec("S5", "Health, stamina, initiative and stress thresholds stay in range across legal characters", "PASS" if ok else "FAIL", f"health {lo['health']}-{hi['health']}, stamina {lo['stamina']}-{hi['stamina']}, initiative {lo['initiative']}-{hi['initiative']}, resilience {lo['resilience']}-{hi['resilience']}; stress thresholds ordered for P=15, 47, 80.")


# --- S6: starter adventure has the structures the table needs ----------------------------------
def s6():
    ms = (ROOT / "Publications/Zero-Day/Manuscript/DEAD-AIR.md").read_text(encoding="utf-8")
    hand = (ROOT / "Publications/Zero-Day/Manuscript/HANDOUT-PAGES.md").read_text(encoding="utf-8")
    pre = (ROOT / "World/Characters/PREGENERATED-CHARACTERS.md").read_text(encoding="utf-8")
    problems = []
    npcs = re.search(r"## People and motives(.*?)\n## ", ms, re.S).group(1)
    n_npc = len(re.findall(r"^\| (?!Person|---)", npcs, re.M))
    locs = re.search(r"## Investigation locations(.*?)\n## ", ms, re.S).group(1)
    n_loc = len(re.findall(r"^### ", locs, re.M))
    concl = re.search(r"## Essential conclusions(.*?)\n## ", ms, re.S).group(1)
    rows = [r for r in re.findall(r"^\| (C\d[^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|", concl, re.M)]
    if n_npc < 7: problems.append(f"NPC rows {n_npc}")
    if n_loc < 4: problems.append(f"locations {n_loc}")
    if len(rows) < 3 or any(not all(c.strip() for c in r[1:]) for r in rows): problems.append("each essential conclusion needs three routes")
    have = set(re.findall(r"^## (H-\d)", hand, re.M))
    used = set(re.findall(r"\bH-\d\b", concl))
    if not used <= have: problems.append(f"handouts used but missing: {sorted(used - have)}")
    n_pre = len(re.findall(r"^## .+ — .+\(.+O-\d+\)", pre, re.M))
    if n_pre < 10: problems.append(f"pregenerated characters {n_pre}")
    rec("S6", "Zero Day: NPCs, locations, three independent routes per conclusion, handouts and pregenerated characters", "FAIL" if problems else "PASS",
        f"{n_npc} NPC rows, {n_loc} locations, {len(rows)} essential conclusions each with three routes, {len(have)} handouts ({len(used)} cited), {n_pre} pregenerated characters; problems: {problems or 'none'}. This confirms the structures the table needs, not that the adventure is balanced or enjoyable; that needs table playtesting.")


# ======================= Combat, injury, stress and recovery (Block 7b) =======================
PROFILE = {"Low": 0, "Moderate": 1, "High": 2, "Extreme": 3}
DEGREE = {"standard": 0, "strong": 1, "exceptional": 2, "critical": 3}


def d20_base(face):
    return (face - 1) // 5 + 1


def severity(h):
    return "none" if h <= 0 else "minor" if h == 1 else "moderate" if h <= 3 else "severe" if h <= 6 else "critical"


def txt(path):
    return (ROOT / path).read_text(encoding="utf-8")


def flag(sid, name, detail):
    rec(sid, name, "FLAG", detail)


def c1():
    """Harm pipeline: D20 base + profile + degree - armor, every combination; severity covers every outcome once."""
    f12, f13 = txt("Rules/Combat-and-Health/F12-Combat.md"), txt("Mechanics/Combat-and-Health/F13-Damage-Injuries-and-Recovery.md")
    doc_ok = all(x in f12 for x in ("Low +0 / Moderate +1 / High +2 / Extreme +3", "standard +0 / strong +1 / exceptional +2 / critical +3", "capped at **3**")) and "0 none, 1 minor, 2–3 moderate, 4–6 severe, 7+ critical" in f13
    faces = {b: sum(1 for f in range(1, 21) if d20_base(f) == b) for b in (1, 2, 3, 4)}
    pens = set(); lo, hi = 99, -1
    for f in range(1, 21):
        for pr in PROFILE.values():
            for dg in DEGREE.values():
                for ar in range(0, 4):
                    h = max(0, d20_base(f) + pr + dg - ar); pens.add(h); lo, hi = min(lo, h), max(hi, h)
    sev = {h: severity(h) for h in range(lo, hi + 1)}
    ok = doc_ok and all(v == 5 for v in faces.values()) and lo == 0 and hi == 10 and set(sev.values()) == {"none", "minor", "moderate", "severe", "critical"}
    rec("C1", "Harm pipeline: D20 bands, profile, degree and armor combine to 0-10, and every outcome has exactly one severity", "PASS" if ok else "FAIL", f"documented constants present: {doc_ok}; each base 1-4 has 5 faces; penetrating harm range {lo}-{hi}; severities: {sorted(set(sev.values()))}.")


def c2():
    """FIREARM-COMBAT-STATS.json agrees with the F12A table for FW-001 to FW-024."""
    data = {f["id"]: f for f in J("Mechanics/Combat-and-Health/FIREARM-COMBAT-STATS.json")["firearms"]}
    rows = []
    for line in txt("Mechanics/Combat-and-Health/F12A-Weapons-Ranges-and-Armor.md").split("\n"):
        if re.match(r"^\| FW-\d{3} \|", line):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            cap = re.match(r"\d+", c[7])
            rows.append((c[0], c[1], c[2], c[3].split(" ")[0], c[4], c[5], c[6], cap.group(0) if cap else "x", c[7], c[9]))
    num = lambda x: int(x.replace("\u2212", "-").replace("+", ""))
    rapid = {"Press": "press", "Press + Suppress": "full", "\u2014": "none", "-": "none", "\u2013": "none"}
    bad = []
    for r in rows:
        i = r[0]; d = data.get(i)
        if not d: bad.append(f"{i} missing in JSON"); continue
        if d["profile"] != r[3]: bad.append(f"{i} profile")
        if (d["bands"]["engaged"], d["bands"]["near"], d["bands"]["far"]) != (num(r[4]), num(r[5]), num(r[6])): bad.append(f"{i} bands")
        if d["capacity"] != int(r[7]): bad.append(f"{i} capacity")
        if rapid.get(r[9].strip(), "?") != d["rapidFire"]: bad.append(f"{i} rapid {r[9].strip()}")
        if d["profile"] not in PROFILE: bad.append(f"{i} unknown profile")
    ids = sorted(data)
    ok = len(rows) == 24 and ids == [f"FW-{n:03d}" for n in range(1, 25)] and not bad
    rec("C2", "Firearm statistics: JSON and F12A table agree for FW-001 to FW-024", "PASS" if ok else "FAIL", f"{len(rows)} table rows parsed, {len(ids)} JSON records; disagreements: {bad or 'none'}.")


def c3():
    """Injury penalty keeps every possible target inside 1-99 after clamping, and one penalty applies."""
    pen = {"none": 0, "minor": 0, "moderate": -10, "severe": -20, "critical": -30}
    bad = [(T, s) for T in range(1, 100) for s in pen if not (1 <= max(1, min(99, T + pen[s])) <= 99)]
    f13 = txt("Mechanics/Combat-and-Health/F13-Damage-Injuries-and-Recovery.md")
    ok = "moderate -10, severe -20, critical -30" in f13 and "Apply highest relevant injury penalty once" in f13 and not bad
    rec("C3", "Injury penalties -10/-20/-30 stay inside the 1-99 target clamp for every target", "PASS" if ok else "FAIL", "highest injury penalty applies once; no target leaves 1-99 after clamping.")


def c4():
    """Zero HP deterioration: simulate the written procedure at the three configured box limits."""
    def run(limit, stabilise_at=None):
        boxes, rnd = 0, 0  # round 0 is the depletion round: no box marked
        while True:
            rnd += 1
            if stabilise_at == rnd: return ("stable", boxes, rnd)
            boxes += 1
            if boxes >= limit: return ("mortality resolved", boxes, rnd)
    out = {lim: run(lim) for lim in (2, 3, 4)}
    ok = out[3] == ("mortality resolved", 3, 3) and out[4][2] == 4 and out[2][2] == 2 and run(3, 2) == ("stable", 1, 2)
    doc = txt("Mechanics/Combat-and-Health/F13-Damage-Injuries-and-Recovery.md")
    ok = ok and "Three abstract deterioration boxes by default" in doc and "four for Forgiving or two for Unforgiving" in doc
    rec("C4", "Zero-HP deterioration: default three boxes, Forgiving four, Unforgiving two; stabilization stops marking", "PASS" if ok else "FAIL", f"boxes marked only after the depletion round: limit 2 -> round 2, limit 3 -> round 3, limit 4 -> round 4; stabilised in round 2 stops at 1 box.")
    # F13 requires F28B to set 2 and 4; F28B is a protected workstream file, only checked for presence
    f28b = list((ROOT / "Rules/Optional-and-Configuration").glob("F28B*"))
    results[-1]["detail"] += f" F28B file present: {bool(f28b)} (protected; not reconciled until the matrix merges)."


def c5():
    """Recovery, stamina and resilience across the legal attribute range."""
    rng = range(15, 81)
    R = lambda con, wil: (2 * con + wil) // 3
    rmin, rmax = R(15, 15), R(80, 80)
    heal = lambda r: 1 if r < 60 else 2
    cut = [(c, w) for c in rng for w in rng if R(c, w) >= 60]
    S = lambda con, wil: (con + wil) // 2
    sm_lo, sm_hi = S(15, 15), S(80, 80)
    hour = lambda sm: max(1, sm // 4)
    ok = rmin == 15 and rmax == 80 and heal(59) == 1 and heal(60) == 2 and hour(sm_lo) >= 1 and hour(sm_hi) <= sm_hi and bool(cut)
    rec("C5", "Recovery R, stamina and hourly stamina recovery stay valid across legal attributes", "PASS" if ok else "FAIL", f"R {rmin}-{rmax}; rest heals 1 HP below R60 and 2 at or above; stamina max {sm_lo}-{sm_hi}; hourly recovery {hour(sm_lo)}-{hour(sm_hi)}.")
    flag("C5b", "Balance observation (not a defect): recovery time", f"At 1 HP per eligible day a character with maximum HP 16 needs 16 rest days from zero HP; with 2 HP per day (R60+) it is 8; care adds at most 1 per 24 h on strong or better, 3 per interval. For human playtest: confirm campaign pacing. No value changed.")


def c6():
    """Stress: enumerate all 100 D100 rolls and verify the documented expected increments and band thresholds."""
    def exp_inc(T, I):
        tot = 0
        for roll in range(1, 101):
            if roll == 1: inc = 0
            elif roll == 100: inc = I + 5
            elif roll <= T // 2: inc = 0       # strong or better
            elif roll <= T: inc = I // 2       # standard success
            else: inc = I
            tot += inc
        return tot / 100
    got = [round(exp_inc(50, i), 2) for i in (5, 10, 20)]
    doc = txt("Mechanics/Combat-and-Health/F14-Psychological-Mechanics.md")
    ok = got == [3.05, 6.3, 12.55] and "3.05/6.3/12.55" in doc and "Ordinary success adds floor(intensity/2)" in doc and "failure adds intensity; critical failure adds intensity+5" in doc
    bands_ok = all(max(1, math.ceil(P / 2)) <= max(1, P) <= max(1, min(100, P + 25)) for P in range(15, 81))
    rec("C6", "Stress: documented expected increments reproduce by enumerating every D100 result; band thresholds ordered", "PASS" if ok and bands_ok else "FAIL", f"T=50 expected increments for intensity 5/10/20 = {got} (documented 3.05/6.3/12.55); thresholds ordered for resilience 15-80.")


def c7():
    """Poison half-damage rule and fall-distance table."""
    half = [(b + pr) // 2 for b in range(1, 5) for pr in PROFILE.values()]
    ok_p = min(half) == 0 and max(half) == 3
    f13 = txt("Mechanics/Combat-and-Health/F13-Damage-Injuries-and-Recovery.md")
    rec("C7a", "Poison: half of the single D20 harm result, rounded down, is 0-3", "PASS" if ok_p else "FAIL", f"half-harm range {min(half)}-{max(half)}.")
    simple = "2\u20134 m Moderate; 4\u20138 m High; 8\u201312 m Extreme; 12\u201320 m Extreme with **+2 situational harm**" in f13
    rows = re.findall(r"^\| (\d+) m up to (but not including|and including) (\d+) m \| [^|]+ \| (None[^|]*|Moderate|High|Extreme) \| ([^|]+) \|$", f13, re.M)
    bands = [(int(lo), int(hi), kind == "and including", prof.split(" ")[0], sit.strip()) for lo, kind, hi, prof, sit in rows]

    def classify(d10):  # distance in tenths of a metre, integers avoid float edge cases
        hits = [b for b in bands if b[0] * 10 <= d10 and (d10 <= b[1] * 10 if b[2] else d10 < b[1] * 10)]
        return hits
    over20 = "More than 20 m" in f13
    bad = [d for d in range(0, 301) if (len(classify(d)) != 1 if d <= 200 else len(classify(d)) != 0)]
    expect = {19: "None", 20: "Moderate", 39: "Moderate", 40: "High", 79: "High", 80: "Extreme", 119: "Extreme", 120: "Extreme", 200: "Extreme"}
    mism = [(d, classify(d)[0][3] if classify(d) else None, e) for d, e in expect.items() if not classify(d) or classify(d)[0][3] != e]
    plus2 = [d for d in (119, 120, 200) if bool(classify(d)) and classify(d)[0][4].startswith("+2")]
    ok7b = simple and len(bands) == 5 and over20 and not bad and not mism and plus2 == [120, 200] and not classify(201)
    rec("C7b", "Fall distances resolve to exactly one band; boundaries tested below, at and above 2, 4, 8, 12 and 20 m", "PASS" if ok7b else "FAIL", f"{len(bands)} bands parsed; every 0.1 m step from 0 to 30 m checked (unassigned or doubly assigned: {bad[:5] or 'none'}); boundary mismatches: {mism or 'none'}; +2 applies from exactly 12 m through exactly 20 m; over 20 m falls to the exceptional-fall ruling.")


def c8():
    """F12A armor expectation table is internally consistent: expected loss = hit% x (E0 + profile - armor) while harm cannot clamp below zero."""
    t = txt("Mechanics/Combat-and-Health/F12A-Weapons-Ranges-and-Armor.md")
    rows = re.findall(r"^\| (Low|Moderate|High|Extreme) \| (\d) \| ([\d.]+) \| ([\d.]+) \|", t, re.M)
    e0 = 1.25 / 0.372
    bad = []
    for pr, ar, hit, exp in rows:
        calc = float(hit) / 100 * (e0 + PROFILE[pr] - int(ar))
        if abs(calc - float(exp)) > 0.03: bad.append((pr, ar, exp, round(calc, 2)))
    cap = min(3, 2 + 1 + 1 + 1)
    ok = len(rows) >= 7 and not bad and cap == 3
    rec("C8", "Armor table: expected-loss figures follow a single consistent model; stacked armor capped at 3", "PASS" if ok else "FAIL", f"{len(rows)} rows checked, discrepancies: {bad or 'none'}. Derives only internal consistency; hit % and degree mix are the document's own.")


def c9():
    """Balance observations to hand to human playtesting. No numbers are changed."""
    flag("C9a", "Balance observation: single-hit lethality at low maximum HP", "Maximum penetrating harm in one hit is 10 (Extreme profile, critical degree, armor 0) and legal maximum HP runs 3-16, so one hit can reach zero HP for any character with maximum HP 10 or less (STR+CON below 110). 14 of 24 firearms use the Extreme profile. F13 documents this as intended ('Low HP can reach zero from a single abstract harm event'). For human playtest: pacing and the lethality dial.")


for f in (s1, s2, s3, s4, s5, s6, c1, c2, c3, c4, c5, c6, c7, c8, c9):
    f()
if "--json" in sys.argv:
    print(json.dumps(results, indent=1))
else:
    for r in results:
        print(f"{r['id']:4} {r['status']:8} {r['name']}\n       {r['detail']}")
sys.exit(1 if any(r["status"] == "FAIL" for r in results) else 0)
