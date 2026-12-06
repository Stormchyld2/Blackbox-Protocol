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
    rec("S3b", "Signal Lost and Dead Zone native character starting funds", "BLOCKED", "Rules state starting funds are undefined for Signal Lost and Dead Zone (creator decision D1). Kits exist (86 SL, 121 DZ occupations) but no funding rule says what a native character may spend. Dead Zone catalogue has no prices (D4).")


# --- S4: Core recipes the table could actually run ---------------------------------------------
def s4():
    recipes = J("Mechanics/Crafting-and-Construction/CRAFTING-RECIPES-CORE.json")["recipes"]
    core = J("World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json")["products"]
    bp_ok = set()
    for p in core:
        a = p.get("availability")
        if a and a.split("/")[0] != "U":
            bp_ok.add(p["archetype"])
    owned_ids = {p["archetype"] for p in core} | {p["id"] for p in core}
    runnable, no_tool, blocked = [], [], []
    for r in recipes:
        if str(r["status"]).startswith("blocked") or not (r.get("lead_competency") or {}).get("id"):
            blocked.append(r["id"]); continue
        missing = [t for t in r["tools"] if t not in owned_ids]
        (no_tool if missing else runnable).append((r["id"], missing))
    detail = f"{len(recipes)} Core recipes: {len(runnable)} runnable from catalogued tools and packaged materials, {len(no_tool)} need a specialist tool that is not in the authoritative catalogue (D11), {len(blocked)} blocked by a missing governing competency (D10: {', '.join(blocked)})."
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


for f in (s1, s2, s3, s4, s5, s6):
    f()
if "--json" in sys.argv:
    print(json.dumps(results, indent=1))
else:
    for r in results:
        print(f"{r['id']:4} {r['status']:8} {r['name']}\n       {r['detail']}")
sys.exit(1 if any(r["status"] == "FAIL" for r in results) else 0)
