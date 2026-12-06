# Paper gameplay validation (CICA Block 7, 2026-12-06)

Scope: the paper tabletop game only. Scenarios run with `python3 -I tools/integrity/paper_scenarios.py` (checked in CI by `tests/canonical-integrity-scenarios.test.mjs`). They use only the repository's own rules text and data; no software game engine is involved. **Status of the whole block: PARTIALLY VERIFIED.** Passing these scenarios shows the numbers and structures hang together. It does not show the game is balanced or fun, and it does not replace table playtesting.

## Results

| ID | Scenario | Result | Evidence |
|---|---|---|---|
| S1 | Attribute point-buy and derived statistics at the legal extremes | VERIFIED | 350 total, 140 spent, range 15–80; health, stamina, initiative and resilience compute by the stated formulas |
| S2 | R06 probability closure | VERIFIED | all 99 targets sum to 100% with no negative band; the 11 printed table rows match the formula |
| S3a | Blackbox Protocol starting kits against $2,500 | VERIFIED | all 145 occupation kits fit at cheapest listing; most expensive $986.65, leaving at least $1,513.35 |
| S3b | Signal Lost and Dead Zone native starting funds | REQUIRES CREATOR DECISION (D1, D4) | funds rule undefined; Dead Zone catalogue has no prices |
| S4 | Core crafting recipes obtainable at the table | BLOCKED (D10, D11) | 23 of 50 runnable; 26 need a specialist tool that is not in the authoritative catalogue; 1 has no governing competency |
| S5 | Derived statistics and stress thresholds across legal characters | VERIFIED | health 3–16; stamina, initiative and resilience 15–80; thresholds ordered |
| S6 | Zero Day structures and pregenerated characters | PARTIALLY VERIFIED | 7 NPC rows, 4 locations, 3 essential conclusions each with three independent routes, 7 handouts, 10 pregenerated characters; balance and enjoyment untested |

## Exact missing requirements
1. **Signal Lost and Dead Zone character creation cannot be completed** because no rule states native starting funds (D1). The rules text says "not yet defined, do not invent". 86 Signal Lost and 121 Dead Zone occupation kits exist and cannot be funded.
2. **Dead Zone purchasing cannot be played**: all 631 Dead Zone catalogue products have no price (D4). The catalogue data is also fixed at 2051 with nothing for 2046–2050.
3. **26 of 50 Core crafting recipes need a tool a player cannot buy.** The missing tools are twelve candidates (`CT-001`, `002`, `003`, `005`, `007`, `009`, `010`, `012`, `013`, `014`, `015`, `016`), used by 26 recipes (D11).
4. **Recipe CR-BP-045** has no governing competency (D10).

## Not validated in this block
These were not executed, so no claim is made about them: a full combat round (initiative, attack, armor, harm, injury and recovery), stress and trauma accumulation in play, travel and environmental hazards, survival rations over time, social and reputation procedures, settlement operations, advancement, and any Signal Lost or Dead Zone scenario. Existing documents (`Development/Playtesting/`) record earlier simulations; this block did not re-run them. Block 7 should be extended with scripted scenarios for these as the creator decisions land.

## How to read a failure
`FAIL` stops CI. `BLOCKED` is a recorded missing decision and must match the list above exactly (the test fails if a blocker appears or disappears without this document changing).

## Block 7b additions: combat, injury, stress and recovery (2026-12-06)
Executed by `tools/integrity/paper_scenarios.py`, scenarios C1–C9. Per creator direction these verify executability, completeness and consistency; balance observations are **flagged for human playtesting and no number was changed**.

| ID | Scenario | Result |
|---|---|---|
| C1 | Harm pipeline: every D20 face, profile, degree and armor combination gives 0–10 penetrating harm; every outcome has exactly one severity | VERIFIED |
| C2 | FIREARM-COMBAT-STATS.json agrees with the F12A table for all 24 firearms (profile, three range bands, capacity, rapid-fire tag) | VERIFIED |
| C3 | Injury penalties stay inside the 1–99 target clamp for every target | VERIFIED |
| C4 | Zero-HP deterioration at two, three and four boxes; stabilization stops marking | VERIFIED (F28B dial values not reconciled: protected file) |
| C5 | Recovery R, stamina and hourly stamina recovery valid across legal attributes | VERIFIED |
| C6 | Stress expected increments 3.05, 6.3 and 12.55 reproduce by enumerating all D100 results | VERIFIED |
| C7a | Poison half-harm rule gives 0–3 | VERIFIED |
| C7b | Fall distances resolve to exactly one band at and around every boundary | VERIFIED (after D14 table) |
| C8 | F12A armor expected-loss table follows one consistent model; stacked armor capped at 3 | VERIFIED (internal consistency only) |

**Flags (not defects, no values changed):**
- **C7b — resolved (D14, 2026-12-06):** F13 now carries an exact band table. Each band includes its lower distance and excludes its upper; the 12–20 m band includes 20 m. Every 0.1 m step from 0 to 30 m resolves to exactly one band, and boundaries are tested below, at and above 2, 4, 8, 12 and 20 m. No harm value changed. C7b is now a PASS; the flag list is C5b and C9a.
- **C5b — balance observation:** at 1 HP per eligible rest day, maximum HP 16 needs 16 days from zero (8 days at R60 or above). Human playtest to confirm campaign pacing.
- **C9a — balance observation:** maximum single-hit harm is 10 while legal maximum HP runs 3–16; 14 of 24 firearms use the Extreme profile. F13 states this is intended. Human playtest for pacing and the lethality dial.

**Still not validated:** travel, survival over time, social and reputation procedures, crafting runs, advancement, and any Signal Lost or Dead Zone play. Opposed-check and chase procedures were not enumerated in this block.
