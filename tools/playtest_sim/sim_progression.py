"""4. Progression: general skill advancement (5.6/2.8), competency training + CDR slots (CCDD-12/19),
adaptation deficits (5.1/5.2), and crafting/extended tasks (7.4, R02)."""
import random, statistics as st
from rules import check, STD, STRONG, CFAIL, FAIL, Q, B, H_C, inc_hours, extra_slots, cdr, clamp, actual_hours, advancement_gain, training_slots
rng = random.Random(11)
N = 20000

print("## General skill advancement: one mark per meaningful scenario (D100 > skill gives D20 quarter-band +1–4)\n")
print("| Start skill | After 10 marks | After 25 | After 50 | Marks to gain +10 (median) |")
print("|---:|---:|---:|---:|---:|")
for s0 in [22, 40, 55, 72]:
    res = {10: [], 25: [], 50: []}; to10 = []
    for _ in range(5000):
        s = s0; got10 = None
        for m in range(1, 51):
            if rng.randint(1, 100) > s: s = min(99, s + advancement_gain(rng.randint(1, 20)))
            if got10 is None and s >= s0 + 10: got10 = m
            if m in res: res[m].append(s)
        to10.append(got10 or 999)
    to10.sort()
    print(f"| {s0} | {st.mean(res[10]):.1f} | {st.mean(res[25]):.1f} | {st.mean(res[50]):.1f} | {to10[2500] if to10[2500]<999 else '>50'} |")
print("\nCreation cap 85 vs advancement cap 99. A skill of 85 gains on 15% of marks (mean +0.4 per mark).")

print("\n## Competency training time and CDR (Standard mode, no discount)\n")
cases = [("Marcus G-091 Radio fundamentals (c2) III->IV", 2, 4), ("Priya G-064 Mechanical troubleshooting (c4) II->III", 4, 3),
         ("Samuel P-061 Nursing practice (c6) III->IV", 6, 4), ("Tomas G-003 Food safety (c3) III->IV", 3, 4),
         ("Anyone, new c4 competency I->III", 4, None)]
for name, c, t in cases:
    if t is None:
        hrs = inc_hours(c, 1) + inc_hours(c, 2) + inc_hours(c, 3); gain = 100 * c * Q(3)
    else:
        hrs = inc_hours(c, t); gain = 100 * c * (Q(t) - Q(t - 1))
    print(f"- {name}: {hrs} h (= {hrs/2:.0f} days at 2 h/day full-time work, {hrs/6:.0f} days at 6 h/day study); CDR +{gain}; no global CDR gate")
print()
for who, c0 in [("Dana", 4900), ("Priya", 4700), ("Samuel", 8800)]:
    need = 10000 - c0
    # Whole completed projects only: cumulative CDR from unlearned, not the II-only increment.
    from math import ceil
    n2 = ceil(need / (100 * Q(2)))
    n3 = ceil(need / (400 * Q(3)))
    print(f"- {who}: CDR {c0}; needs {need} more for the first extra slot. "
          f"Illustrative route: {n2} new c1 competencies through II "
          f"(+{n2 * 100 * Q(2)} CDR, {n2 * sum(inc_hours(1, t) for t in (1, 2))} h); "
          f"or {n3} new c4 competencies through III "
          f"(+{n3 * 400 * Q(3)} CDR, {n3 * sum(inc_hours(4, t) for t in (1, 2, 3))} h). "
          "Assumes distinct eligible competencies, completed assessments and no acceleration.")
print("- No minimum CDR for learning; prior levels, prerequisites or approved equivalency, access, resources, supervision and assessment still apply.")
print("\n## Training credit and era capacity")
for c in (6, 7):
    for mode in (1, 1.25, 1.5, 1.75, 2):
        total = sum(actual_hours(c, t, mode) for t in range(1, 6))
        print(f"- C{c}, {mode}x: {total:g} actual hours, {total/8:.3f} active eight-hour days (assessment eligibility only).")
for era in ("BP", "SL", "DZ"):
    print(f"- {era}: {training_slots(era, 0)} base slots, {training_slots(era, 400000)} maximum slots.")

print("\n## Adaptation deficits (5.1/5.2): Signal Lost transition for the pregens\n")
SL = {"Computing": 15, "Research": 15, "Forensics": 15, "Communications": 15, "Medicine": 10, "Electronics": 10,
      "Surveillance": 10, "Streetwise": 10, "Science": 10, "ResourceMgmt": 10, "Survival": 10, "Navigation": 10,
      "Mechanics": 5, "Crafting": 5, "Construction": 5, "Leadership": 5, "Endurance": 5, "Vehicle": 5, "Scavenging": 5}
from pregens import P
tot_hours = {}
for n, c in P.items():
    defs = {k: SL[k] for k in c["s"] if k in SL and c["s"][k] >= 40}
    milestones = sum(v // 5 for v in defs.values())
    tot_hours[n] = milestones * 8
    print(f"- {n}: in-field skills with SL defaults {defs}; {milestones} milestones x 8 h minimum = {milestones*8} active hours plus a distinct demonstration each")

print("\n## Crafting completion (7.4): expected total labor incl. rework\n")
print("Reading A: on failure choose rework (+25% labor) then roll again; Reading B: rework then auto-succeed.\n")
print("| Lead target | Scale 4 (40 h) reading A | reading B | P(first roll fails) | P(crit fail) |")
print("|---:|---:|---:|---:|---:|")
for t in [35, 45, 55, 65, 75]:
    totA = []; totB = []
    for _ in range(N):
        hrs = 40
        while True:
            d, _ = check(t, rng)
            if d >= STD: break
            hrs += 10
        totA.append(hrs)
    pf = (99 - clamp(t)) + 1
    print(f"| {t} | {st.mean(totA):.1f} h | {40 + 10*pf/100:.1f} h | {pf}% | 1% |")

print("\n## R02 extended task: mean intervals among completed trials; unfinished percentage in parentheses\n")
print("500-interval simulation cutoff; unfinished trials are not counted as completed.")
print("| Target | Progress 3 | Progress 6 | Progress 10 |")
print("|---:|---:|---:|---:|")
PROG = {5: 4, 4: 3, 3: 2, 2: 1, 1: 0, 0: -1}

def summarize_trials(completed, total):
    unfinished = total - len(completed)
    mean = f"{st.mean(completed):.1f}" if completed else "N/A"
    return f"{mean} ({100 * unfinished / total:.2f}% unfinished)"

assert summarize_trials([2, 4], 4) == "3.0 (50.00% unfinished)"
assert summarize_trials([], 4) == "N/A (100.00% unfinished)"
assert summarize_trials([500], 1) == "500.0 (0.00% unfinished)"
for t in [30, 50, 70, 90]:
    row = []
    for goal in [3, 6, 10]:
        iv = []
        for _ in range(N // 4):
            p = 0; i = 0
            while p < goal and i < 500:
                i += 1; d, _ = check(t, rng); p = max(0, p + PROG[d])
            if p >= goal:
                iv.append(i)
        row.append(summarize_trials(iv, N // 4))
    print(f"| {t} | " + " | ".join(row) + " |")
