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
