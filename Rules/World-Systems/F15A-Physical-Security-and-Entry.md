# F15A — Physical Security and Entry

Fictional tabletop reference. Companion to F15 (investigation and evidence), R02 (extended tasks), R03 (difficulty) and R04 (circumstance D20). **Status: mixed approval. Stage 1 task scope and retention of existing skills and competencies are owner-approved; detailed security grades, intervals, response values and other granular procedures remain proposed, playtest required.** This is the procedure for getting past locks, alarms, guards and walls in the game. It is an abstraction for storytelling. It describes no real lock, alarm or building system, gives no technical method, and implies nothing about real-world security.

It adds no new die, pool or track. It uses D100 checks, the R03 ladder, R02 extended tasks and the optional R04 circumstance die. The one new idea is a short **security grade** scale that tells the GM which difficulty, progress target and response to use.

**Marking.** *(P)* marks a new number or judgment call. Section 8 lists them.

## 1. Principles

- **Never a dead end.** Information the players need is never reachable only through a barrier (F15 clue rules). A barrier can cost time, noise, tools or trust; it cannot end the case.
- **Many ways in.** Every barrier can be passed by skill, by force, by a key or code obtained another way, by social pretext, or by going around. The GM declares the available routes before the attempt.
- **Consequences, not punishment.** A failed attempt costs something declared in advance. Characters are never hurt by a failed lock check; harm comes from the situation (a guard, a fall) under F12 and F13.
- **Law and conscience are separate from mechanics.** Whether a character *may* enter is F16A. This file says whether they *can*.

## 2. The three parts of any security situation

| Part | Question | Examples |
|---|---|---|
| **Barrier** | What physically stands in the way? | Door, lock, window, fence, safe, vault |
| **Detection** | Who or what notices an attempt? | Alarm, camera, guard, dog, neighbor, logbook |
| **Response** | What happens once something notices, and how fast? | Siren only, owner phoned, guard patrol, police dispatch |

A situation can have any combination. An unlocked shed has none; a records office has all three.

## 3. Security grades *(P)*

A **grade** (0 to 4) sums up how serious the barrier is. The GM chooses it from the fiction.

| Grade | Typical barrier (generic) | Bypass difficulty | Progress target (R02) | Interval | Tools needed |
|---:|---|---|---:|---|---|
| 0 Casual | Interior latch, simple padlock, unlatched window | Routine with the right tool and time; otherwise favorable (+10) | n/a | n/a | Any improvised tool |
| 1 Residential | Ordinary house or storage lock, basic latch | Standard (0) | 3 | 1 minute | Lock pick set (EQ-052) or equivalent |
| 2 Commercial | Business entry, cabinet lock, simple access reader | Challenging (−10) | 6 | 1 minute | Lock pick set and a second tool, or a specialist kit |
| 3 Institutional | Controlled-access door, monitored lock, evidence locker | Difficult (−20) | 6 | 5 minutes | Specialist kit; electronic work needs Electronics tools |
| 4 Vault-class | Vault, hardened server room door, secure archive | Severe (−30) | 10 | 10 minutes | Specialist kit and a long uninterrupted stretch |

A character without the right tools takes **−20**; if the tools are plainly absent (no way to touch the mechanism), it is infeasible. Improvised force is covered in section 6.

## 4. Getting past a barrier

1. **Look first.** A Search or Surveillance check, or a plain description, reveals the obvious barrier, any visible alarm and the likely grade. Hidden detection needs a Search check; a failure means the character does not know, not that it is not there.
2. **Pick the route.** The GM names the routes that could work.
3. **Resolve the route.**
   - **Mechanical bypass** (locks, latches, hinges): **Mechanics** (INT). The catalogue also lists Streetwise for the lock pick set (EQ-052); a character may use whichever is higher, since that is what the existing equipment entry says.
   - **Electronic bypass** (readers, keypads, sensors, wired alarms): **Electronics** (INT).
   - **Moving unseen** past a guard, camera field or doorway watcher: **Stealth** (DEX) against Search, as F11 4.2 sets.
   - **Climbing or forcing**: **Athletics** (STR); see section 6.
   - **A pretext, key or code obtained another way**: F16 social checks, or an F15 investigation route. A key in a pocket is not a check.
4. **Treat it as an R02 extended task** with the progress target, interval and difficulty from the grade table (grade 0 is routine and needs no target; if it is not routine, use the favorable (+10) check as one roll). Each interval is one D100 check; progress follows R02 (critical success +4, exceptional +3, strong +2, standard +1, failure 0, critical failure 0 and a setback). Routine work grants 1 progress per interval without a roll if the grade is 0 and the circumstances are calm. Helpers follow R02 (F11A Help), at most +10 total.
5. **Time passes.** The F11 clock advances by the intervals actually used. Rushing means a harder difficulty, declared before rolling (a dropped interval costs −10 or more, never impossible by itself).

**Critical failure** on a bypass check is a declared setback: the mechanism is jammed (the grade rises by one for further attempts by that method) or a tool is spoiled (one use consumed from the kit). Pushing (R02) works as written and is the way to keep trying a jammed mechanism: the second failure costs the declared consequence.

## 5. Detection and response

When the party is entering a situation with detection, the GM chooses **detection** and **response** from the tables and declares them before the attempt (R02 requires consequences stated up front).

| Detection | What notices | Defeating it |
|---|---|---|
| **None** | Nothing | n/a |
| **Casual** | Neighbors, a distant guard, a barking dog | Stealth against Search; waiting for a quiet moment |
| **Local alarm** | A siren or bell that carries to anyone nearby | Electronics, standard to challenging, one interval to silence or bypass |
| **Monitored alarm** | A signal sent to a remote service | Electronics, challenging to difficult; or cut power or the link, which is itself an event the service may notice |
| **Active watch** | A guard or camera operator who may be looking | Stealth opposed by Search; the watcher gets a reaction each round |

| Response | Arrives in *(P)* | Notes |
|---|---|---|
| **Siren only** | none | Nearby people are alerted; no one is coming |
| **Owner or neighbor** | 10 to 20 minutes | May come to look rather than to intervene |
| **Security patrol** | 8 to 15 minutes | Arrives armed only if the fiction says so |
| **On-site guards** | 2 to 5 minutes | Already inside the compound |
| **Police or emergency dispatch** | 10 to 20 minutes in populated areas, much longer or never in remote or collapsed areas | Era and setting matter (F19, F24); in Dead Zone settings there is often no dispatch at all |

**Triggering.** Detection is tripped by (a) a declared failure of the check that was meant to defeat it, (b) an R04 circumstance roll of 1 to 3 (major complication) when the GM has declared a die for the scene, or (c) a critical failure on any check made while inside its reach. A minor complication (4 to 7) costs extra time, a tool use, or a delay of one interval. Nothing is tripped by a success. The R04 die is optional and the GM may omit it (R04).

## 6. Forcing and breaching *(P)*

When a character breaks something instead of bypassing it:

| Barrier | Check | Progress target | Noise | Notes |
|---|---|---:|---|---|
| Door or hasp, light | STR attribute check, challenging (−10) | 3 | Loud | Crowbar (EQ-034) removes the penalty |
| Door or hasp, reinforced | STR attribute check, difficult (−20) | 6 | Loud | Crowbar helps; bolt cutters (EQ-043) for chains and padlocks, routine |
| Chain or padlock | Routine with bolt cutters; otherwise difficult (−20) | 3 | Moderate | |
| Window, ordinary glass | Routine with a tool; STR otherwise | 1 | Moderate | Glass cuts the unwary: environmental harm (F13), Low profile, on a critical failure |
| Wall, safe or vault | Infeasible without demolition or heavy tools | n/a | Very loud | Demolition is abstract area effect (F12B); no technical method |

Breaching is always **loud**: every interval counts as noise, and Casual detection is tripped without a roll. It never spoils the barrier's grade. It is faster and unsubtle.

## 7. Worked example

A character in a rural county office needs a records cabinet (grade 2, challenging −10, target 6, interval 1 minute, lock pick set) in a building with a **local alarm** and an **owner** who lives a few minutes away. Mechanics is 55, so the target is 55 − 10 = 45 (a friend watching the street is not a contribution to the check and gives no bonus). Rolls: strong (+2), standard (+1), failure (0), standard (+1), strong (+2): progress 6 in five intervals, five minutes. The GM did not call for an R04 die, so no alarm sounded. The character took five minutes and there is no clue gated behind the cabinet because the same record is available from the clerk if asked politely (F15).

## 8. Judgment-call register

1. The five-step security grade scale (0 to 4) and its mapping to R03 difficulty, R02 progress targets and intervals.
2. Historical proposal: using Mechanics or Streetwise (the higher) for mechanical bypass. The approved Stage 1 task-scope ruling below governs; EQ-052 alternative-skill concordance remains unresolved. No new skill.
3. **Owner-approved Stage 1:** retain existing general skills and competencies; descriptive security scope labels are not new purchasable specializations. F09 governs applicability and nonstacking.
4. −20 for missing tools; −10 or more for rushing.
5. Response times by type (10 to 20, 8 to 15, 2 to 5 minutes; none in Dead Zone settings).
6. Breaching table: STR attribute difficulties and progress targets.
7. Critical failure setback: grade rises by one or a tool use is lost.

## 9. Acceptance

`tests/block1-reference.test.mjs` checks the grade table for monotonic difficulty and targets, that a grade 0 barrier needs no roll in calm conditions, and the R02 extended-task completion for the worked example. Not playtested; F36 must test whether the intervals are tedious and whether non-lockpicking characters have real options.

## Stage 1 owner ruling
Use Mechanics for mechanical systems, Electronics for physical electronic systems, Computing for software authorization, Search for observable inspection, Surveillance for monitoring, Research for risk evaluation, Leadership for protective-service coordination and Resource Management for contracted resources and administration. Select by actual task, not highest percentage. Existing EQ-052 alternative-skill wording is a separate unresolved equipment concordance question; this scope ruling does not silently change it. Existing professional competencies P-045–P-050 and P-105–P-106 retain their catalogue scopes, prerequisites and governing skills. P-046 clearance administration remains Research. No new skill, competency ID or bonus. Authorization remains separate from ability. Detailed grade values and other granular numerical proposals remain subject to their existing review status.
