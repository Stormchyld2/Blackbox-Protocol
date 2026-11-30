"""Targeted Stage 3 review; scenario assumptions, not new mechanics."""
from rules import opposed, advancement_gain
import random
from statistics import median
rng=random.Random(20261130)
N=10000
print("# Targeted balance review")
print("## F12 hold and restraint, opposed checks; holder acts first, target always attempts escape")
print("| Holder | Defense | Escape | Restrained within 10 rounds | Median rounds among successes |")
print("|---:|---:|---:|---:|---:|")
for holder, defense, escape in [(30,50,50),(50,50,50),(70,50,50),(50,70,70),(70,30,30)]:
    successes=[]
    for _ in range(N):
        held=False
        for round_no in range(1,11):
            if held:
                if opposed(holder,defense,rng)=="A":
                    successes.append(round_no)
                    break
            elif opposed(holder,defense,rng)=="A":
                held=True
            if held and opposed(escape,holder,rng)=="A":
                held=False
    print(f"| {holder} | {defense} | {escape} | {100*len(successes)/N:.1f}% | {median(successes) if successes else '-'} |")
print("Endpoint is first restraint, not permanent capture; no automatic surrender or damage. Feasibility and initiative are scenario assumptions.")
print("## Exact expected skill progression by eligible marks")
print("| Initial skill | 10 marks | 25 marks | 50 marks | 100 marks |")
print("|---:|---:|---:|---:|---:|")
for initial in (22,40,55,72,85):
    p=[0.0]*100
    p[initial]=1.0
    out=[]
    for mark in range(1,101):
        nxt=[0.0]*100
        for skill,prob in enumerate(p):
            nxt[skill]+=prob*skill/100
            for roll in (1,6,11,16):
                nxt[min(99,skill+advancement_gain(roll))]+=prob*(100-skill)/400
        p=nxt
        assert abs(sum(p)-1)<1e-9
        if mark in (10,25,50,100):
            out.append(f"{sum(i*v for i,v in enumerate(p)):.2f}")
    print("| "+str(initial)+" | "+" | ".join(out)+" |")
print("Marks are eligible meaningful scenarios or 40 active practice hours, not individual rolls. No campaign calendar assumed.")
