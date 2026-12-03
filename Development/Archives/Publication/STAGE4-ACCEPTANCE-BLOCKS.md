# Stage 4 remaining acceptance blocks

Date: 2026-11-30. Work on publication-readiness branch only. Preserve approved mechanics and separate manuscripts.

| Block | Pass criteria | State |
|---|---|---|
| 1 Training | Approved hour matrix, five credit modes, cumulative CDR, integer projects, no retired gate or stacked discounts; verify simulator output and workflow | Arithmetic reviewed; correction committed; runtime and remaining source parity pending |
| 2 Extended actions | Canonical R02 progress mapping, failure floor, termination and worked examples; compare simulator output | Pending |
| 3 References | Validate CA-01–20, publication ownership, current source references and GM aids; distinguish proposals | Pending |
| 4 Handoff | Record evidence, unresolved decisions and author acceptance; preserve Stage 5 human and print requirements | Pending |

## Block 1 arithmetic review
Authority: notes/TRAINING-PROGRESSION-REVISION-2026-11-26.md and notes/OPEN-LEARNING-TRAINING-RULES-2026-11-26.md, DESIGN-NOTES CCDD-19 revision. Independently recomputed complexity 1–7 cumulative hours: 124, 248, 496, 1240, 2480, 2350, 4230. C7 full progression at 2x, eight actual hours/day = 264.375 active days. C1 from unlearned through II costs 12 hours at 1x and awards 300 CDR, not 200 (the latter is II-only gain). C4 through III costs 280 hours and awards 2800 CDR. Whole-project examples (starting CDR):
- 4900: 17 C1 projects, 204 h, +5100 CDR; 2 C4 projects, 560 h, +5600 CDR
- 4700: 18 C1 projects, 216 h, +5400 CDR; 2 C4 projects, 560 h, +5600 CDR
- 8800: 4 C1 projects, 48 h, +1200 CDR; 1 C4 projects, 280 h, +2800 CDR

Corrected sim_progression.py in commit 2813524badd11280e08d05421b7c2dd88c59c040; no mechanics change. These are illustrative routes, not optimality claims. Arithmetic independently computed, not a Python or CI execution. Confirm simulator runtime, source parity and workflow results before closing Block 1. No new approval requested by this record; final handoff author acceptance remains required.
