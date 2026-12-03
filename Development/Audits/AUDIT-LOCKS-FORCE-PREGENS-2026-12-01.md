# Audit: lock and security grades, force-clash numbers, six pregenerated characters

Date: 2026-12-01. Status: **review, nothing approved.** Sources: F15A, F12C, `World/Characters/PREGENERATED-CHARACTERS.md`. The numbers below are exact enumerations (`tools/audit/audit-numbers.mjs`, asserted by `tests/audit-locks-force-reference.test.mjs`). They show what the Proposed values *do*; they do not decide whether that is right. Jason's ruling is needed on each flagged item.

## 1. Lock and security grades (F15A section 3)

Intervals needed to finish the extended task, using the R02 defaults (target 3/6/6/10, critical failure loses 1 progress). Skill target is the lead skill before the grade's difficulty modifier.

| Skill target | Grade 1 (0, target 3) | Grade 2 (−10, 6) | Grade 3 (−20, 6) | Grade 4 (−30, 10) |
|---:|---:|---:|---:|---:|
| 30 | 6.9 | 19.2 | 38.6 | 339.7 |
| 45 | 4.6 | 11.1 | 15.6 | 42.2 |
| 60 | 3.4 | 7.7 | 9.6 | 20.7 |
| 75 | 2.8 | 5.9 | 7.0 | 13.9 |

In time (grade intervals are 1, 1, 5 and 10 minutes): a skill-60 character opens a grade 2 lock in about 8 minutes, a grade 3 in about 48 minutes and a grade 4 in about 3.5 hours; a skill-30 character effectively cannot open grade 4 (a skill-45 one needs about 7 hours). That matches the table's stated intent that grades 3 and 4 need a specialist.

Findings:
- **Consistent with R02/R03.** Targets, difficulties and the five-grade monotonic scale pass the existing tests.
- **Wording fix made (editorial).** Grade 0 shows "n/a" for target, but step 4 told the GM to read a target from the table. Step 4 now says grade 0 is routine, or one favorable (+10) roll.
- **No other inconsistency found.**

For Jason: **L1** Is "grade 4 is out of reach below skill 45" intended? **L2** Keep Mechanics-or-Streetwise (higher) for mechanical bypass? **L3** Add lockwork and alarm specialization tags to the competency catalogue, or leave the default? (F15A register 3.)

## 2. Force clash (F12C section 4)

One round with equal leaders (skill 50) and the larger force's +10 per rating step, capped at +30:

| Rating gap | Larger side inflicts a loss | Smaller side inflicts a loss | No loss |
|---:|---:|---:|---:|
| 0 | 32.5% | 32.5% | 35.0% |
| 1 | 41.2% | 28.1% | 30.7% |
| 2 | 49.4% | 24.3% | 26.3% |
| 3 or 4 | 57.7% | 20.8% | 21.6% |

Chance the larger force routs the smaller one first (ratings fall to 0), equal leaders: 2 v 1 82.7%, 3 v 2 80.5%, 4 v 3 80.3%, 3 v 1 95.8%, 5 v 3 94.9%, 5 v 1 99.8%. Equal ratings with a leader 60 against 40 give the better leader 79.0%.

Findings:
- **One rating step is worth about a 20-point leader edge** (80% to win either way). That makes force size the dominant input and leader skill secondary. Intended?
- **The cap barely matters.** Ratings run 1 to 5, so the gap exceeds 3 only for 5 v 1; the ±30 cap is nearly decorative. Dropping it costs nothing.
- **Ambiguity fixed (wording, Proposed).** "Standard wins only if the margin is 20 or more" did not say whose margin. F12C now says it is the winner's margin over the loser's, and that a winner whose category is Failure inflicts no loss. The numbers above use that reading.
- Clashes last about 6 rounds between equal forces, which fits "a story tool".

For Jason: **C1** Keep +10 per step, or reduce to +5 so skill and ground matter more? **C2** Remove the ±30 cap? **C3** Confirm the margin reading above.

## 3. Six pregenerated characters

`tests/pregen-canon-reference.test.mjs` (989 assertions) re-derives all six from canon: seven attributes (350, 15 to 80), every derived stat, 30-skill base, occupational and personal points, occupation profile match, baseline grants, competency costs, CDR, kits against the starting-inventory data and catalogue, and the six-field background standard. **No inconsistency found and nothing was changed**; the old five-attribute model is absent and Initiative is floor((DEX+PER)/2) for all six.

The header of `World/Characters/PREGENERATED-CHARACTERS.md` previously said "pre-revision, awaiting review"; it now records this re-check. Review 2 in `Development/Audits/PREGEN-APPROVAL-REVIEW.md` lists what only Jason can settle: approval of the six as written, the unspent competency points (Elena 2, Priya 6, Samuel 2), default funds/contacts/access versus GM-set, and the sheet print test and PT-08.

## 4. Jason's rulings needed

L1, L2, L3, C1, C2, C3 above, plus the four pregen items. Until Jason rules, all stay Proposed and no value was changed.
