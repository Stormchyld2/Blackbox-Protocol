# Block 2 — Provisional items awaiting Jason's ruling

**Status: Rulings 1 to 6 approved by Jason 2026-11-30 as drafted (survival counter with the Standard whole-day lookup, stacked armor cap 3, workmanship thresholds, lifestyle costs, travel numbers, lethality dial). All numbers still need playtest.** The Rules Completeness Benchmark listed three provisional items to decide before the books are final (survival counter correction, stacked armor cap, workmanship thresholds). Each has a recommendation, the arithmetic behind it and the one thing Jason must say. Tests: `tests/block2-calibration-reference.test.mjs`.

## 1. Survival counter correction (DESIGN-NOTES 7.3)

**Existing text.** Per category (water, food) a nonnegative shortage counter in quarter-ration steps. Add the missing fraction of the day's demand each day; a fully met day subtracts 0.25. Conditions: Deprived at water 2 / food 4, Severely deprived at 3 / 7, Critical at 5 / 21, effects −10, −20, −30 or infeasible through the 4.3 scale, with unrecovered shortage stamina loss. DESIGN-NOTES 7.2a requires that **Standard** play need no fractions, so the exact Standard thresholds were left unapproved.

**Recommendation (P).**
- **Advanced and Simulation:** approve 7.3 as written (quarter counters, 0.25 recovery, the three conditions).
- **Standard:** approve a whole-day lookup that gives the same results when whole days are missed:
  - Count **whole days a category was not supplied** (a day with at least half the ration counts as supplied). A day fully supplied after a shortage removes nothing by itself; **every 4 consecutive fully supplied days remove 1 counted day** (the same as 0.25 per day, without fractions).
  - Thresholds are the same numbers as 7.3: Deprived at 2 days without water or 4 without food, Severely deprived at 3 and 7, Critical at 5 and 21, with the same effects.
  - Shortage stamina loss is a flat **5 per category per day** unmet, as 7.3 gives an entirely unmet category; partial days are not tracked in Standard.

**Check.** Two days without water gives counter 2 (Deprived) in both versions. For four days of full, missed, full, missed water, the Advanced counter reads 1.75 (not yet Deprived) and the Standard lookup reads 2 (Deprived), so Standard is slightly harsher on alternate-day cycling, which is the intended block against that trick.

**Jason must say:** approve as recommended, approve 7.3 only for Advanced and keep Standard as a "GM judgment" note, or change the thresholds.

## 2. Stacked armor cap (F12 harm section)

**Existing text (PR 18, merged as provisional).** Armor ratings add, capped at **3**, subtracted once per hit, and only where each piece protects against the harm type. Canon rule list already says "stacked armor cap 3".

**Recommendation.** Approve as canon. Arithmetic (D20 base harm 1 to 4, each 25%): a Moderate profile hit with a strong degree is +2, so with armor 3 the loss is 0, 1, 2 or 3 for base 1 to 4, a mean of 1.5 against 4.5 unarmored. An Extreme profile hit with a strong degree is +4, so the loss is 2 to 5, a mean of 3.5 against 6.5 unarmored. Armor 3 therefore cuts harm by 3 on every hit but never makes a character immune. No new number is needed.

**Jason must say:** approve (recommended) or ask for a different cap.

## 3. Workmanship thresholds (F21)

**Candidate rule.** On a successful rolled project, quality by priority: **Exceptional** if competency level 3 or higher and the die is at or below 6, 11 or 16 at levels 3, 4, 5; **Superior** if level 2 or higher and margin (target minus die) is at least ceil(0.35 × target); **Standard** if margin is at least ceil(0.15 × target); otherwise **Basic**. Level 1 tops out at Standard and level 2 at Superior. Routine qualified work still has the guaranteed Standard option.

**Distribution at three targets** (percent; each row sums to 100; Superior is not available below level 2):

| Target | Level | Basic | Standard | Superior | Exceptional | Fail |
|---:|---:|---:|---:|---:|---:|---:|
| 30 | 1 | 5 | 25 | 0 | 0 | 70 |
| 30 | 2 | 5 | 6 | 19 | 0 | 70 |
| 30 | 3 | 5 | 6 | 13 | 6 | 70 |
| 60 | 1 | 9 | 51 | 0 | 0 | 40 |
| 60 | 2 | 9 | 12 | 39 | 0 | 40 |
| 60 | 3 | 9 | 12 | 33 | 6 | 40 |
| 90 | 1 | 14 | 76 | 0 | 0 | 10 |
| 90 | 2 | 14 | 18 | 58 | 0 | 10 |
| 90 | 3 | 14 | 18 | 52 | 6 | 10 |

**Observations.** Exceptional is flat at 6, 11 or 16% by level at any target, as the design intended (rare, but not growing with skill). Higher levels trade Standard results for Superior ones. A character who prefers certainty takes guaranteed Standard.

**Recommendation.** Approve the candidate numbers (0.35, 0.15, 6/11/16) as canon with playtest required. Keep the known caveat in F21: at very low targets the fixed low-roll Exceptional band takes a large share of the few successes.

**Jason must say:** approve (recommended), or ask for Exceptional to scale with target.

## Outcome (2026-11-30)

All three items above are **Approved** as recommended. DESIGN-NOTES 7.3 (Advanced counter plus the Standard lookup in section 1), the F12 stacked-armor text and the F21 workmanship thresholds now read Approved, playtest required.

## What changed on approval

The three items move from Proposed to Approved in DESIGN-NOTES and the F-files, with the date. If Jason approves, run the Block 2 reference test again; it fails if any threshold changes.

## Subsequent survival balance revision (2026-11-30)
The original Standard half-ration exemption above is historical and superseded by DESIGN-NOTES 7.3: full demand adds zero ticks; half to less than full adds one tick and costs 3 stamina; below half adds two ticks and costs 5 stamina. Four consecutive full days remove two ticks. Water thresholds 4/6/10 ticks; food 8/14/42. Advanced/Simulation unchanged. Playtest required.
