# F15B — Technology Intrusion

Fictional tabletop reference. Companion to F15A (physical security), F15 (investigation), R02 (extended tasks), R03 (difficulty), R04 (circumstance D20) and the Computing, Electronics and Communications skills. **Status: mixed approval. The Stage 1 three-state alert scope and fictional causality are owner-approved; detailed grade values, intervals, numerical alert effects and other granular procedures remain proposed, playtest required.** This is the procedure for getting into, reading, changing or shutting down a computer system, a radio network or an electronic control in the game. It is a storytelling abstraction. It names no real software, vulnerability or technique, contains no instructions, and implies nothing about real-world computer systems.

It adds no die, pool or track beyond one three-step **alert** marker. Everything else is D100 checks, R02 extended tasks, the R03 ladder and the optional R04 die.

**Marking.** *(P)* marks a new number or judgment call. Section 9 lists them.

## 1. Principles

- **Fiction first.** The GM decides what the system is, what is on it and what a character can reach. The mechanics decide *whether and how fast*, not what the system contains.
- **No dead ends.** Information the players need is never reachable only by getting into a system (F15 clue rules). A system can cost time, trace and trust; it cannot end the case.
- **Many ways in.** Every system can be reached by skill, by obtaining a credential another way (F16 or an F15 route), by physical access (F15A), or by going around it.
- **Skill matters, gear matters, setting matters.** Dead Zone settings often have no network at all; Signal Lost settings have degraded ones. A local machine with no connection can only be reached in person.
- **Authorization and law are separate.** Whether a character *may* is F16A. This file says whether they *can*.

## 2. Skills

| Task | Skill | Governing |
|---|---|---|
| Working inside a system, files, accounts, programs | **Computing** | INT |
| Hardware, controllers, sensors, physical attacks on a device | **Electronics** | INT |
| Radio and wired communications links, signals | **Communications** | INT |
| Spotting, tracing or defending against an intrusion | **Computing**, or the restricted competency Cybersecurity operations (P-105) | INT |
| Getting someone to hand over a credential or open a door | **Persuasion**, **Deception** or **Streetwise** (F16) | PRE or PER |

Cybersecurity operations (P-105) and digital incident response are professional competencies in SKILL-NOTES. They are **defensive and authorized**; they describe how a trained person finds and reports faults. In this procedure they let a character recognize and trace an intrusion and *reduce* a system's alert (section 6); they do not change the difficulty of getting in.

## 3. System grades *(P)*

A **grade** (0 to 4) describes how well a system resists. The GM chooses it from the fiction.

| Grade | Typical system (generic) | Access difficulty | Progress target (R02) | Interval | Examples of what it protects |
|---:|---|---|---:|---|---|
| 0 Open | Unprotected device, shared account, default settings | Routine with time; otherwise favorable (+10) | n/a | n/a | A family computer, a hobbyist radio relay |
| 1 Consumer | Ordinary password and basic protections | Standard (0) | 3 | 10 minutes | A personal laptop, a small shop's records |
| 2 Business | Managed accounts, logging, a part-time administrator | Challenging (−10) | 6 | 10 minutes | A contractor's depot, a clinic, a county office |
| 3 Institutional | Monitored, layered, staffed administrators | Difficult (−20) | 6 | 30 minutes | Utility control rooms, hospital systems, emergency-alert servers |
| 4 Hardened | Isolated, audited, response plans | Severe (−30) | 10 | 1 hour | National or critical systems, high-value archives |

An **air-gapped** system (one with no connection) cannot be reached except at the machine: the character first needs physical access (F15A). A **dead network** (setting outage) has no remote route at all.

## 4. The attempt

An intrusion has up to four stages. Not every attempt uses all of them. The GM names the stages that apply before play.

| Stage | What it means | How it resolves |
|---|---|---|
| **1. Reach** | Find a path: network connection, physical port, radio link, or a credential | Search, Research, Streetwise or an F15 route; no skill roll if the fiction hands it over. If the system is air-gapped, F15A first. |
| **2. Foothold** | Get past the system's resistance and onto it | R02 extended task: **Computing** or **Electronics** at the grade's difficulty, progress target and interval. |
| **3. Objective** | Do the thing: read a file, alter a record, trigger a control, shut a device down | One check at the system's difficulty for a simple objective; an R02 extended task at half the target (rounded up) for a complex one. |
| **4. Cover** | Leave no trace, or as little as possible | One **Computing** check, standard to challenging (the GM's choice by how thorough the system's logging is). Failure leaves evidence (section 7). |

Progress follows R02: critical success +4, exceptional +3, strong +2, standard +1, failure 0, critical failure 0 and a setback. Helpers follow R02 (F11A Help). A grade 0 system needs no roll in calm conditions.

Each interval costs **real fictional time**. The F11 clock advances by the intervals used. A character who does not have the time can try to rush: −10 or worse, declared before the roll.

## 5. Alert *(P)*

The one new marker is the system's **alert**, tracked per system by the GM:

| Alert | Meaning | Effect |
|---|---|---|
| **Quiet** | No one has noticed | None |
| **Noticed** | An administrator or automated tool has seen something odd | The next foothold or objective check takes −10; a defender may begin to respond |
| **Locked down** | The system has cut access and called for help | The character is out; a new foothold needs a changed approach (a different credential, physical access or waiting out the lockdown) |

The alert rises one step when (a) a foothold or objective check is an ordinary failure *and* the system has active monitoring (grade 3 or 4, or a grade 2 with an administrator on duty), (b) any check is a critical failure, or (c) an R04 circumstance roll of 1 to 3 comes up during the intrusion (when the GM has declared a die for the scene). It does not rise on a success. Failures against a system with no active monitoring cost time but not alert.

**Defender response** follows the alert: *Noticed* means a response in 30 minutes to a few hours; *Locked down* means a response in minutes if someone is on duty, or by the next shift if not. Remote, collapsed or understaffed settings stretch these times (F19, F24).

## 6. Defense and recovery *(P)*

A character on the defending side (an administrator, responder or technician) uses the same checks:

- **Notice**: Computing, challenging for a monitored system, standard when the intrusion is blunt, to realize something happened.
- **Trace**: R02 extended task, Computing or P-105, target 3 at grade 1 to 2 systems, target 6 at 3 to 4. Success identifies the access path and roughly when; it does not identify a person without further F15 work.
- **Reduce alert**: a successful check by a defender with the right authority and tools moves the alert back one step; a standard success restores *Noticed* to *Quiet* once the cause is understood, and a *Locked down* system returns to *Noticed* after the cause is resolved, usually at least an hour later.
- **Recover**: restoring altered records or controls uses the same grade difficulty; the target is the same as the intrusion's progress target.

## 7. Evidence and consequences

Intrusions leave traces. Whether anyone finds them depends on what logs the system keeps and who looks.

- A failed **Cover** check, or a *Noticed* or *Locked down* alert, leaves a record that a later F15 forensics search (Forensics or Computing) can find. A clean Cover check leaves a record only a deliberate, careful examination (Forensics, challenging) will find.
- Altering the world through a system (a door opens, an alert sounds, power fails) has real consequences handled by the system that owns them: F12B for vehicles and area effects, F13 for injuries, F24 for world events. The player decides what the character does; the dice decide whether it works.
- Law and reputation: F16A.

## 8. Worked example

A character with Computing 60 and a helper (+5) tries to read a contractor's depot records (grade 2 business system, challenging −10, target 6, 10-minute intervals). Target: 60 − 10 + 5 = 55. The system's administrator is not on shift, so there is no active monitoring. Rolls: standard (+1), failure (0, no alert because there is no monitoring), strong (+2), standard (+1), standard (+1), standard (+1): progress 6 after six intervals, one hour. The objective is simple (read one file): one check at 55. A Cover check at standard 60 succeeds. The GM notes the clue the same fact is also available from the junior employee if asked fairly (F15), so the intrusion saved time and risk, but was not the only route.

## 9. Judgment-call register

1. The system-grade scale (0 to 4), its R03 mapping, R02 targets and intervals.
2. The four stages, and half the target for complex objectives.
3. The three-step alert marker and what raises it (monitored failure, critical failure, R04 major complication).
4. Alert effects: −10 at *Noticed*, locked out at *Locked down*; defender response times.
5. Defensive checks: notice, trace targets, reducing alert, recovery.
6. Cybersecurity operations (P-105) is defensive here: it helps trace and reduce alert and does not change difficulty of getting in.
7. Evidence rule: failed Cover leaves findable records; clean Cover needs a careful challenging search.
8. Air-gapped and dead-network exclusions.

## 10. Acceptance

`tests/block1-reference.test.mjs` checks the grade table for monotonic difficulty and targets, the alert state machine (monitoring requirement, critical failure, R04 trigger, no rise on success) and the worked-example progress. Not playtested; F36 must test whether the alert step is useful, whether defenders have meaningful play, and whether the long intervals bore the table.

## Stage 1 owner ruling — alert scope
Retain Quiet, Noticed and Locked down as the only three alert states. A transition requires a plausible fictional detection or institutional response; a failed check alone does not establish detection where no relevant monitoring, witness or response exists. Resolve one event once, not separate duplicate site and system escalation for the same consequence. Record the actual scope and available response; no new alert pool or universal response timetable. Existing numerical effects and detailed grade/interval proposals remain at their existing review status. P-105 and P-106 remain authorized defensive competencies; F09 governs their use and nonstacking.
