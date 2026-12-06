# Core Quick Start — readiness gap analysis (2026-12-06)

**Purpose.** Priority One is a Core Quick Start package an independent group can run with no unpublished rules, repository access, software, internet or creator help. This records what exists on `main` today against the approved scope in `Publications/Quick-Start-Rules/QUICK-START-RULES.md` (blocks QS01–QS11). Evidence is file inspection and the scenario suite; nothing here is human-playtested.

## Correction to the readiness baseline

The baseline's Quick Start critical path (`READINESS-BASELINE-2026-12-06.md`) listed merges, D14, D9, the F28 check and verification. It **omitted that the two Quick Start handbooks are not yet written.** Mechanics work is necessary but is a smaller part of the path than the baseline implied. The baseline's scores are unchanged (they measure the whole game); this document corrects the Quick Start critical path and is the dated addendum.

## Component status

| Component (approved scope) | On main today | Gap |
|---|---|---|
| Player's Quick-Start Handbook (separate book) | Specification only (`QUICK-START-RULES.md`, 46 lines). Reusable material: Players Handbook chapters 1, 2 and 12 (five files, 580 lines in total) and the PHB outline | Manuscript not written. Chapters for time, movement, investigation, social, combat, injury, recovery, equipment, money, charts and glossary are still to write |
| GM Quick-Start Handbook (separate book) | `GM-HANDBOOK.md` is a 53-line specification | Manuscript not written |
| Six pregenerated characters with individual sheets | Ten pregenerated characters, with a validation report (`World/Characters/PREGENERATED-CHARACTERS.md`, 382 lines). A three-page blank character sheet and trackers exist as HTML and PDF (`Resources/Character-Sheets/`) | The six approved concepts are not identified in the repository; the Quick Start scope says five-page sheets but the sheet on main is three pages; individual sheets not produced; ten-pregen figures show **metric carry and walk values** while F17 records mass in pounds and ounces (verify) |
| Standalone introductory adventure distinct from Zero Day | `THE-LATE-RETURN.md` (47 lines, solo tutorial). Zero Day has a structure test pass, a 105-line manuscript and a 108-line handout file | Quick Start spec asks for an adventure *distinct from Zero Day*; the latest directive asks me to verify *Zero Day*. See QS-Q1 |
| Charts, worksheets, handouts | Trackers and sheet exist; Zero Day handouts exist | GM worksheets and Quick Start charts to assemble; D9 weapon and armor table (12.7, 15.6) |
| Core mechanics | Scenarios S1, S2, S5, S6 and C1–C9 pass; D14 fall bands merged; F12A, F12B, F12C, F13, F19B exist | PHB outline still marks 29 rows **DESIGN NEEDED** and 31 **CONTENT NEEDED** (of 238), but several of these topics now have owner text (for example reloading and rapid fire in F12A; conditions, area effects and vehicles in F12B; poison in F13; exertion in F19B). The outline is stale and needs a row-by-row reconciliation |
| F28 presets | F28 and the six-preset manifest merged | Quick Start mapping to presets and chapter presentation not yet verified |
| Human playtest evaluation register | Not yet built | Build after the handbooks have content |

## Critical path to a deliverable Quick Start

1. **QS-Q1** answered (which adventure).
2. Reconcile the PHB outline against owner documents so the Quick Start author knows which rules exist (no design change).
3. D9 generic weapon and armor table, compiled from F12A and drift-tested against it (no new statistics).
4. Resolve the pregen question and metric/imperial carry figures; produce six validated sheets.
5. Write the Player's Quick-Start Handbook (QS02–QS05) with an owner-citation test per rule.
6. Write the GM Quick-Start Handbook and worksheets (QS08).
7. Adventure verification or writing (QS07).
8. Integration regression, scenario run through the whole package, offline-completeness check (QS09), evaluation register (QS11).

I will report when the package meets substantive readiness. At current evidence that is several dependency blocks away, not a matter of merging open work; I will not claim otherwise.

## Questions for the creator (one register)

- **QS-Q1.** The Quick Start scope says the introductory adventure is *distinct from Zero Day*; your latest directive says to verify *Zero Day* as part of the Quick Start. These conflict. Options: (a) Quick Start runs Zero Day; (b) Quick Start runs a new standalone adventure and Zero Day stays a later product; (c) Quick Start ships `THE-LATE-RETURN` as a tutorial plus Zero Day as the first session. Recommendation: (c) if the tutorial passes review, otherwise (a), because Zero Day already has a verified structure, handouts and pregens, and (b) needs new narrative canon. Affects: QS07, the pregen choice and handout set. Other work continues meanwhile.
- **QS-Q2 (only if not already recorded).** Which six of the ten pregenerated characters are the approved Quick Start six? If none are recorded I will propose six for approval, chosen for coverage of investigation, medical, technical, physical and social play.
