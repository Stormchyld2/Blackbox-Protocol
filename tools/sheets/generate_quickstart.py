"""Generate the Quick Start five-page character sheets (blank + pregenerated).

Structure: Resources/Character-Sheets/FIVE-PAGE-SHEET-STRUCTURE.md (creator-recovered 2026-12-06).
Mechanical fields and notes are taken from the existing generator (tools/sheets/generate.py), Section 3-5/7 canon,
F18/F18A (Core economy), F12A and the pregenerated character document. Nothing new is invented here.
Usage: python3 tools/sheets/generate_quickstart.py OUTDIR
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = pathlib.Path(sys.argv[1])
SIX = ["Dana Reyes", "Marcus Oyelaran", "Elena Vasquez", "Tomas Whitfield", "Priya Nair", "Samuel Okafor"]

SKILLS = [("Athletics", "STR"), ("Endurance", "CON"), ("Close Combat", "DEX"), ("Firearms", "DEX"), ("Archery", "DEX"),
    ("Stealth", "DEX"), ("Vehicle Operation", "DEX"), ("Search", "PER"), ("Surveillance", "PER"), ("Forensics", "INT"),
    ("Research", "INT"), ("Streetwise", "PER"), ("Electronics", "INT"), ("Mechanics", "INT"), ("Computing", "INT"),
    ("Science", "INT"), ("Communications", "INT"), ("Medicine", "INT"), ("Crafting", "DEX"), ("Construction", "INT"),
    ("Agriculture", "INT"), ("Animal Husbandry", "INT"), ("Survival", "CON"), ("Navigation", "PER"), ("Scavenging", "PER"),
    ("Resource Management", "INT"), ("Persuasion", "PRE"), ("Intimidation", "PRE"), ("Leadership", "PRE"), ("Deception", "PRE")]
ATTRS = [("STR", "Strength"), ("CON", "Constitution"), ("DEX", "Dexterity"), ("INT", "Intelligence"),
         ("PER", "Perception"), ("WIL", "Willpower"), ("PRE", "Presence")]

CSS = """
* { box-sizing: border-box; }
body { color: #000; background: #fff; font-family: Arial, Helvetica, sans-serif; font-size: 9.5px; line-height: 1.25; margin: 0; }
@page { size: letter; margin: 0; }
.page { width: 8.5in; height: 11in; padding: 0.35in 0.4in; display: flex; flex-direction: column; gap: 7px; page-break-after: always; break-after: page; overflow: hidden; }
header.mast { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.5px solid #000; padding-bottom: 3px; }
.mast h1 { font-size: 17px; letter-spacing: .12em; text-transform: uppercase; margin: 0; }
.mast .sub { font-size: 9px; letter-spacing: .08em; text-transform: uppercase; }
h2 { font-size: 10px; letter-spacing: .1em; text-transform: uppercase; margin: 0 0 2px; border: 1.5px solid #000; border-left-width: 8px; padding: 1px 5px; }
.grid { display: grid; gap: 7px; } .g2 { grid-template-columns: 1fr 1fr; } .g3 { grid-template-columns: repeat(3, 1fr); } .g4 { grid-template-columns: repeat(4, 1fr); }
.g5 { grid-template-columns: repeat(5, 1fr); } .g7 { grid-template-columns: repeat(7, 1fr); gap: 4px; } .span2 { grid-column: span 2; }
.field { border-bottom: 1px solid #000; min-height: 24px; display: flex; flex-direction: column; }
.field label, .lbl { font-size: 7.5px; text-transform: uppercase; letter-spacing: .06em; font-weight: bold; }
.field .v { font-size: 11px; font-weight: bold; padding-top: 1px; }
.attr { border: 1.5px solid #000; text-align: center; padding: 2px; }
.attr b { font-size: 12px; } .attr span { font-size: 7px; display: block; text-transform: uppercase; }
.attr .u { font-size: 14px; font-weight: bold; min-height: 17px; }
.attr .box { display: grid; grid-template-columns: 1fr 1fr; border-top: 1px solid #000; font-size: 7px; }
.attr .box div { height: 20px; text-align: left; padding: 1px 2px; } .attr .box div + div { border-left: 1px solid #000; }
table { width: 100%; border-collapse: collapse; }
th { font-size: 7.5px; text-transform: uppercase; text-align: left; border-bottom: 1.5px solid #000; padding: 1px 3px; white-space: nowrap; }
td { border-bottom: 1px solid #888; height: 17px; padding: 0 3px; font-size: 9.5px; }
td.k { font-weight: bold; white-space: nowrap; } td.m { text-align: center; font-size: 8px; } td.n { text-align: center; font-weight: bold; }
.note { font-size: 7.5px; margin: 1px 0 0; }
.formula { font-size: 7.5px; }
.track { display: grid; grid-template-columns: repeat(20, 1fr); border: 1px solid #000; }
.track div { height: 17px; border-right: 1px solid #888; font-size: 7px; padding: 1px; } .track div:last-child { border-right: 0; }
.bands { display: grid; grid-template-columns: repeat(4, 1fr); border: 1px solid #000; }
.bands div { padding: 2px 3px; border-right: 1px solid #888; min-height: 30px; font-size: 7.5px; } .bands div:last-child { border-right: 0; }
.bands b { display: block; font-size: 8px; text-transform: uppercase; }
.lines div { border-bottom: 1px solid #888; height: 18px; }
.ref { border: 1px solid #000; padding: 3px 5px; }
.ref td, .ref th { height: auto; font-size: 8px; }
.box4 { letter-spacing: 3px; font-size: 12px; }
footer { margin-top: auto; display: flex; justify-content: space-between; font-size: 7px; border-top: 1px solid #000; padding-top: 2px; }
.pre { font-size: 9.5px; }
.pre p { margin: 2px 0; }
"""


def field(label, value="", cls=""):
    v = f'<span class="v">{value}</span>' if value else ""
    return f'<div class="field {cls}"><label>{label}</label>{v}</div>'


def trs(rows, ncols, cells=None):
    out = ""
    for i in range(rows):
        c = (cells[i] if cells and i < len(cells) else [])
        c = list(c) + [""] * (ncols - len(c))
        out += "<tr>" + "".join(f"<td>{x}</td>" for x in c[:ncols]) + "</tr>"
    return out


def table(headers, rows, cells=None):
    th = "".join(f"<th>{h}</th>" for h in headers)
    return f'<table><thead><tr>{th}</tr></thead><tbody>{trs(rows, len(headers), cells)}</tbody></table>'


def lines(n, texts=None):
    texts = texts or []
    return '<div class="lines">' + "".join(f"<div>{texts[i] if i < len(texts) else ''}</div>" for i in range(n)) + "</div>"


def footer(page, who):
    return (f'<footer><span>Blackbox Protocol Quick Start · {who} · fields from canonical rules; numbers provisional until playtested</span>'
            f'<span>Page {page} of 5</span></footer>')


# ----- data -----
def load_pregens():
    txt = (ROOT / "World/Characters/PREGENERATED-CHARACTERS.md").read_text()
    cat = json.loads((ROOT / "World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json").read_text())
    heavy = {}
    for p in cat["products"]:
        heavy[p["archetype"]] = max(heavy.get(p["archetype"], 0), p["weight_oz"])
    names = {}
    for p in cat["products"]:
        names.setdefault(p["archetype"], p.get("package") or p["name"])
    people = {}
    for block in re.split(r"\n## ", txt)[1:]:
        head = block.split("\n", 1)[0]
        m = re.match(r"(.+?) — (.+?) \((.+?), (O-\d+)\)", head)
        if not m or m.group(1) not in SIX:
            continue
        name, occ, fam, oid = m.groups()
        g = lambda pat, flags=0: (re.search(pat, block, flags) or [None, ""])[1]
        attrs = dict(re.findall(r"([A-Z]{3}) (\d+)", g(r"\*\*Attributes:\*\* (.+?) \(total")))
        derived = dict(re.findall(r"([A-Za-z/ ]+?) (\d+)(?:, |\.)", g(r"\*\*Derived:\*\* (.+)")))
        carry = re.search(r"Carry (\d+) lb (\d+) oz", block)
        skills = dict((k, int(v)) for k, v in re.findall(r"([A-Z][A-Za-z ]+?) (\d+)(?:;|\.)", g(r"\*\*Skills \(underlying[^\n]*?\*\* (.+?)\s*\n")))
        base = dict((k, int(v)) for k, v in re.findall(r"([A-Z][A-Za-z ]+?) (\d+)(?:;|\.)", g(r"\*Others at base[^\n]*?\*\s*(.+?)\s*\n")))
        skills.update(base)
        occ_alloc = g(r"\*\*Occupational allocation:\*\* (.+?)\s{2}\*\*Personal")
        pers_alloc = g(r"\*\*Personal general:\*\* (.+?)\s*\n")
        comps = [[c.strip() for c in l.strip("|").split("|")] for l in block.split("\n") if re.match(r"\| [GOA-Z]-?\d+", l)]
        cdr = g(r"Character CDR: \*\*(\d+)\*\*")
        spent = g(r"Personal competency points spent: \*\*(.+?)\*\*")
        kit = [re.match(r"(EQ-\d+) (.+)", k.strip().rstrip(".")).groups() for k in g(r"\*\*Kit \(ordinary tier\):\*\* (.+?)\s*\n").split(", ")]
        bg = {k: g(rf"\*\*{k}:\*\* (.+?)\n").replace("**", "") for k in ["Background and personal stakes", "Relationship", "Usable contact", "Access record", "Finances and obligations", "Immediate goal and complication"]}
        blurb = block.split("\n")[1].strip()
        people[name] = dict(name=name, occ=occ, fam=fam, oid=oid, attrs=attrs, derived=derived, carry=carry.groups() if carry else None,
                            skills=skills, occ_alloc=occ_alloc, pers_alloc=pers_alloc, comps=comps, cdr=cdr, spent=spent, kit=kit, bg=bg, blurb=blurb)
    return people, heavy, names


def alloc_map(s):
    return {k.strip(): int(v) for k, v in re.findall(r"([A-Z][A-Za-z ]+?) \+(\d+)", s)}


def oz_fmt(oz):
    return f"{int(oz) // 16} lb {int(oz) % 16} oz"


# ----- pages -----
def page1(c, who):
    c = c or {}
    A = c.get("attrs", {})
    d = c.get("derived", {})
    attr_html = "".join(
        f'<div class="attr"><b>{a}</b><span>{n}</span><div class="u">{A.get(a, "")}</div><div class="box"><div>Effective</div><div>Notes</div></div></div>' for a, n in ATTRS)
    D = [("Health max (H)", "floor((STR+CON)/10), min 1", d.get("Health", "")), ("Stamina max (S)", "floor((CON+WIL)/2)", d.get("Stamina", "")),
         ("Resilience (P)", "floor((WIL+CON)/2)", d.get("Resilience", "")), ("Recovery (R)", "floor((2×CON+WIL)/3)", d.get("Recovery", "")),
         ("Movement (M)", "floor((STR+DEX+CON)/3)", d.get("Movement", "")), ("Walk m / 6 s", "max(1, floor(M/5))", d.get("Walk m/round", "")),
         ("Initiative (I)", "floor((DEX+PER)/2)", d.get("Initiative", "")), ("Init. modifier (IM)", "floor((I−50)/10)", "")]
    if c:
        i = int(d["Initiative"]); D[7] = (D[7][0], D[7][1], str((i - 50) // 10))
    drv = "".join(field(l, v) .replace("</label>", f'</label><span class="formula">{f}</span>') for l, f, v in D)
    sk = c.get("skills", {})
    oa = alloc_map(c.get("occ_alloc", ""))
    pa = alloc_map(c.get("pers_alloc", ""))
    def skrow(s, g):
        base = (int(A[g]) // 2) if A.get(g) else ""
        return (f'<tr><td class="k">{s}</td><td class="m">{g}</td><td class="n">{base}</td><td class="n">{oa.get(s, "") and "+" + str(oa[s]) or ""}</td>'
                f'<td class="n">{pa.get(s, "") and "+" + str(pa[s]) or ""}</td><td class="n">{sk.get(s, "")}</td></tr>')
    head = "<thead><tr><th>Skill</th><th>Gov.</th><th>Base ½</th><th>Occ.</th><th>Pers.</th><th>Underlying</th></tr></thead>"
    half = 15
    skt = lambda part: f'<table>{head}<tbody>{"".join(skrow(s, g) for s, g in part)}</tbody></table>'
    track = "".join(f"<div>{i}</div>" for i in range(1, 21))
    ident = (field("Character name", c.get("name", ""), "span2") + field("Player") + field("Age / pronouns") +
             field("Occupation (O-ID)", f'{c.get("occ", "")} ({c.get("oid", "")})' if c else "", "span2") + field("Occupation family", c.get("fam", "")) + field("Campaign era", "Core 2026 (Blackbox Protocol)" if c else ""))
    return f"""
<div class="page">
  <header class="mast"><h1>Primary character sheet</h1><span class="sub">Blackbox Protocol · Page 1 of 5</span></header>
  <section class="grid g4">{ident}</section>
  <section><h2>Attributes</h2><div class="grid g7">{attr_html}</div>
    <p class="note">Creation: 350 points, each 15–80; natural cap 100. Effective = underlying after conditions.</p></section>
  <section><h2>Derived statistics (use effective attributes; round down)</h2><div class="grid g4">{drv}</div></section>
  <section><h2>Skills (D100 roll-under; target = underlying ± modifiers, clamp 1–99)</h2>
    <div class="grid g2">{skt(SKILLS[:half])}{skt(SKILLS[half:])}</div>
    <p class="note">Base = half the governing attribute, rounded down. Occupational +30/+25/+20/+15/+10 in the profile's order; personal 100 points, max 20 per skill (age 50+: 25 to one). Starting ceiling 85; learned ceiling 99.</p></section>
  <section class="grid g2">
    <div><h2>Health (HP) · Stamina</h2><div class="track">{track}</div>
      <p class="note">Mark HP lost. 0 HP: incapacitated. Never below 0. Maximum recovery 3 HP per day; stable rest restores 1 HP per 24 h if R &lt; 60, 2 if R ≥ 60.</p>
      <div class="grid g2" style="margin-top:3px">{field("Stamina current / max")}<div class="field"><label>Deterioration (only if unstable)</label><span class="box4">☐ ☐ ☐ ☐</span></div></div></div>
    <div><h2>Stress (0–100) and Resolve</h2><div class="grid g2">{field("Current stress")}<div class="field"><label>Resolve (optional module, 0–3)</label><span class="box4">☐ ☐ ☐</span></div></div>
      <div class="bands" style="margin-top:3px"><div><b>Composed</b>below max(1, ceil(P/2))</div><div><b>Strained −5</b>from ceil(P/2)</div><div><b>Pressured −10</b>from P</div><div><b>Overwhelmed −20</b>from min(100, P+25)</div></div>
      <p class="note">Highest band only; penalty only on affected tasks. Resolve is used only if your table turned it on: Edge +10 before one roll; Steady halves stress from one event.</p></div>
  </section>
  <section class="grid g2">
    <div><h2>Initiative</h2><div class="grid g3">{field("Initiative score this encounter")}{field("D20 rolled")}{field("Reaction used?")}</div>
      <p class="note">Roll D20 once per encounter. Score = D20 + IM (IM above). Ties: higher PER. One main action, one move, one reaction per 6-second round.</p></div>
    <div><h2>Deprivation counters</h2><div class="grid g2">{field("Water counter (2 / 3 / 5)")}{field("Food counter (4 / 7 / 21)")}</div>
      <p class="note">Highest injury or deprivation penalty applies once.</p></div>
  </section>
  <section><h2>Injuries and conditions</h2>{table(["Injury or condition", "Severity", "Penalty", "Date", "Min. rest", "Care / status"], 4)}
    <p class="note">Severity by post-protection harm before the HP clamp: 1 minor (no penalty), 2–3 moderate (−10), 4–6 severe (−20), 7+ critical (−30 or infeasible). Minimum rest 1 / 3 / 7 / 14 days.</p></section>
  {footer(1, who)}
</div>"""


def page2(c, who):
    c = c or {}
    comps = c.get("comps", [])
    cells = []
    for r in comps:
        gid, nm, gov, _c, granted, final, bonus, cost = (r + [""] * 8)[:8]
        cells.append([gid, nm, gov, final, bonus, "Occupational grant" if cost == "0" else "Occupational + personal"])
    return f"""
<div class="page">
  <header class="mast"><h1>Competencies &amp; advancement</h1><span class="sub">{who} · Page 2 of 5</span></header>
  <section class="grid g4">{field("Character", c.get("name", ""), "span2")}{field("CDR total", c.get("cdr", ""))}{field("Personal competency budget (Core: 10)", f"spent {c['spent']}" if c else "")}</section>
  <section><h2>Competencies</h2>{table(["ID", "Competency", "Governing skill", "Level (I–V)", "Bonus", "Source"], 12, cells)}
    <p class="note">Bonus by level I–V: +0 / +5 / +10 / +15 / +20. Use only the highest relevant competency once per check.</p></section>
  <section class="grid g2">
    <div><h2>Specializations</h2>{table(["Specialization", "Qualifying competency", "Notes"], 4)}
      <p class="note">Record only specializations granted by your occupation or qualified by your competencies (creation sequence step 08).</p></div>
    <div><h2>Occupation-related competencies and benefits</h2>{lines(2, [f"Occupation: {c['occ']} ({c['oid']})" if c else ""])}
      <div class="lbl" style="margin-top:3px">Qualifications and access</div>{lines(3)}</div>
  </section>
  <section class="grid g2">
    <div><h2>Training</h2><div class="grid g2">{field("Training slots (Core base 2)")}{field("Slots in use")}</div>
      {table(["Project", "Target competency / skill", "Hours planned", "Hours credited", "State"], 6)}
      <p class="note">One project per slot. Each hour credited once; evidence from actual play or downtime.</p></div>
    <div><h2>Advancement checkpoints</h2>{table(["Date", "Attribute or skill", "Roll (D100 / D20)", "Change", "Evidence"], 6)}
      <p class="note">Attribute: one eligible monthly checkpoint, a D100 above the underlying value gives +1. Skill mark: D100 above underlying, then D20 1–5 = +1, 6–10 = +2, 11–15 = +3, 16–20 = +4. Caps: learned 99; attribute 100.</p></div>
  </section>
  <section><h2>Character progression record</h2>{table(["Date (in-world)", "Session / event", "What changed", "Source (rule or evidence)", "Approved"], 9)}</section>
  <section><h2>Adaptation deficits (transitional characters only)</h2>{table(["Skill and context", "Reference", "Milestones (−5 each)", "Remaining", "Evidence"], 3)}
    <p class="note">Remaining = max(0, reference − 5 × accepted milestones). Largest relevant deficit applies once.</p></section>
  {footer(2, who)}
</div>"""


WEAPON_BANDS = [
    ("Unarmed / hand weapon", "Low–High", "+0", "no", "no"), ("Bow", "High", "−20", "+0", "−20"), ("Crossbow", "High", "−10", "+0", "−20"),
    ("Handgun / SMG", "High", "+0", "+0", "−20"), ("PDW", "High", "+0", "+0", "−10"), ("Rifle / carbine", "Extreme", "−10", "+0", "+0"),
    ("Light rifle / muzzleloader", "High / Extreme", "−10", "+0", "−10"), ("Shotgun", "Extreme", "+0", "+0", "−30"),
    ("Heavy rifle", "Extreme", "−20", "+0", "+0"), ("Support weapon", "Extreme", "−20", "+0", "+0")]


def page3(c, heavy, names, who):
    c = c or {}
    cells, total = [], 0
    for eid, nm in c.get("kit", []):
        oz = heavy.get(eid, 0)
        total += oz
        cells.append([eid, nm, "1", oz_fmt(oz) if oz else "", "usable", ""])
    carry = c.get("carry")
    cap = f"{carry[0]} lb {carry[1]} oz" if carry else ""
    wb = "".join(f"<tr><td>{a}</td><td>{b}</td><td class='m'>{e}</td><td class='m'>{n}</td><td class='m'>{f}</td></tr>" for a, b, e, n, f in WEAPON_BANDS)
    return f"""
<div class="page">
  <header class="mast"><h1>Equipment &amp; combat</h1><span class="sub">{who} · Page 3 of 5</span></header>
  <section><h2>Carried equipment</h2>{table(["EQ-ID", "Item", "Qty", "Mass (lb/oz)", "Condition", "Notes"], 16, cells)}
    <p class="note">Condition: usable / degraded (−10 to tasks relying on it) / unusable. {"Listed mass is the heaviest catalogue model of each item; change it if your model differs." if c else ""}</p></section>
  <section class="grid g4">{field("Total carried mass (lb/oz)", oz_fmt(total) if c else "")}{field("Base carry: STR × 1.10231 lb, to the ounce", cap)}{field("Athletics bonus to capacity (0/5/10/15/20%)")}{field("Total capacity / load band")}</section>
  <p class="note">Athletics bonus thresholds 40 / 55 / 70 / 85; round base down to the ounce, apply the bonus, round the total down. Load ratio = carried ÷ capacity: up to 1 normal, above 1 burdened, above 1.5 heavily burdened (proposed; Advanced and Simulation play only).</p>
  <section class="grid g2">
    <div><h2>Weapons</h2>{table(["Weapon", "Class / profile", "Skill", "Hands", "Ammo / capacity"], 5)}</div>
    <div><h2>Armor worn (total cap 3)</h2>{table(["Piece", "A", "Covers"], 3)}
      <h2 style="margin-top:4px">Ammunition and supplies</h2>{table(["Type", "Uses", "Notes"], 3)}</div>
  </section>
  <section class="grid g2">
    <div class="ref"><div class="lbl">Range-band modifiers by weapon class (attacker's D100 target)</div>
      <table><thead><tr><th>Class</th><th>Harm</th><th>Engaged</th><th>Near</th><th>Far</th></tr></thead><tbody>{wb}</tbody></table>
      <span class="note">Out of reach: no attack. Heavy rifle −10 and support weapons −20 more unless braced.</span></div>
    <div class="ref"><div class="lbl">Harm and armor (6-second round)</div>
      <p class="note">Harm = one D20 (1–5→1, 6–10→2, 11–15→3, 16–20→4) + profile (Low +0 / Moderate +1 / High +2 / Extreme +3) + success degree (+0 / +1 / +2 / +3) − armor 0–3 once, only for harm types the armor covers.</p>
      <p class="note">Defense: aware defender may spend the reaction on an opposed evasion (DEX) or Close Combat check; chosen before dice. Cover −10 partial, −20 substantial. Aim +10 (next shot). Help +5 (max +10).</p>
      <p class="note">Armor: work clothing 1; hard hat 1; vest 2; rigid helmet 1; chemical suit 1; respirator 0 (separate rule). Pieces add, cap 3; hard hat plus helmet count once.</p></div>
  </section>
  {footer(3, who)}
</div>"""


def page4(c, who):
    c = c or {}
    return f"""
<div class="page">
  <header class="mast"><h1>Finances &amp; resources</h1><span class="sub">{who} · Page 4 of 5</span></header>
  <section class="grid g4">{field("Character", c.get("name", ""), "span2")}{field("Era", "Core 2026 cash economy" if c else "")}{field("Month / year (in-world)")}</section>
  <section><h2>Accessible starting funds (Core: $2,500 total)</h2>
    <div class="grid g4">{field("Physical cash")}{field("Bank balance")}{field("Total (starting: $2,500)")}{field("Date recorded")}</div>
    <p class="note">The player divides $2,500 between cash and bank; neither is an extra grant. Starting kit is not deducted. Extra savings, vehicles, property or debts need an established background and GM approval.</p></section>
  <section><h2>Monthly accounting (once per in-game month)</h2>
    <div class="grid g4">{field("Net monthly income (take-home)")}{field("Lifestyle expense")}{field("Debt payments (significant, total)")}{field("Remaining monthly income")}</div>
    <p class="note">Remaining = income − lifestyle − debt payments. This is a planned figure: credit actual income once to the bank, then debit actual expenses once; never also post the remainder. Routine purchases are covered by lifestyle; track exceptional purchases separately.</p></section>
  <section class="grid g2">
    <div class="ref"><div class="lbl">Lifestyle (monthly reference cost)</div>
      <table><tbody><tr><td>Poverty</td><td>$1,400</td></tr><tr><td>Modest</td><td>$2,600</td></tr><tr><td>Comfortable</td><td>$4,200</td></tr><tr><td>Affluent</td><td>$7,500</td></tr><tr><td>Wealthy</td><td>$15,000</td></tr></tbody></table></div>
    <div class="ref"><div class="lbl">Net monthly income bands (guide; GM sets by occupation)</div>
      <table><tbody><tr><td>Entry</td><td>$2,200 – $3,000</td></tr><tr><td>Skilled</td><td>$3,000 – $4,500</td></tr><tr><td>Experienced</td><td>$4,500 – $7,000</td></tr><tr><td>Senior</td><td>$7,000 – $11,000</td></tr><tr><td>Top</td><td>$11,000 and up</td></tr></tbody></table></div>
  </section>
  <section><h2>Debts</h2>{table(["Creditor / description", "Balance", "Monthly payment", "Due day", "Notes"], 5)}</section>
  <section><h2>Other financial obligations</h2>{table(["Obligation (rent, support, loan note, etc.)", "Amount", "Frequency", "Notes"], 4)}</section>
  <section><h2>Exceptional purchases and sales</h2>{table(["Date", "Item / service", "Amount", "Cash or bank", "Balance after"], 7)}</section>
  <section><h2>Financial notes</h2>{lines(4, [c.get("bg", {}).get("Finances and obligations", "")] if c else [])}
    <p class="note">{"Pregenerated: income, lifestyle and debts are set by the GM before play (Section 2.5). No free funds or assets are granted." if c else "Use Means 0–6 instead of cash tracking only if your table chooses it; never both for one character."}</p></section>
  {footer(4, who)}
</div>"""


def page5(c, who):
    c = c or {}
    bg = c.get("bg", {})
    def p(label, key):
        return f'<p><b>{label}.</b> {bg.get(key, "")}</p>' if c else ""
    return f"""
<div class="page">
  <header class="mast"><h1>Character dossier</h1><span class="sub">{who} · Page 5 of 5</span></header>
  <section class="grid g4">{field("Full name", c.get("name", ""), "span2")}{field("Age and date of birth")}{field("Pronouns")}{field("Place of birth / home town", "", "span2")}{field("Residence")}{field("Occupation", c.get("occ", ""))}</section>
  <section class="grid g2">{field("Appearance")}{field("Manner and habits")}{field("Beliefs and values")}{field("Fears and weaknesses")}</section>
  <section><h2>Languages</h2>{table(["Language", "Speak / expressive", "Receptive", "Read", "Write"], 4, None)}
    <p class="note">Each modality 0–5. Check ceiling by level 1–5: 20 / 40 / 60 / 80 / 99; use the lowest required modality.</p></section>
  <section><h2>Personal background</h2><div class="pre">{c.get("blurb", "") and "<p>" + c["blurb"] + "</p>"}{p("Background and personal stakes", "Background and personal stakes")}{p("Immediate goal and complication", "Immediate goal and complication")}</div>{lines(3 if c else 6)}</section>
  <section class="grid g2">
    <div><h2>Relationships and contacts</h2><div class="pre">{p("Relationship", "Relationship")}{p("Usable contact", "Usable contact")}</div>{table(["Name", "Role and limits", "Standing"], 3 if c else 5)}</div>
    <div><h2>Access record</h2><div class="pre">{p("Access", "Access record")}</div>{lines(2 if c else 4)}</div>
  </section>
  <section><h2>Character history</h2>{table(["When", "Event", "Consequence"], 4)}</section>
  <section><h2>Narrative notes</h2>{lines(5)}</section>
  {footer(5, who)}
</div>"""


def doc(title, body):
    return f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>\n{body}\n</body></html>\n'


def sheet(c, heavy, names):
    who = c["name"] if c else "Blank character"
    return page1(c, who) + page2(c, who) + page3(c, heavy, names, who) + page4(c, who) + page5(c, who)


people, heavy, names = load_pregens()
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "blank-character-sheet.html").write_text(doc("Blackbox Quick Start — Blank Character Sheet", sheet(None, heavy, names)))
for n in SIX:
    slug = n.lower().replace(" ", "-")
    (OUT / f"pregen-{slug}.html").write_text(doc(f"Blackbox Quick Start — {n}", sheet(people[n], heavy, names)))
print("ok", len(people))
