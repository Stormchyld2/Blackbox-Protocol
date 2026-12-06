# Condition functions — coverage matrix (N-011, creator Option B, 2026-12-06)

**Decision.** Condition Rating is retired as a standalone named mechanic (no approved canonical implementation; the D20 pressure die was removed by R05). This matrix shows that the canonical systems already cover every function it was meant to serve, so no redundant universal mechanic is created. Every "Owner" cell is checked against the file by `tests/canonical-integrity-condition-coverage.test.mjs`.

| Function | Owner (rule document and section) | Trigger | Consequence | Recovery or exit |
|---|---|---|---|---|
| Physical injury and severity | F13 "Health and injury"; DESIGN-NOTES 4.3 | Post-protection harm from F12 | Severity 1 minor (none), 2–3 moderate −10, 4–6 severe −20, 7+ critical −30 or infeasible; highest injury penalty once | Eligible rest, minimum rest 1/3/7/14 days, care assessment (F13 "Recovery") |
| Psychological stress and resilience | F14 "Pressure and resilience", "Bands and functional effects"; GM-04; DESIGN-NOTES 4.4 | One meaningful distinct pressure event, one WIL check, intensity 5/10/20 | Stress 0–100 against Resilience P: Composed, Strained −5, Pressured −10, Overwhelmed −20, only on affected tasks | F14 "Recovery and support": quiet hour −5, 8 h sleep −20, support −5 once daily; always fully recoverable (F28B) |
| Environmental exposure | F19C "Procedure"; F13 "Falls and environmental harm", "Poison, toxins, and illness"; F12B for area effects | Declared warning and a consequential exposure interval | One D20 environmental harm roll at the declared profile, no degree bonus, protection only where it genuinely covers the harm type; ongoing internal exposure uses a CON resistance check per interval | Leave the exposure; treatment per F13/F20A; normal injury recovery |
| Deprivation | F20 "Current deprivation reference"; DESIGN-NOTES 7.3 | Daily review: food and water demand not met | Shortage ticks (0/1/2 per category per day), stamina cost 3 or 5; Deprived −10, Severely deprived −20, Critical −30 or infeasible | Meeting demand; four full days remove two ticks |
| Progressive deterioration | F13 "Zero HP and deterioration"; F20A §1 (illness intervals); F20 (shortage ticks) | At 0 HP with severe/critical injury or life-threatening condition: unstable; or an unresolved illness or shortage interval | Deterioration boxes (configured 2/3/4 under F28B; death at the limit, with the recorded reason) or illness effects per interval | Stabilization; definitive care; ending the exposure |
| Stabilization | F13 "Saving a fallen teammate (existing stabilization rules)"; F28B lethality dial (Forgiving +10) | Helper spends a main action and care resources on a Medicine check | Success stops deterioration; failure consumes action and resources; critical failure adds a box | Stable at 0 HP until eligible recovery restores HP |
| Treatment and recovery | F13 "Recovery" (R = floor((2×CON+WIL)/3): 1 HP per 24 h if R < 60, else 2; maximum 3/day; care assessment +1 on strong or better); F13 "Stamina and fatigue"; F20A §5 treatment; F14 recovery | Eligible rest with adequate care and resources | HP, stamina, stress and illness restored at the stated rates | Injury clearance after minimum rest and reassessment |
| Incapacitation | F13 "Zero HP and deterioration"; F12 (stamina 0: no strenuous actions) | HP reaches 0 (incapacitated) or stamina reaches 0 (exhausted) | Cannot act ordinarily; consciousness is a separate recorded condition | Eligible recovery above 0 HP; rest |
| Era-specific consequences | DESIGN-NOTES 4.3 "Across settings"; F28B; F20 and F18 era supply; F20A (era catalogue use) | Same checks and rates in every era | Actual availability of care, qualified providers, supplies and facilities determines eligibility and outcomes, not an era modifier | Whatever care the era and place actually provide |

## Status record: the canonical replacement for a single rating

The only canonical combined status is the Standard record: **HP plus the most consequential unresolved condition** (DESIGN-NOTES 4.3, F13 "Modes and records"), with the current stress band (F14) and deprivation counters (F20) kept in their own fields. There is intentionally no single universal number.

## Gaps found

None that require a new mechanic. Three observations, all by design and recorded here only:

1. Stress never incapacitates or removes player control (F14 "Persistent conditions and safety"); extreme stress has no HP effect. This is a deliberate safety rule, not a gap.
2. Era effects are not numeric. A Dead Zone or Signal Lost character with no care available recovers by the same rates but with fewer chances of qualified care; no Dead Zone-specific recovery table exists, and none is needed under "same checks and rates".
3. F13A lingering injuries and F20A granular disease values are Proposed; they extend the matrix but the Standard functions above do not depend on them.

## Obsolete terminology and affected references

"Condition Rating", "Condition Rating (D20)", "Stability Threshold" and "Health Status" (as a rating) are obsolete as game terms.

| Reference | Action |
|---|---|
| `Rules/GLOSSARY-AND-RULES-INDEX.md` | Corrected now: states the retirement |
| `Development/GAP-REGISTER.md` | Corrected now: open item closed by retirement |
| `Resources/Character-Sheets/FIVE-PAGE-SHEET-STRUCTURE.md` | Annotated now: no Condition Rating field |
| `Publications/Players-Handbook/CORE-RULEBOOK.md`, `Publications/Quick-Start-Rules/QUICK-START-RULES.md` | Publication handoff text says "exclude unresolved numerical Condition Rating"; remains accurate. Revisit at manuscript time |
| `Development/Software/F33-BlackBox-OS.md`, `SOFTWARE-RULES-RECONCILIATION-2026-12-03.md`, `OWNER-DECISION-LOG-2026-12-02-03.md`, `.github/workflows/handbook-readiness.yml`, `tests/handbook-publication-status-concordance.test.mjs` | Historical records and gates that pin the old wording; left unchanged on purpose |
| GM Command home widget and the Blackbox OS mockup | Software: adaptation entry in `GOVERNANCE-DIRECTIVES-2026-12-06.md` (show injury severity, stress band and deterioration under their canonical names) |
