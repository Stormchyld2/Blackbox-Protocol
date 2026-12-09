"""NONCANONICAL - PLAYTEST ONLY. Derives era-native playtest pregens (2026-12-09) from existing approved sources; invents no statistic.
Method: attributes, derived statistics and the personal general allocation are copied from an existing approved pregen (World/Characters/PREGENERATED-CHARACTERS.md);
occupational skill points, baseline competency grants and the starting kit come from the era's own occupation profile (OCCUPATION-INDEX.json, STARTING-INVENTORIES.json);
skill = floor(attribute / 2) + occupational points + personal points (cap 85); starting funds by era from F18/F07.1. Personal competency points stay unspent for the player.
Usage: python3 -I tools/integrity/playtest_pregens.py [--markdown]"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
SKILL_ATTR = {"Athletics": "STR", "Endurance": "CON", "Close Combat": "DEX", "Firearms": "DEX", "Archery": "DEX", "Stealth": "DEX", "Vehicle Operation": "DEX", "Search": "PER", "Surveillance": "PER",
              "Forensics": "INT", "Research": "INT", "Streetwise": "PER", "Electronics": "INT", "Mechanics": "INT", "Computing": "INT", "Science": "INT", "Communications": "INT", "Medicine": "INT",
              "Crafting": "DEX", "Construction": "INT", "Agriculture": "INT", "Animal Husbandry": "INT", "Survival": "CON", "Navigation": "PER", "Scavenging": "PER", "Resource Management": "INT",
              "Persuasion": "PRE", "Intimidation": "PRE", "Leadership": "PRE", "Deception": "PRE"}
# (playtest id, era, era occupation id, source pregen)
PLAN = [("B-1", "Signal Lost", "O-163", "Priya Nair"), ("B-2", "Signal Lost", "O-068", "Samuel Okafor"), ("B-3", "Signal Lost", "O-113", "Marcus Oyelaran"),
        ("C-1", "Dead Zone", "O-197", "Callum Reid"), ("C-2", "Dead Zone", "O-075", "Samuel Okafor"), ("C-3", "Dead Zone", "O-176", "Priya Nair"), ("C-4", "Dead Zone", "O-218", "Hannah Lindqvist")]
FUNDS = {"Signal Lost": "$1,500 total accessible funds in the campaign's accepted currency (F18, F07.1 7.1.13)", "Dead Zone": "100 BVU, recorded in quarter-BVU steps (F18, F07.1 7.1.13)"}


def source_blocks():
    txt = (ROOT / "World/Characters/PREGENERATED-CHARACTERS.md").read_text()
    out = {}
    for block in re.split(r"\n## ", txt)[1:]:
        m = re.match(r"(.+?) — (.+?) \((.+?), (O-\d+)\)", block.split("\n", 1)[0])
        if m:
            out[m.group(1)] = block
    return out


def parse(block):
    attrs = {k: int(v) for k, v in re.findall(r"([A-Z]{3}) (\d+)", re.search(r"\*\*Attributes:\*\* (.+?) \(total", block).group(1))}
    derived = re.search(r"\*\*Derived:\*\* (.+)", block).group(1).strip()
    personal = {k: int(v) for k, v in re.findall(r"([A-Z][A-Za-z ]+?) \+(\d+)", re.search(r"\*\*Personal general:\*\* (.+?)\s*\n", block).group(1))}
    carry = re.search(r"Carry (\d+) lb (\d+) oz", block)
    return attrs, derived, personal, (int(carry.group(1)), int(carry.group(2)))


def build():
    src = source_blocks()
    idx = {p["id"]: p for p in json.load(open(ROOT / "Mechanics/Characters/OCCUPATION-INDEX.json"))["profiles"]}
    inv = json.load(open(ROOT / "World/Equipment-and-Commerce/STARTING-INVENTORIES.json"))["byOccupation"]
    cat = json.load(open(ROOT / "World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json"))["products"]
    heavy, names = {}, {}
    for p in cat:
        heavy[p["archetype"]] = max(heavy.get(p["archetype"], 0), p["weight_oz"])
        if p["id"].startswith("SKU-EQ-"):
            names[p["archetype"]] = p["name"]
    titles = dict(re.findall(r"^### ((?:[A-Z]{1,2}-)?G-\d+|[A-Z]{1,2}-G-\d+|P-\d+) — (.+)$", (ROOT / "Mechanics/Characters/SKILL-NOTES.md").read_text(), flags=re.M))
    people = []
    for pid, era, oid, srcname in PLAN:
        attrs, derived, personal, carry = parse(src[srcname])
        prof = idx[oid]
        assert prof["setting"] == era, (oid, prof["setting"])
        occ = {s["skill"]: s["points"] for s in prof["primarySkills"]}
        skills = {}
        for sk, at in SKILL_ATTR.items():
            v = attrs[at] // 2 + occ.get(sk, 0) + personal.get(sk, 0)
            skills[sk] = v
        assert max(skills.values()) <= 85, (oid, max(skills.values()))
        grants = []
        refs = {r["id"]: r for r in prof.get("competencyReferences", [])}
        for g in prof["baselineGrants"]:
            r = refs.get(g["id"], {})
            grants.append((g["id"], r.get("title") or titles.get(g["id"], "title in SKILL-NOTES"), g["level"]))
        kit = inv[oid]["items"]
        kit_oz = sum(heavy[i] for i in kit)
        cap_oz = carry[0] * 16 + carry[1]
        people.append(dict(id=pid, era=era, oid=oid, occupation=prof["name"], family=prof["family"], source=srcname, attrs=attrs, derived=derived, skills=skills, occ=occ, personal=personal,
                           grants=grants, kit=[(i, names.get(i, i), heavy[i]) for i in kit], kit_oz=kit_oz, carry_oz=cap_oz, funds=FUNDS[era]))
    return people


def markdown(people):
    out = ["# Era pregens for the playtest package (generated)", "", "**NONCANONICAL — PLAYTEST ONLY.** Generated by `tools/integrity/playtest_pregens.py` from approved sources only (World/Characters/PREGENERATED-CHARACTERS.md, Mechanics/Characters/OCCUPATION-INDEX.json, World/Equipment-and-Commerce/STARTING-INVENTORIES.json, SKILL-NOTES.md). Do not edit by hand; regenerate. These are not canonical pregens.", ""]
    for p in people:
        sk = sorted(((k, v) for k, v in p["skills"].items() if v > attr_base(p, k)), key=lambda kv: -kv[1])
        out.append(f"### {p['id']} {p['occupation']} ({p['era']}, {p['oid']}; statistics source: {p['source']})")
        out.append(f"- **Attributes:** " + ", ".join(f"{k} {v}" for k, v in p["attrs"].items()) + f" (total {sum(p['attrs'].values())}). **Derived (copied, same attributes):** {p['derived']}")
        out.append("- **Skills above base:** " + "; ".join(f"{k} {v}" for k, v in sk) + ". All other skills at base (half the governing attribute, rounded down).")
        out.append("- **Occupational points (era profile):** " + ", ".join(f"{k} +{v}" for k, v in p["occ"].items()) + ". **Personal general (copied from the source pregen):** " + ", ".join(f"{k} +{v}" for k, v in p["personal"].items()) + ".")
        out.append("- **Baseline competencies (era profile, free):** " + "; ".join(f"{i} {t} level {l}" for i, t, l in p["grants"]) + ". **Personal competency budget:** 10 points, unspent; the player spends them at the table (F07.2).")
        out.append(f"- **Starting funds:** {p['funds']}. **Kit (ordinary tier, free, not deducted):** " + ", ".join(f"{i} {n}" for i, n, _ in p["kit"]) + f". Kit mass (heaviest catalogue model per item) {p['kit_oz']} oz against carry {p['carry_oz']} oz.")
        out.append("")
    return "\n".join(out)


def attr_base(p, k):
    return p["attrs"][SKILL_ATTR[k]] // 2


if __name__ == "__main__":
    ppl = build()
    print(markdown(ppl) if "--markdown" in sys.argv else json.dumps(ppl, indent=1))
