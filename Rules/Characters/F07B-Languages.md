# F07B — Languages

**Status: Proposed, playtest required.** Player-facing restatement of DESIGN-NOTES §3.3, the authoritative language specification. No new numerical calibration or general skill. Human characters only; F07 creation and F10 shared learning ledger remain in force.

## Record what you can communicate

Record each language separately, with a rating for speaking/reception, reading and writing. Signed languages use expressive and receptive modalities; literacy remains separate. Your character's history establishes starting ability with GM approval. A fluent speaker is not automatically literate. Moving into another era does not grant a language.

| Existing rating | Capability | Existing ceiling on uncertain feasible checks |
|---|---|---|
| 0 | None | Infeasible without adequate aid |
| 1 | Isolated familiar expressions | 20 |
| 2 | Routine simple exchange | 40 |
| 3 | Independent everyday communication | 60 |
| 4 | Complex communication | 80 |
| 5 | Nuanced fluent use | 99 |

Routine communication within ability needs no roll. If content exceeds ability, seek an interpreter, reference or simplified exchange instead of attempting to roll for fluency. For uncertain feasible communication use the relevant existing skill (Persuasion, Research or Communications). Apply the lowest required modality's ceiling after ordinary modifiers and before the final R03 clamp. An interpreter uses their own capability, not an automatic bonus.

Example: a character has spoken ability 3 and reading 2. An uncertain feasible task requiring both uses the reading ceiling 40. A modified Research target of 65 therefore becomes 40; the task does not increase the character's ability.

## Learning and professional work

Use the existing sequential assessed language milestones in §3.3 (provisional incremental active hours 20/60/120/240/480, with documented GM-approved equivalence only). Use shared F10 time and slot accounting; no duplicate time, CDR or PCP awards. Failed assessment preserves credited hours and requires corrective practice. Professional interpretation or translation remains a separate competency with §3.3 prerequisites and supervision; language capability alone does not grant it.

## Character sheet field specification (P)

Repeatable language row: language name/identifier | spoken/receptive rating | reading | writing | history or evidence reference. For signed languages provide expressive and receptive labels and separate literacy fields as applicable. Record learning progress in the existing development ledger, not in a new pool. Jason ruled on 2026-12-01 that languages belong on the printed Blackbox Protocol sheet, which he is designing (Signal Lost and Dead Zone get separate sheets). Do not alter existing sheet PDFs; Jason delivers the new sheet.

## Judgment-call register

1. (P) Field labels and placement as a repeatable capability record. Existing §3.3 numbers and provisional status retained; no new thresholds.

## Acceptance

`tests/block3-reference.test.mjs` checks modality ceiling arithmetic and source pointers. Not playtested; F36 must test whether language-dependent scenes remain playable without arbitrary barriers.
