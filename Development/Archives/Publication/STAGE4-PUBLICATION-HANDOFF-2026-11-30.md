# Stage 4 — Player Handbook and GM Handbook publication handoff
Date: 2026-11-30. Status: initiated; editorial integration checklist, not manuscript or release approval.
Authority: Forward Roadmap phase 4; F29; DESIGN-NOTES; CA-01–21 audit (including owner-resolved starting money); existing GM-01–17.
Player Handbook is the owner-approved reader-facing name for the shared Core publication. Existing Core Rulebook file paths are retained for compatibility. Do not edit the separate manuscript or draft GM Handbook/Zero Day without separate authorization.

## Stage 3 evidence and limitations
- Gameplay workflow 46425408279, commit 56b419989d62f1284c259912ceabcfea49330415: success; 50,000 restraint trials, exact advancement expectations, earlier training/shortage assertions and broader simulations.
- Printable sheet workflow 46424872641: success; physical print test pending.
- Standard shortage revision: full demand zero ticks; half to less than full one tick/3 stamina; below half two ticks/5 stamina; four consecutive fully supplied days remove two ticks. Two ticks per shortage day. Advanced/Simulation unchanged.
- Restraint benchmark: equal 50 targets 67.6% within ten rounds, successful median five; skill 70 against 50: 93.7%, median four. First restraint only, holder first and escape attempts assumed. Retain mechanics.
- Skill 40 expected 53.42/68.14/83.08/95.08 at 10/25/50/100 eligible marks. Retain mechanics pending human trial.
- Automated tests do not certify all rule interactions, actual GM workload, independent playability or release. Historical exploratory alternatives and legacy simulator assumptions are not canon. Some progression report CDR example and R02 calculations require reconciliation before reuse; use DESIGN-NOTES, not simulation prose, for manuscript numbers.

## Player Handbook author checklist (historical 13-chapter numbering; use current 23-chapter outline)
| Chapter | Required integration and acceptance | Authority / audit |
|---|---|---|
| 1 Game and table | Classless premise, three eras, configurable modes, GM authority, session-zero summary | F01/F28, GM-16; CA-16/19 |
| 2 Resolution | D100 categories, signed opposed margin, difficulty, routine/impossible, assistance, optional D20 circumstances; worked failed/successful actions | R01–06, GM-01/15/17; CA-02/03 |
| 3–4 Attributes and skills | Seven attributes, current derived formulas, half governing attribute baseline, occupational/personal points and caps; competency applied once | F07–09, Design Notes; CA-01/02 |
| 5 Combat | D20 initiative, six-second round, reaction limits, D20 harm profiles, armor cap 3, cover, conditions, grapple/chase/reload/rapid fire; nonviolent exit | F11/F12/F12A/B, GM-02; CA-04/11 |
| 6 Injury/stress | Penetrating harm severity, stabilization and deterioration, recovery, stress highest band; optional lethality dial | F13/F14/F28B, GM-03/04; CA-06/07 |
| 7–8 Equipment/economy | Ownership, lb/oz, load reference, access, transactions, costs, scarcity; standard BP $2,500 total starting funds split between cash and bank; one monthly net income/lifestyle/debt summary; avoid duplicate ledgers | F17/F18/F18A, GM-09/10; CA-10/21 |
| 9 Time/travel/survival | Current travel tables and corrected shortage lookup; protected recovery; distinguish provisional hazards | F11/F19/F20, Design Notes 7.3, GM-08/09; CA-12 |
| 10 Projects | Crafting/construction labor, prerequisites, material conservation, quality; distinguish R02 progress | F21/F22, GM-17; CA-14 |
| 11 Development | Current training tables C6/C7, credit modes, nonspendable CDR slots, no global gate, D20 advancement, downtime and continuity | F09/F10, Nov 26 revision, GM-17; CA-13/17 |
| 12 Creation | Blank-to-legal sheet worked example with occupation, budget, kit, authorization and verification; audit all totals against current canon | F07–09, Design Notes, sheet generator; CA-01 |
| 13 Setting | Contemporary era and pointers to separately owned Signal Lost/Dead Zone | F02/F29; CA-17/20 |
| Back matter | Glossary, rule IDs, index, current printable sheet and tracker links; minimal GM onboarding, example of play | GM-14/15/16, F29; CA-05/08/15/18/19 |
All entries are editorial acceptance tasks, not completed manuscript checks.

## GM Handbook chapter specification (proposed editorial organization)
| Chapter | Procedure, reader deliverable and sources | CA |
|---|---|---|
| 1 Starting the table | Session zero, safety, mode/era choices, first-session checklist (GM-14/16) | 16/19 |
| 2 Adjudication | Difficulty, stakes, retries, unexpected plans, optional circumstances; desk example (GM-01/15/17) | 02/03 |
| 3 NPCs and encounters | Quick-build card, motives, risk, combat/avoidance, optional groups (GM-02/05; F12C) | 04/05/11 |
| 4 Consequences and recovery | Injury, stress, care, nonlethal outcomes and lethality settings (GM-03/04) | 06/07 |
| 5 Investigations | Truth vs knowledge, independent clue routes, stalled cases, handouts (GM-06/13; F15) | 08 |
| 6 Social and organizations | Consent, authority, standing, helpers and obligations (GM-07/17; F16/F23A) | 09/15 |
| 7 Travel, supplies and economy | Travel, deprivation, finances, scarcity, rewards (GM-08/09/10/12) | 10/12 |
| 8 Campaign continuity | Downtime, development, projects, events, factions and session close (GM-14/17) | 13/14/15 |
| 9 Three eras and optional modules | BP/SL/DZ differences, transitions, complexity switches, optional anomalies (F25/F28; GM-16/17) | 16/17/20 |
| 10 Preparation toolkit | Existing random tables, props, NPC and campaign forms, example of play; no new tracking pool (GM-11/13/15/17) | 05/08/18/19 |
Each chapter uses existing rules and aids; no duplicated authoritative tables unless clearly labeled sourced reference. F29 governs final ownership.

## Original twelve-book ownership routing (historical; superseded by F29's approved thirteenth supplement)
Player Handbook (shared rules); GM Handbook (adjudication and GM tools); Quick Start Rules (condensed teaching); Zero Day (starter scenario, separate authorization); Signal Lost and Dead Zone (era-specific content); Transition Handbook (continuity); Equipment Compendium (item catalogue); Survival Handbook (specialized resource, crafting and settlement content); Investigation Handbook (specialized cases); Anomaly Compendium (optional anomalies); Homebrew Creators Guide (compatible extension). Existing publication files remain intact. F29's later approved free thirteenth supplement is additional to these twelve.

## Exit gates
1. Verify every CA-01–21 row against actual reader-facing handoff and source status, including proposed legal/environmental content; avoid presenting proposals as approved.
2. Confirm author accepts the chapter mapping and completes the creation-to-play example and cross-reference checklist.
3. Reconcile current GM aids and chart labels with latest rules; keep printable outputs versioned and physical tests pending.
4. Record unresolved editorial items and owner decisions; Stage 5 independent GM/player trial, actual print, scenario acceptance and final release approval remain open.
No manuscript edited; no new mechanic introduced. No claim of Stage 4 completion.

## Consolidation update — 2026-12-03
The authoritative manuscript source is main's expanded 23-chapter outline and CORE-RULEBOOK final authoring handoff. PR #29's historical acceptance evidence and runtime tools are preserved on main; later dated decisions govern. Python gameplay simulator #64 and printable sheet validation #4 passed; the later sheet generator correction requires fresh runtime verification. Earlier stage status is historical, not a new design mandate. Human trials, print and release remain separate gates.
