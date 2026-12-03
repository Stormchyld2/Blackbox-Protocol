# F10 — Advancement and Career Evolution

Foundation working reference. DESIGN-NOTES.md controls mechanics; F07–F09 and CCDD-12/19/20/22 control creation and competencies. No new character levels or numeric defaults.

## 1. General skill advancement
One mark per skill per meaningful scenario or distinct completed 40 active hours of relevant nonroutine practice. Stakes or feedback required; no roll farming. Partial hours carry forward. Resolve marks chronologically: D100 strictly above current underlying skill grants 1–4 (D20 quarter-band: 1–5→1, 6–10→2, 11–15→3, 16–20→4) capped99; failure consumes mark; at99 no check needed. Advancement roll is not task resolution: 100 qualifies for advancement below99. No competency bonus or contextual modifier on advancement. Training credit assigned once to primary route; distinct incidental activity may qualify separately.

## 2. Attributes
At least30 in-world days of sustained relevant development, documented evidence and GM approval; one eligible attribute per monthly checkpoint. D100 strictly above underlying grants +1 capped100. No automatic monthly award, no automatic healing; recalculate dependent statistics per F06. Optional Advanced/Simulation disuse review after six months without meaningful use: contextual unfamiliarity first, optional -5 contextual penalty, recover through demonstrated practice, no automatic underlying loss.

*F10B: the 20-active-hour monthly evidence floor, skills-before-attribute checkpoint order and consecutive-month nomination are approved (2026-12-01). The failed-check evidence reuse restriction and detailed ledger fields remain proposed; see F10B §7.*

## 3. Competency advancement
Use F09 sequential gates, supporting prerequisites or approved target-specific equivalency, access, resources, assessment, shared slots and hours. Award incremental CDR only on approved completion; no character XP or level. Career retraining is a project classification within shared capacity, not another reward. Preserve earned learning when access lapses.

## 4. Adaptation
Track context-specific deficit magnitude separately from underlying skill. Do not stack era defaults; prior relevant history can reduce or waive deficit. Each distinct accepted milestone removes min(5,outstanding deficit). Familiarization, guided practice, independent application and advanced adaptation are evidence types, not automatic weekly awards. Normally at least8 active hours plus demonstration, or GM-approved equivalent meaningful field experience. No duplicated evidence. Leadership75 with DZ deficit10 resolves at65 before other modifiers; two distinct milestones restore75. Missing facilities remain feasibility constraints. Declare new learning objectives on transition; no fresh creation package or budget.

## 5. Shared development ledger
Project fields: ID, character, type, target/context, prior state, requirements, route, instructor/resources, planned/credited active hours, evidence IDs, assessment, state, timestamps, approval, outcome transaction ID. States planned/locked/ready/active/paused/assessment pending/completed. Only active and assessment pending consume slots; pause preserves progress. Validate time availability, allocate each entry once, deduplicate evidence and outcome transactions. Completion atomically applies one outcome; failed assessment retains eligible hours and requires corrective practice. Failed general advancement consumes mark. Standard summarizes, Advanced itemizes, Simulation schedules; outcomes identical. Transition reevaluates access/capacity without erasing earned progress.

## 6. Career evolution
Retain original occupation and chronological roles. New role requires actual demonstrated capability, training or equivalent qualification, appointment where applicable, and access; no automatic promotion or free package. Record scope, issuer/equivalent, restrictions and expiry separately from competencies. Leadership, relationships, reputation and community achievements are narrative/world outcomes, not automatic skill or CDR awards. Use F16/F23/F24 for social and world mechanics when authored. Retirement/succession: archive character history, transfer only legitimately transferable assets/duties subject to campaign authority; successor uses F07 or documented history, never inherits percentages/CDR. This procedural treatment is a delegated interpretation of F10 goals, not a new reward system.

## 7. Worked examples
160 distinct eligible general practice hours generate four marks; 160 idle hours generate none. At skill75, roll76 then improvement4 gives79; next roll78 fails and consumes mark. At98, successful advancement caps99. Attribute80 with approved monthly evidence and roll81 becomes81; repeated same month rejected. A BP-origin character entering DZ retains CDR and acquired levels; current-era capacity changes, no DZ personal creation budget. A paused project retains hours but releases slot. A completed adaptation milestone cannot also award a competency level using the same activity.

## 8. Analytical balance
Exact enumeration of 400 D100/D20 quarter-band pairs per underlying value, no modifiers:
| Skill | Expected gain per eligible mark |
|---:|---:|
| 15 | 2.125 |
| 30 | 1.750 |
| 50 | 1.250 |
| 75 | 0.625 |
| 85 | 0.375 |
| 95 | 0.125 |
| 98 | 0.020 |
| 99 | 0.000 |

Exact probability propagation from skill50 with independent eligible marks:
| Marks | Expected skill | Probability of cap99 (%) |
|---:|---:|---:|
| 10 | 61.18 | 0.00 |
| 20 | 69.87 | 0.00 |
| 40 | 81.84 | 0.03 |
| 100 | 95.82 | 23.96 |

Diminishing gains near cap are intentional. At40 hours per downtime mark, 100 marks represent4000 active hours if all earned through downtime, not calendar time. Scenario marks have no fixed hour conversion. Attribute expected gain at80 is0.20 per eligible monthly checkpoint; no guaranteed increase. Adaptation10 normally needs two distinct milestones and at least16 active hours, subject to equivalent field evidence. No numerical tuning justified by arithmetic alone; F36 must observe pacing, participation, time competition, career access and incentives. No human sessions performed.

## 9. Acceptance and dependencies
F10 mechanical reference reconciles F07–F09; F11 time economy, F13 recovery, F16 reputation, F23 factions and F24 persistent world supply later integration. No duplicate mechanics or source catalogue edits. Reference regression tests accompany this document. Semantic acceptance held for F08/F09; human and production integration tests remain outstanding.

## 10. Validation addendum
Deficit bands 0/5/10/15/20/25; apply only largest relevant deficit, never stack overlapping contexts. Five distinct milestones can clear25; no four-milestone cap or surplus credit. Reference regression equivalent assertions executed: 57458 passed; committed Node file not run in CI. Successor relationships may carry forward only where independently credible and accepted, not inherited trust automatically. Retirement/status changes require player agreement where applicable. No source rules modified.

## Approved supporting-prerequisite equivalency — 2026-11-26
Before opening a competency advancement project, check each supporting prerequisite by its listed required level or a target-specific GM-approved equivalency record. Record the target and level, prerequisite and level, evidence and qualified assessor, approval and outcome in the shared development ledger. Equivalency is a prerequisite satisfaction flag only, never an awarded competency, bonus, CDR, training-hour credit, or transferable universal waiver. A failed attempt cannot satisfy the requirement; corrective practice or normal prerequisite training remains available. Retain target-level sequencing, resources, professional authorization, time, capacity and final assessment. For Samuel Okafor, a successful Anatomy III-equivalency assessment for Nursing Practice IV removes only that supporting-prerequisite deficit; it does not itself complete Nursing Practice IV. At the time of this equivalency decision, the independent simplified-CDR proposal was not yet approved; the later **Approved CDR revision** below supersedes that historical status.

## Approved CDR revision — 2026-11-26
No individual competency advancement project is blocked by the character's cumulative CDR. Retain CDR as cumulative earned development and the basis for extra concurrent learning slots. Do not require the retired CCDD-19 complexity/level gate. All other gates and training-hour requirements remain. The CDR decision is approved canon, not a candidate; previous scenario reports must be read as historical snapshots.

## Post-play corrections (P)
If a mark or roll was recorded incorrectly, the player and GM compare the session evidence, record the original entry, reason and corrected value under the same event or transaction reference, then reconcile any dependent advancement in chronological order. Remove an ineligible mark and its attributable outcome; retain eligible marks and actual recorded rolls, recalculating their results against the corrected underlying skill. If an actual roll is missing or disputed, do not invent it or silently grant an outcome: leave the affected entry pending until the GM and player agree how to resolve it. Do not reroll merely to improve a valid result. Preserve unrelated earned training and avoid duplicate awards.

**Judgment-call register:** (P) Audit trail and chronological correction procedure, including pending unresolved records. **Acceptance:** `tests/block3-reference.test.mjs` checks the correction boundary. Not playtested; F36 must test whether corrections remain straightforward after later advancement.

**Succession reference (Block 4):** F07A owns the proposed successor and retirement options, including the existing lead-in and standing proposals; GM-16 and F28B record campaign choices. No inherited competencies or CDR. F10 remains the training and advancement authority.

**Everyday-life application:** F10A provides optional downtime, personal objectives, connections, credentials and obligations procedures. F10 remains sole advancement/learning authority; no objective-completion award.
