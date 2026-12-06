# R01–R06 Core resolution rules (rule owner)

**Status:** authoritative rule owner for universal resolution, created 2026-12-06 (CICA Block 5). The rule text below is copied **verbatim** from `Development/DESIGN-NOTES.md` ("Core resolution specification — audit items 2.1–2.6"), where it was approved as delegated working rules subject to playtest. No rule has changed and no wording has been edited. `Development/DESIGN-NOTES.md` keeps its copy for provenance and history; `tests/canonical-integrity-resolution.test.mjs` fails if the two copies differ, so a change to R01–R06 must be made in both in the same commit with creator approval.

**Mirrors and consumers:** Players Handbook chapter 2 (`Publications/Players-Handbook/Chapters/02-resolution.md`), `Resources/GM-Support/GM-01-DIFFICULTY-AND-CHECKS-REFERENCE.md` and `Resources/Reference/MANUAL-CHARTS.md` state these rules for readers; combat (`Mechanics/Combat-and-Health/`), psychology (`F14`) and project systems reference these rules rather than duplicate them.

## Core resolution specification — audit items 2.1–2.6
Status: delegated working rules, subject to playtest. Owns universal resolution; combat, psychology and project-specific systems reference these rules rather than duplicate them.
### R01 Direct attribute checks
Use full effective attribute for uncertain raw capacity (STR lifting within plausible limits, CON resisting physical strain, WIL maintaining composure, PER noticing an immediate stimulus, DEX reflex, INT reasoning, PRE raw social presence). Use skill when learned technique materially determines outcome. No substitution merely to obtain higher target. GM determines applicability and stakes before roll. Apply difficulty and distinct contextual modifiers once, clamp 1–99; impossible and routine actions resolved without roll. Same degrees and opposed rules as skills. Example STR65 challenging -10 gives55; roll22 strong. Deception normally opposed by appropriate learned skill (pending 3.2), or PER for immediate observation; never automatically reveals truth. 
### R02 Assistance, retries and extended checks
One lead rolls; up to two relevant helpers each grant +5 if able to materially contribute, total +10. No helper roll for routine contribution; if independent risky task needed resolve separately, do not also award bonus for same contribution. Helpers share applicable consequences. No assistance where space, knowledge or circumstances prevent it. Example skill55 plus two helpers and difficult -20 gives45.
Retry only after changed circumstances, new information, new resources or meaningful additional time with a declared cost. No repeated identical rolls. Optional push: once per failed noncritical check, if plausible, declare extra risk and cost before rolling again at same target (or changed target only if justified); second failure incurs declared consequence, critical failure cannot be pushed. Original consequences already incurred remain; no push for instantaneous irreversible events or opposed checks unless new contest. No essential clue gated by retry.
Extended tasks: GM defines goal, prerequisites, lead skill, interval, progress target (3 simple, 6 substantial, 10 complex as defaults), deadline and consequences before work. Each interval consumes actual time/resources. Critical success +4 progress, exceptional +3, strong +2, standard +1, failure 0, critical failure 0 and declared setback (normally lose 1 accumulated progress, minimum0, or equivalent cost, not both by default). Finish at target; no overflow benefit unless specified. Stop/resume retains progress unless deterioration justified. No additional roll for same work interval; routine work may grant 1 progress per interval without roll. Project-specific time/material/quality tables remain item7.4. Example target6, strong2, failure0, exceptional3, standard1 completes after four intervals. Combined skills: select lead skill when one dominates; distinct sequential prerequisites use separate checks only when each has meaningful stakes; parallel contributors use assistance; if inseparable equally essential competencies use lower effective target, one roll. Never average to bypass prerequisites.
### R03 Difficulty and modifier handling
Add -30 severe between -20 difficult and -40 extreme. Full ladder +30 very easy,+20 easy,+10 favorable,0 standard,-10 challenging,-20 difficult,-30 severe,-40 extreme. Choose one difficulty for inherent task, add distinct situational modifiers (including applicable specialization, assistance, adaptation, attribute adjustment); do not double count. Clamp final target 1–99 only after sum. No universal extra modifier cap beyond specific limits and final clamp. Routine/impossible determined first.
### R04 Circumstance D20
Optional, GM declares before D100 only when an independent uncertainty matters (e.g. time, external interruption, collateral resource cost), not routine checks or every attack. Roll together if convenient or immediately after D100, independent dice. 1–3 major complication 15%; 4–7 minor 20%; 8–17 neutral 50%; 18–20 opportunity 15%. Declare plausible consequence categories before rolling; respect primary result, no arbitrary injury or automatic reversal. On failure opportunity may offer new information or alternative path, not retroactive success. If no plausible independent outcome, omit die. Example successful repair with minor complication consumes extra spare part if available; repair still succeeds. GM may omit throughout campaign. 
### R05 Psychological pressure
Remove separate D20 pressure die proposal. Use existing D100 attribute/skill resolution and dedicated stress/resilience records; no new universal die. Exact stress accumulation, thresholds, recovery and trauma remain item4.4, not resolved here.
### R06 Probability reference
For effective target T in 1–99, critical success 1%; exceptional max(0,floor(T/5)-1)%; strong max(0,floor(T/2)-max(1,floor(T/5)))%; standard T-max(1,floor(T/2))%; ordinary failure 99-T%; critical failure 1%. Highest category takes precedence. Success total T%. Example T=1: only critical success; T=99: 99% success, 1% critical failure. 
| T | Critical success | Exceptional | Strong | Standard | Failure | Critical failure |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 | 98 | 1 |
| 10 | 1 | 1 | 3 | 5 | 89 | 1 |
| 20 | 1 | 3 | 6 | 10 | 79 | 1 |
| 30 | 1 | 5 | 9 | 15 | 69 | 1 |
| 40 | 1 | 7 | 12 | 20 | 59 | 1 |
| 50 | 1 | 9 | 15 | 25 | 49 | 1 |
| 60 | 1 | 11 | 18 | 30 | 39 | 1 |
| 70 | 1 | 13 | 21 | 35 | 29 | 1 |
| 80 | 1 | 15 | 24 | 40 | 19 | 1 |
| 90 | 1 | 17 | 27 | 45 | 9 | 1 |
| 99 | 1 | 18 | 30 | 50 | 0 | 1 |
Difficulty example base60 targets 90/80/70/60/50/40/30/20 across ladder; each target is total success percentage. Opposed probabilities below enumerate all 10,000 independent D100 pairs, category then signed margin, tie status quo; both fail means neither achieves intended action. Relative-only contest may compare failed rolls separately, not counted as success here.
| A target | B target | A wins % | B wins % | Successful tie % | Both fail % |
|---:|---:|---:|---:|---:|---:|
| 30 | 30 | 25.35 | 25.35 | 0.30 | 49.00 |
| 30 | 60 | 18.74 | 53.11 | 0.15 | 28.00 |
| 50 | 50 | 37.25 | 37.25 | 0.50 | 25.00 |
| 60 | 40 | 50.32 | 25.46 | 0.22 | 24.00 |
| 75 | 75 | 46.50 | 46.50 | 0.75 | 6.25 |
| 90 | 50 | 72.63 | 22.12 | 0.25 | 5.00 |

D20 independent outcome probabilities above; joint probability multiply, e.g. target60 success and major complication 0.60×0.15=9%. Probability enumeration is mathematical verification, not playtest. Test boundaries 1/99, overlapping modifiers, retries, helper limits, both-fail contests and project interruption.
