# F28 Complexity and Optional Rules

Canonical DESIGN-NOTES F28; delegated working foundation. Existing approved decisions preserved.

## Presets
Quick Start guided subset; Casual simplified tracking; Standard default complete core; Advanced detailed records; Simulation optional granular accounting; Custom independent subsystem choices. Presets select detail, not separate character systems. Core resolution, agency, continuity and authoritative records remain enabled or explicitly replaced by compatible alternative. Disabled modules generate no new effects; historical consequences persist.
## Configuration matrix
| Subsystem | Standard | Advanced | Simulation |
|---|---|---|---|
| Injury | Primary condition | Individual conditions | Care capacity |
| Food | Abstract rations | Quantity/expiry | Detailed resource flows |
| Agriculture | Harvest | Yield/season | Soil/pest records |
| Equipment | Condition | Maintenance | Components |
| Investigation | Clues | Reliability/custody | Procedure |
| Settlement | Stocks/projects | Labor/capacity | Infrastructure flows |
Quick Start/Casual simplify presentation without changing approved core arithmetic. Optional rules declare ID, purpose, applicability, dependencies, incompatibilities, inputs, procedure, modifiers, outcomes, example, GM guidance, references and conversion.
## Changes
GM previews dependency closure and affected records, obtains table agreement where agency/tone changes, snapshots, applies at meaningful boundary, records migration. Preserve HP, stress, skills, CDR, clock, stock and historical conditions; never reset to gain benefits. When detail increases, unknown historical fields stay unknown or GM explicitly establishes baseline; decreasing detail archives rather than deletes. Example disabling detailed spoilage stops future module events but does not restore lost stock. F36 tests workload and accessibility; no automatic numerical changes.

## Initial dedicated reference verification (2026-11-26)

`tests/f28-complexity-reference.test.mjs` adds ten passing equivalent-JavaScript reference fixtures covering the six named presets, six subsystem detail rows, approval before switching, HP/stress/skills/CDR/time/stock/condition continuity, history retention and no invented historical detail. The preset detail numbers in the test are **ordinal fixture labels** for Standard/Advanced/Simulation presentation levels, not gameplay modifiers, difficulty adjustments or newly approved rules. Quick Start, Casual and Custom are included as named presets, but their individual configuration closure is not yet modeled. The simple archived-preset record is a reference example, not a production migration format.

**Open acceptance gates:** actual optional-rule dependency/incompatibility closure, Custom independent module configuration, preview of affected entities, durable snapshots and atomic rollback, migration at meaningful campaign boundaries, inactive module event suppression, F27 campaign-layer precedence, full Node CI, F36 workload/accessibility and human tabletop testing. F28 remains in dedicated reference verification.

## Advanced dedicated reference verification and F29 handoff (2026-11-26)

`tests/f28-complexity-advanced-reference.test.mjs` adds ten passing equivalent-JavaScript reference fixtures (20 dedicated F28 cases total) for Custom preset dependency closure, incompatibility and unknown-rule rejection, independent subsystem selection, table-approved meaningful-boundary changes, no partial mutation on failed validation, prechange snapshots, disabled-module event suppression, historical loss retention and unknown field preservation. The test's `detail-food`, `food-expiry`, `fast-food` and `maintenance` IDs are **synthetic fixture identifiers**, not newly approved canonical module IDs or mandatory dependencies.

**Disposition:** F28 is conditionally passed at dedicated reference level. The fixture models a single prevalidated transition and a memory snapshot; it does not certify persistent rollback, dependency-safe disabling of already scheduled F24 events, complete F27 layer resolution, automatic conversion of existing records or player accessibility. Quick Start and Casual remain presentation simplifications with unchanged core arithmetic; Custom permits independent choices subject to declared dependencies and incompatibilities. Historical loss and consequences remain authoritative even when optional tracking is disabled.

**Remaining gates:** real optional-rule manifests and versioned dependencies, F27/F31 production integration, atomic durable migrations and audit, pre-existing event lifecycle, preset workload measurement, full Node CI and F36 human playtesting. F29 presentation work must consume effective campaign configuration without creating new gameplay calculations or making optional detail mandatory.

## Quick-Start publishing interpretation (2026-12-06; no mechanical changes)
The six-row matrix above describes **examples** of increasing detail from Standard to Advanced to Simulation; it is not an exhaustive list of all Blackbox Protocol systems or a complete settings table for Quick Start, Casual or Custom. A publication using Quick Start introduces only the core subsystems needed to play its guided scenarios, using their approved numbers, core D100 arithmetic and existing character records. Simplifying instructions, reference charts or tracking must not silently disable essential rules or overwrite approved injury, stress, evidence, equipment, time or advancement consequences. Optional detail is identified by its authoritative rule ID, not inferred from a matrix cell. F28A Resolve is an optional concept with proposed numerical procedures, not an automatic Quick-Start resource; F28B tone/lethality choices remain separate from the complexity preset and do not authorize unapproved optional mechanics. For the two Quick-Start handbooks, see [their shared publication program](../../Publications/Quick-Start-Rules/QUICK-START-RULES.md).

A complete six-preset cross-subsystem mapping would be a distinct, reviewed extension to F28. Any such expansion must enumerate actual approved modules and explicit dependencies, clarify unsupported/irrelevant cases and validate conversion without altering authoritative mechanics. Do not interpret absence from the illustrative matrix as omission from the game.

## Six-preset subsystem coverage register — 2026-12-06

**Draft configuration expansion for owner review; no new mechanical approvals.** This register covers the gameplay families in the current Rules/README.md index, including its later expansion entries. The original six-row detail matrix remains authoritative within its stated scope. This register does not establish additional numerical settings or claim exhaustive individual module closure.

Guided core means teach the existing required procedure; Core means retain all applicable approved requirements. Approved detail means only explicitly authorized optional procedures at the relevant level; where no such assignment exists, retain Core and flag the assignment unresolved rather than infer it. If relevant means scenario/era applicability, not permission to waive consequences. Independent means separate Session Zero selection, not a complexity-derived risk change. Custom preserves mandatory core and checks F27/F28 dependencies. Proposed procedures are excluded from every official preset until separately approved. Existing six-row detail selections continue to apply where relevant, subject to owning-rule approval boundaries.

| Subsystem | Owner | Quick Start | Casual | Standard | Advanced | Simulation | Custom |
|---|---|---|---|---|---|---|---|
| Creation, occupations, skills | F07–F09 | Guided core | Core | Core | Core + approved detail | Core + approved detail | Core + compatible options |
| Identity, age, succession, languages | F07A/B | Guided core | Core | Core | Core + approved detail | Core + approved detail | Core + compatible options |
| Advancement, training, competencies, downtime | F10–F10C | Guided core | Core | Core | Core + approved detail | Core + approved detail | Core + compatible options |
| Resolution, assistance, push, circumstances | R01–R06 | Guided core | Core | Core | Core + approved detail | Core + approved detail | Core + compatible options |
| Time, actions, initiative | F11/F11A | Guided core | Core | Core | Core + approved detail | Core + approved detail | Core + compatible options |
| Combat, weapons, armor, vehicles, NPC groups | F12–F12C | Guided core | Core | Core | Core + approved detail | Core + approved detail | Core + compatible options |
| Harm, treatment, recovery, mortality | F13/F07A/F28B | Guided core | Core | Core | Core + approved detail | Core + approved detail | Core + compatible options |
| Psychology and pressure | F14/F14A | Guided core | Core | Core | Core + approved detail | Core + approved detail | Core + compatible options |
| Investigation and evidence | F15 | Guided if relevant | Core if relevant | Core if relevant | Core + approved detail if relevant | Core + approved detail if relevant | Compatible options if relevant |
| Security, technology, infiltration | F15A–C | Guided if relevant | Core if relevant | Core if relevant | Core + approved detail if relevant | Core + approved detail if relevant | Compatible options if relevant |
| Social, reputation, law | F16/F16A | Guided if relevant | Core if relevant | Core if relevant | Core + approved detail if relevant | Core + approved detail if relevant | Compatible options if relevant |
| Equipment, ammunition, inventory, encumbrance | F17/F17A | Guided if relevant | Core if relevant | Core if relevant | Core + approved detail if relevant | Core + approved detail if relevant | Compatible options if relevant |
| Commerce, income, banking, financing | F18–F18B | Guided if relevant | Core if relevant | Core if relevant | Core + approved detail if relevant | Core + approved detail if relevant | Compatible options if relevant |
| Travel, mounts, environment, exploration | F19–F19D | Guided if relevant | Core if relevant | Core if relevant | Core + approved detail if relevant | Core + approved detail if relevant | Compatible options if relevant |
| Food, water, deprivation, disease | F20/F20A | Guided if relevant | Core if relevant | Core if relevant | Core + approved detail if relevant | Core + approved detail if relevant | Compatible options if relevant |
| Crafting, repairs, manufacturing | F21 | Guided if relevant | Core if relevant | Core if relevant | Core + approved detail if relevant | Core + approved detail if relevant | Compatible options if relevant |
| Construction, agriculture, settlements, property | F22/F22A/F20 | Guided if relevant | Core if relevant | Core if relevant | Core + approved detail if relevant | Core + approved detail if relevant | Compatible options if relevant |
| Factions, allies, hirelings | F23/F23A | Guided if relevant | Core if relevant | Core if relevant | Core + approved detail if relevant | Core + approved detail if relevant | Compatible options if relevant |
| Persistent world, events | F24 | Guided if relevant | Core if relevant | Core if relevant | Core + approved detail if relevant | Core + approved detail if relevant | Compatible options if relevant |
| Anomalies | F25 | Opt-in | Opt-in | Opt-in | Opt-in | Opt-in | Opt-in |
| Adventure, campaign, era continuity | F02/F26 | Guided if relevant | Core if relevant | Core if relevant | Core + approved detail if relevant | Core + approved detail if relevant | Compatible options if relevant |
| Homebrew and configuration | F27/F28 | Guided if relevant | Core if relevant | Core if relevant | Core + approved detail if relevant | Core + approved detail if relevant | Compatible options if relevant |
| Resolve | F28A | Off | Off | Off | Off | Off | Optional; proposed procedures excluded |
| Tone and lethality | F28B | Independent | Independent | Independent | Independent | Independent | Independent |

### Remaining configuration closure
For each owner, enumerate actual optional module IDs, approved preset assignments, applicability, required records, dependencies, incompatibilities and migration effects. Unassigned options remain unassigned; no automatic activation. Validate each assignment against the owning rule and dated approval before software consumption. This coverage register is not yet an executable preset manifest or a completed exhaustive module matrix.


## F28.1 — Character systems reconciliation (2026-12-06)
Source review: F07.1, F07.2–12, F07A/B, F08, F09/B, F10/A/B/C on main. This detailed mapping supersedes the generic character-family rows above. Guided means presentation only; all applicable approved rules and records remain intact. P means proposed and not activated by any official preset. Optional means a documented choice, not automatic activation.

| Procedure / owner | Quick Start | Casual | Standard | Advanced | Simulation | Custom |
|---|---|---|---|---|---|---|
| F07 creation and validation | Guided or validated pregen | Guided | Full | Full | Full | Full; authorized campaign restrictions |
| F07A starting age | Standard | Standard | Standard | Standard | Standard | Standard |
| F08 occupations and grants | Guided selection | Full | Full | Full | Full | Authorized catalogue choices |
| F09 skills, competencies, specializations | Guided | Full | Full | Full | Full | Full |
| F10 skill and attribute advancement; F10B approved checkpoints | When earned | Same | Same | Same | Same | Same |
| F09/F10/F10C training and assessment | When undertaken | Same | Same | Same | Same | Same |
| F10 era adaptation and career history | When applicable | Same | Same | Same | Same | Same |
| F10 disuse review | Off | Off | Off | Optional | Optional | Optional Advanced/Simulation detail |
| F07A identity prompts | Optional narrative | Optional narrative | Optional narrative | Optional narrative | Optional narrative | Optional narrative |
| F07A mortality alternatives | Independent | Independent | Independent | Independent | Independent | Independent |
| F07A long-campaign aging and detailed succession procedures | P | P | P | P | P | P |
| F07B language calibration and detailed procedure | P | P | P | P | P | P |
| F09B skill examples | P | P | P | P | P | P |
| F10A detailed downtime/objective procedures | P | P | P | P | P | P |
| F10B proposed evidence reuse and detailed ledger fields; F10 correction addendum | P | P | P | P | P | P |

**Required records and dependencies.** F07: ruleset/era, identity, age and elected trade, seven attributes totaling 350 (15–80 at creation), derived statistics, allocation provenance, occupation IDs and qualifications, grants, skills, competencies, specializations, resources and validation. F08/F09: occupation and competency catalogue IDs, prerequisite or scoped approved equivalency evidence, acquisition route, level, costs and grant provenance. Preserve era-specific occupation budgets BP100/SL80/DZ60 and personal competency budgets BP10/SL15/DZ20; secondary background and personal skill allocations follow F07/F08. No preset grants fresh creation points on transition. Starting funds BP $2,500 total; SL/DZ placeholders are not defaults. F07A age trade is a player choice within standard creation, including the age-50+ one-skill 25-point exception within the 100-point personal pool and 85 ceiling. F09 underlying skill base is floor(attribute/2), creation cap85, advancement cap99; no global CDR gate.

F10/F10C: retain underlying values, eligible marks, actual hours, nonstacking credit mode (1/1.25/1.5/1.75/2), effective hours, project target, prerequisites, slots, evidence, assessment and earned CDR. Intensive requires preapproval and qualified supervision/resources. CDR is earned only on approved completion and affects extra learning slots, not level eligibility. F11 supplies elapsed time; no duplicate credit. F10B approved 20-active-hour monthly floor, 30-day sustained development, skill-before-attribute order and consecutive nominations apply unchanged. Proposed detailed ledger schema and failed-check evidence reuse restriction are not ratified here. Disuse review after six months is optional Advanced/Simulation contextual unfamiliarity, with optional -5 contextual penalty; never underlying skill loss. Custom may select that existing detail, not invent a new penalty.

F07A Gentle/No death selections depend on F13/F28B and recorded preplay agreement; detailed F13A lingering injury remains proposed. Language belongs on the printed sheet by owner ruling; do not turn provisional language hours or ratings into approved numerical rules. F10A scope approval is not procedure approval; ordinary activities still use existing F10/F11/F16–F24 owners. No objective reward, XP or additional learning pool.

**Continuity:** retain character identity, attributes, skills, competencies, CDR, hours, qualifications, resources, career history and applicable deficits on preset changes; disabling disuse ends future optional reviews, not historical facts. Guided pregens transfer without recreation. No mandatory new numerical setting is introduced. The one-for-one occupation alternative rule is retained at its F07 owner; unresolved EQ-052 publication wording is not resolved by this matrix. Human workload/playtest and production manifest integration remain separate gates.

## F28.2 — Resolution, time, combat, health and pressure configuration

Source authority: [R01–R06](../../Development/DESIGN-NOTES.md#core-resolution-specification--audit-items-2126), F11/F11A, F12–F12C, F13/F13A and F14/F14A. This is a configuration reconciliation, not a new mechanical approval. Guided means teach the same applicable rule in scenario context; compact means reduce record presentation, never suppress a consequential effect. Custom selects compatible detail independently, retaining the core floor. Where an owner has no explicit preset assignment, the existing core procedure remains applicable; optional selections are not automatically enabled.

| Procedure / owner | Quick Start | Casual | Standard | Advanced | Simulation | Custom |
|---|---|---|---|---|---|---|
| R01/R03/R06 checks, difficulty, degrees, opposition | Guided | Compact | Core | Core | Core | Mandatory core |
| R02 assistance, retries, combined skills | Guided | Compact | Core | Core | Core | Mandatory core |
| R02 extended tasks | Guided when relevant | Compact progress | Core progress | Detailed intervals | Detailed resource/time ledger | Core progress; compatible records |
| R02 push | Explicit optional choice | Same | Same | Same | Same | Independent opt-in |
| R04 circumstance D20 | Explicit optional choice | Same | Same | Same | Same | Independent opt-in |
| R05 pressure die | Excluded | Excluded | Excluded | Excluded | Excluded | Excluded from canon |
| F11 clock, deadlines, concurrency | Guided elapsed blocks | Compact blocks | Calendar and meaningful blocks | Individual schedules and interruptions | Event/resource ledger | Core clock; independent detail |
| F11 action budget and initiative | Guided; quick initiative option available | Compact; quick option available | Rolled initiative default | Rolled default | Rolled default | Core budget; explicit quick option |
| F11 surprise, delay/ready, joiners; F11A proposed additions | Provisional only | Provisional only | Provisional only | Provisional only | Provisional only | Explicit authorized playtest only |
| F12 attacks, defense, grappling, chases, harm | Guided when relevant | Compact | Core | Core | Core | Mandatory when applicable |
| F12/F12A range and ammunition | Abstract bands and encounter uses | Same | Same | Distance detail; defined capacity/load costs | Advanced plus resource ledger | Compatible abstract or detailed accounting |
| F12/F12A armor, rapid fire | Guided when relevant | Compact | Core | Core | Core | Core; equipment prerequisites |
| F12 functional objectives | Not default | Not default | Not default | Available | Available | Explicit compatible selection |
| F12 equipment wear | No granular ledger | Same | Condition record | Detailed condition | Explicit wear events and resource records | Independent compatible detail |
| F12B conditions, area effects, vehicle combat | Guided if relevant | Compact | Core if relevant | Detailed conditions | Detailed records | Core effects when applicable |
| F12C minor NPCs and NPC Groups | Available GM abstraction | Available | Available | Available | Available | Independent GM selection |
| F12C force clashes | Optional provisional use | Same | Same | Same | Same | Explicit opt-in |
| F13 HP, severity, stability, deterioration, consciousness | Guided | Compact | HP and primary condition | Individual injury records | Advanced plus care capacity | Core outcomes; independent records |
| F13 exposure, falls, recovery, stamina | Guided if relevant | Compact | Core | Detailed care/rest records | Provider, supply and time ledger | Core outcomes; compatible detail |
| F13A lingering injuries | Proposed; off | Off | Off | Off | Off | Authorized playtest only |
| F14 stress, resilience, bands, recovery | Guided | Compact | Stress and current band | Distinct event records | Longitudinal records and support availability | Core outcomes; compatible detail |
| F14 persistent pressure conditions | Not default | Not default | Not default | Player/GM agreement | Player/GM agreement plus longitudinal detail | Explicit agreement |
| F14A pressure examples | Proposed reference | Same | Same | Same | Same | Reference only; no new mechanics |
| F07A mortality alternatives / F28B tone and lethality | Independent | Independent | Independent | Independent | Independent | Independent |

### Invariants and dependencies

- R01–R06: routine/impossible before dice; one lead check, full effective attribute for raw capacity, relevant skill for learned technique; one inherent difficulty, distinct modifiers, final target 1–99; natural 01/100 and highest applicable degree precedence. Opposition uses category then signed margin. Assistance is +5 per eligible helper, maximum +10. Retries require changed circumstances or declared cost; optional push only within R02 restrictions. Extended progress and costs remain identical. R04 is independent uncertainty, never reversal of the primary result. R05 rejects a separate pressure die; F14 owns stress.
- F11: one authoritative clock; six-second rounds, one main action, movement and reaction, no banking. Rolled D20 initiative is canon; deterministic quick option is explicitly permitted by F11. Preserve original initiative die, spent actions, deadlines, unfinished work and unique event IDs. Provisional extensions remain identified as such even where F12 references them.
- F12–F12B: retain the D100 attack/defense procedure and single D20 harm per hit, profile/degree adjustments, applicable stacked armor capped at 3, no minimum penetrating harm. Area effects and collisions use their owning shared-roll procedures; vehicle Hull is distinct from occupant HP. F12C approved group abstraction retains its own per-hit harm procedure and does not grant a numeric multiple-opponent attack bonus. Named NPCs retain full records. Force clashes remain optional and provisionally approved, not a mandatory Simulation subsystem.
- F13: preserve penetrating harm separately from actual HP decrement, severity, relevant impairment, stability, consciousness, deterioration boxes, eligible rest and care. No automatic death at zero HP; F28B sets deterioration limits and F07A governs selected mortality alternatives. No automatic recovery or extra award from changing detail. F13A remains proposed despite references in the lethality dial.
- F14: one WIL check per meaningful distinct pressure event, intensities 5/10/20, stress 0–100, applicable band and recovery unchanged. No compulsory extra checks, automatic sanity loss or loss of player agency. Persistent conditions require agreement; F14A examples do not change arithmetic.
- Migration: retain actual ammunition and expenditure history; no universal conversion between encounter uses and individual loads, no free replenishment. Archive detailed conditions, Hull, injuries, pressure events, care and elapsed intervals when reducing detail; unknown historical detail stays unknown. Never reset HP, stamina, stress, deterioration or scheduled consequences. Preview dependencies and affected records before changing settings at an agreed meaningful boundary. F28A proposed Resolve procedures remain off by default. No era label changes the core arithmetic or independently activates an option.

**Acceptance boundary:** this matrix reconciles the documented procedures and approval states for F28.2; it is not an executable manifest or evidence of human playtest. F36 workload/balance, durable migration and production integration remain open. No new numeric rules or source-rule amendments are made.

## F28.3 — Investigation, security, social interaction and law (2026-12-06)

Source review: F15, F15A–C, F16 and F16A in Rules/World-Systems on the publication branch. This mapping supersedes the corresponding broad coverage rows without ratifying new procedures. Guided and compact presentation preserve applicable core outcomes and visibility. P denotes proposed detail, excluded from official defaults; Custom does not confer approval.

| Procedure / owner | Quick Start | Casual | Standard | Advanced | Simulation | Custom |
|---|---|---|---|---|---|---|
| F15 essential conclusions and independent routes | Guided | Compact | Core | Core | Core | Mandatory core |
| F15 observation, interpretation and verification | Guided | Compact | Core | Core | Core | Mandatory core |
| F15 evidence records | Guided clue cards | Compact clue cards | Clue cards | Custody and competing hypotheses | Detailed fictional procedure | Core plus compatible detail |
| F15 visibility and GM truth separation | Mandatory | Mandatory | Mandatory | Mandatory | Mandatory | Mandatory |
| F15/F19D sustained research | Guided if relevant | Compact progress | R02 progress | Detailed intervals | Time/resource records | Core plus compatible detail |
| F15A approved task scope and authorization distinction | Guided if relevant | Compact | Core | Core | Core | Mandatory when applicable |
| F15A detailed security grades, intervals and response proposals | P | P | P | P | P | Authorized playtest only |
| F15B approved alert-state scope and fictional causality | Guided if relevant | Compact | Core | Core | Core | Mandatory when applicable |
| F15B granular intrusion and alert-effect proposals | P | P | P | P | P | Authorized playtest only |
| F15C optional operation procedure | P | P | P | P | P | Authorized playtest only |
| F16 social resolution and player agency | Guided | Compact | Core | Core | Core | Mandatory core |
| F16 attitude, standing and reputation | Guided | Compact | Qualitative NPC cards; faction standing | Relationship and faction records | Evolving networks | Core plus compatible detail |
| F16 optional contextual standing modifier | Independent opt-in | Same | Same | Same | Same | Independent opt-in |
| F16 authority and obligations | Guided if relevant | Compact | Core records | Detailed relationships | Network and obligation records | Core plus compatible detail |
| F16/GM-18 optional starting rank | Independent opt-in | Same | Same | Same | Same | Independent opt-in |
| F16A approved six-step legal procedure and era adaptation | Guided if relevant | Compact | Core | Core | Core | Mandatory when applicable |
| F16A unreviewed granular numerical subproposals | P | P | P | P | P | Authorized playtest only |
| F16A safety and off-screen presentation | Independent table agreement | Same | Same | Same | Same | Independent table agreement |

### Invariants, records and dependencies

- F15: retain objective truth separately from player knowledge; at least two independent discovery routes per essential conclusion, preferably three. Reveal obvious accessible clues without rolling; uncertainty may cost declared time, detail or reliability, never erase an obvious clue. Preserve evidence IDs, source, observation/discovery times, provenance, epistemic status, reliability rationale, links, access and custody history. Compact cards may summarize these records but cannot erase consequential custody gaps or contradictory accounts. No automatic truth detection or player export of GM-only truth. F11 owns elapsed time, R02 extended progress, F26 adventure content.
- F15A/B: retain approved task-based skill scope, authorization separate from capability, and existing competency prerequisites and nonstacking under F09. EQ-052 alternative-skill concordance remains unresolved; no highest-skill substitution is authorized here. Preserve applicable fictional access, detection and response state; F15B Quiet/Noticed/Locked down scope follows plausible causality, not automatic escalation or duplicate events. Network availability follows the actual era and setting. Detailed grades, intervals, modifiers and response schedules remain proposals. P-105/P-106 retain authorized defensive scope. F15C does not introduce approved preparation bonuses, mandatory phases or new tracks through any preset.
- F16: retain NPC goals, boundaries, relationships, trust, affiliation, obligations, authority and scoped reputation. Faction standing remains -10 to +10, starts at 0, and changes once per evidenced event by the owning minor/significant/major tiers (+/-1/2/3), clamped to bounds. Individual numeric standing is optional. Bands are cues, not automatic modifiers; the existing optional contextual R03 step remains independent. Preserve event ID, audience, scope, source, date, verification, before/after, rationale and visibility. No mind control, automatic concessions, global morality score or automatic rank grant. GM-assigned rank remains default; GM-18 optional starting rank is approved pending playtest, never reroll existing appointments.
- F16A: retain approved Notice, Contact, Penalty, Detention, Charge or judgment, Sanction framework with evidence, motivated enforcer, jurisdiction and adjudication. No automatic escalation; preserve defense and resolution opportunities. Core uses functioning institutions; Signal Lost permits skipped/delayed steps where disrupted; Dead Zone uses local settlement/faction authority. Unreviewed numerical subproposals are not ratified by this mapping. F15 owns evidence, F16 standing/authority, F17 custody, F18 financial obligations, F23 faction clocks and F24 propagation; do not duplicate consequences across owners. Table safety and off-screen presentation are independent of complexity.

**Migration:** preserve evidence, truth visibility, access and custody, open research progress, alert state, scoped standing, appointments, obligations, pending legal events and elapsed time. Archive detail rather than delete; unknown history stays unknown. Disabling optional detail does not erase evidence, reset standing or alert, cancel lawful obligations or reverse sanctions. No new numeric rule, competency, mandatory module or source amendment. F36 human workload, solvability, agency and pacing tests and production dependency/migration integration remain separate gates.

## F28.4 — Equipment, inventory and economic systems (2026-12-06)

Source review: F17/F18 in Rules/World-Systems and F17A/F18A/F18B in Mechanics/Equipment-and-Economy on the publication branch. This mapping supersedes the corresponding broad coverage rows. Guided and compact reduce presentation, not transaction integrity. Optional detail is not automatic activation; proposed working defaults retain their review status.

| Procedure / owner | Quick Start | Casual | Standard | Advanced | Simulation | Custom |
|---|---|---|---|---|---|---|
| F17 item identity, ownership, custody and access | Guided | Compact | Core | Core | Core | Mandatory core |
| F17 quantity, unit, consumption and transfer | Guided counts | Compact counts | Relevant counts/uses | Counts and mass | Component lots and logistics | Core plus compatible detail |
| F17 condition and explicit wear | Guided | Compact | Condition | Maintenance records | Component records | Core plus compatible detail |
| F17 compatibility and requirements | Guided if relevant | Compact | Applicable requirements | Detailed records | Detailed records | Mandatory applicable requirements |
| F17A mass-based encumbrance | Off; feasibility | Off; feasibility | Off; feasibility | Approved bands | Approved bands | Explicit Advanced/Simulation detail |
| F17A Athletics capacity adjustment | No band effects | Same | Same | Approved adjustment | Approved adjustment | With mass-based encumbrance |
| F17 shared stock, reservations and fulfillment | Guided if used | Compact | Authoritative ledger | Same | Same plus optional logistics | Mandatory integrity |
| F17 campaign stock initialization and weekly restock | Automated if software commerce used | Same | Same | Same | Same | Same; GM overrides |
| F17 supply reports and player availability | Automated if software commerce used | Same | Same | Same | Same | Same |
| F17 optional native notifications | Independent settings | Same | Same | Same | Same | Independent settings |
| F18 local quotes, currency and barter | Guided if relevant | Compact | Agreed exchange | Regional quotes and quantities | Optional economic detail | Core plus compatible detail |
| F18 atomic purchases, resale and compensation | Guided | Compact | Core | Core | Core | Mandatory integrity |
| F18/F18A starting funds and monthly accounting | Guided if applicable | Compact | Flat monthly cycle | Same | Same | Core cash accounting if selected |
| F18A individual bills, tax and business detail | Off | Off | Off | Optional | Optional | Explicit compatible detail |
| F18 Means 0–6 alternative | Independent opt-in | Same | Same | Same | Same | Mutually exclusive with cash tracking |
| F18 basic banking | Guided if accessible | Compact | Core cash feature | Same | Same | Cash mode and service access required |
| F18B purchase financing | Guided if eligible | Compact | Core cash feature | Same | Same | Cash mode and service access required |
| F18B proposed numerical terms | Proposed working defaults | Same | Same | Same | Same | No ratification by preset |
| F18B monthly payment, arrears and REPO | Guided if applicable | Compact | Core financial procedure | Same | Same | Mandatory for applicable agreements |
| F18/F18B service disruption and era transition | Guided | Compact | Core | Core | Core | Mandatory continuity |

### Invariants, dependencies and records

- F17: one canonical product identity, separate seller offers and campaign/branch stock; stable item/lot, owner, custodian, location, access, condition, quantity/unit, mass/bulk, compatibility, requirements and cost basis. No duplicate kit, stock, negative quantity or implicit unit conversion. Reservations reduce available stock, not physical stock; fulfillment debits seller and credits recipient once. F12A/B own combat statistics; F20 consumption and F21 repairs retain authority. Catalogue release status and current canonical offers govern checkout, not historical catalogue counts. Missing mass remains unknown, not zero.
- F17A: effective STR x 0.5 kg converted once to pounds (STR x 1.10231 lb); use approved ounce rounding and Athletics tiers at 40/55/70/85 (+5/10/15/20%, cap 20%) when detailed encumbrance applies. Count containers and contents once; exclude remote stock. Preserve the four approved bands and their penalties at the owning rule; use the same adjusted capacity for travel and encounter classifications. F19B burdened/heavily burdened travel factors apply once, not a second penalty. Standard uses counts and feasibility; no automatic detailed encumbrance penalty. Mounts and vehicles use their own capacities.
- F17 automation: initialize once per campaign/seller from released era-appropriate offers; seven in-game days per restock cycle, no wall-clock refill. Core normally replenishes fully; Signal Lost and Dead Zone permit shortages and disrupted supply. GM overrides persist, rare salvage may not restock, and exact targets/probabilities remain configurable calibration. One consolidated GM report per cycle; passive item availability and outage banners for players. No mandatory retailer finances, NPC demand or supply-chain simulation, even at Simulation. Optional local native notifications limited to approved character-specific categories; no general shortage broadcasts. Paper play remains available without automated stock tracking.
- F18: Core local currency, Signal Lost accepted mixed currency/exchange, Dead Zone local accounting/barter; no universal conversion or replacement grant. Preserve agreed quote, validity, quantity/unit, counterparties, access, consent, fees and actual settlement. Cash and bank are two owned balances with accessible subsets, not additional pools. Core US baseline starting funds $2,500 total once; F18A approved lifestyle and income references unchanged. Monthly remainder is display only: post actual income and paid expenses once. No automatic overdraft, cash sweep, duplicate lifestyle purchases or hardship track. Optional itemized accounting must not double-charge expenses. Means is an alternative, not parallel cash or loan accounting.
- F18B: financing is a normal Core cash feature, not an Advanced-only module. Preserve eligibility, affordability, consent, seller access and actual stock; proposed down payment, flat charge, term, debt ratio, early settlement and nonfinanced-charge defaults remain proposed. One scheduled installment per due cycle; authorized suspension/outage defers rather than creates missed payments. One outstanding installment notice, two on an agreement suspend new financing, three on a specific agreement enable discretionary REPO for that asset only. No automatic seizure. Actual recovery and settlement atomic with F17 custody; approved closure stops installments, residual obligation only by explicit GM agreement. Preserve campaign/character-scoped history, including REPO; no global player penalty. Conventional banking/financing offline by default in Dead Zone; Signal Lost service access GM-controlled. No new financial grant on era change.
- Authority: GM Command owns campaign stock, balances, agreements and custody; Android/browser submit authorized requests and display confirmed state, never treat pending as paid. Public website reference-only. Stable transaction keys, atomic exchange, authorization, campaign isolation and replay protection apply regardless of complexity. GM controls adjustments and approvals; no additional routine manual bookkeeping required. Core resale item-counteroffer scope, listing visibility, NPC participation and reservation details remain unresolved under F18.

**Migration:** preserve stock, reservations, pending orders, quantities/units, actual custody, condition, known masses, campaign clock/restock history, overrides, cash/bank accessibility, quotes, obligations, payment schedules, arrears and REPO history. Archive detailed records when reducing detail; never refill, regrant, reprice or forgive debt merely because of a preset change. Means conversion requires explicit adjudication and preservation of underlying historical obligations; no automatic conversion rate or concurrent accounting. No new numeric rules or catalogue amendments. Production integration, durable migration, calibration and F36 human workload/playtesting remain separate gates.

## F28.5 — Travel, survival and environmental systems (2026-12-06)

Source review: F19/F19A/F19C/F19D/F20 in Rules/World-Systems; F19B/F20A in Mechanics/Travel-and-Survival. This mapping supersedes corresponding broad coverage rows. Guided/compact presentation does not waive applicable core effects. Proposed applications and numerical parameters are not official preset defaults.

| Procedure / owner | Quick Start | Casual | Standard | Advanced | Simulation | Custom |
|---|---|---|---|---|---|---|
| F19 route feasibility, access and knowledge | Guided | Compact | Narrative blocks | Segment records | Detailed routes | Core plus compatible detail |
| F19 elapsed time, stops and interruptions | Guided | Compact | Declared blocks | Exact segments | Exact segments and schedules | Mandatory elapsed-time continuity |
| F19B foot speed, terrain and pace | Guided table | Compact table | Day/block table | Segment calculation | Segment calculation | Approved calibration |
| F19B exertion and recovery | Guided | Compact | Meaningful blocks | Cumulative precise accounting | Same | Mandatory applicable effects |
| F19B burden effects | Feasibility | Feasibility | Declared burden where applicable | F17A derived bands | F17A derived bands | Compatible F17/F17A mode |
| F19B bicycle, vehicle and boat travel | Guided if used | Compact | Approved travel reference | Segment records | Detailed schedules | Approved reference |
| F19A supported riding animals | Horses only | Same | Same | Same | Same | Mandatory restriction |
| F19A detailed gait, animal stamina, load, care and mounted combat | Proposed | Proposed | Proposed | Proposed | Proposed | Explicit playtest only |
| F19 environmental exposure and hazard consequences | Guided | Compact | Existing core checks | Event records | Event records | Mandatory applicable core |
| F19C unified hazard procedure and profile guidance | Proposed | Proposed | Proposed | Proposed | Proposed | Explicit playtest only |
| F19D exploration activities and team assistance applications | Scope approved; applications proposed | Same | Same | Same | Same | Explicit playtest applications |
| F19D extended research and negotiations applications | Scope approved; applications proposed | Same | Same | Same | Same | Explicit playtest applications |
| F19D regional map/grid exploration | Proposed optional application | Same | Same | Same | Same | Explicit playtest only |
| F19D competitions and gatherings applications | Scope approved; applications proposed | Same | Same | Same | Same | Explicit playtest applications |
| F20 resource identity, stock and allocation | Guided | Compact | Abstract rations | Quantities and lots | Detailed balances | Mandatory ledger integrity |
| F20 daily food/water demand and shortage | Guided ticks | Compact ticks | Integer shortage ticks | Fractional accounting | Fractional accounting | Compatible accounting mode |
| F20 shelter, sanitation and energy constraints | Guided | Compact | Contextual conditions | Detailed records | Detailed records | Applicable core constraints |
| F20 quality, expiry and spoilage | Guided if relevant | Compact | Usability | Quality and expiry | Detailed lot records | Core plus compatible detail |
| F20 production, replenishment and loss | Guided if relevant | Compact | Declared inputs/output | Seasonal capacity | Optional detailed yields/labor | Core plus compatible detail |
| F20A twelve fictional disease profiles | Retained catalogue | Same | Same | Same | Same | Subject to table boundaries |
| F20A granular disease parameters and epidemic clocks | Proposed | Proposed | Proposed | Proposed | Proposed | Explicit playtest only |
| F20A illness-related stress recovery | F14 unchanged | Same | Same | Same | Same | Mandatory F14 when rest qualifies |

### Invariants, dependencies and records

- F19/F19B own strategic travel duration and exertion, F11 owns the actual clock, F06/F12B own encounter movement. Declare feasible route, mode, terrain, pace and costs; no mandatory roll per mile or map cell. Zero speed is blocked, not infinite time. Exact duration rounds upward once to integer seconds; Standard may declare approximate blocks without rounding an already exact clock. Retain completed distance, stops and detours; recalculate only remaining travel. Map truth and character knowledge remain separate.
- F19B approved foot baseline 4 km/h, eight-hour travel day, terrain factors 1/0.75/0.5/0.25 or blocked, pace factors 0.75/1/1.25/1.5 and stamina rates 1/2/5/10 per hour; retain owning pace limits. Weather/darkness may move terrain down one row once, not add another speed multiplier. Apply applicable burden speed factors 0.75/0.5 once, and approved exertion factors twice/three times respectively; qualifying weather demand doubles exertion once. Standard feasibility/declared burden does not activate F17A detailed encumbrance penalties. Bicycle, motor vehicle and boat use F19B approved mode references, not encounter speed; do not apply foot burden to motor vehicles.
- F19B cumulative fractional-hour accounting: retain exact movement rate-seconds and prior charged stamina; charge only the difference to the ceiling of cumulative expenditure. Checkpoints and route segmentation alone do not reset rounding. Genuine new activity starts a new interval. Stops are not movement. Exhaustion stops strenuous activity; clamp stamina at zero, no HP conversion. F13 recovery and protected shortage loss remain authoritative.
- F19A owner-approved restriction: horses only as riding animals; cattle draft only, dogs and goats/sheep retain non-mounted roles. Gait ratios, animal stamina, load factors, riding modifiers, mounted combat and feed/care parameters remain proposed. F19B approved general mode references do not ratify F19A draft values. No new mount profiles.
- F19C proposed unified hazard procedure remains outside official defaults. Existing R03/F12/F13/F14 and F12B govern applicable checks, harm, exposure, recovery, pressure and area effects. No automatic harm from terrain/era/weather label; do not duplicate avoidance/resistance or burning/drowning effects for the same event. F20 demand and F19B exertion are distinct from actual injury. Preserve hazard IDs and next review time.
- F19D approved scope does not ratify working applications: exploration activities, research, negotiations, shared assistance, regional exploration, competitions and gatherings reuse existing authorities R01–R06/F11/F15/F16/F19/F20/F23/F26. No new action economy, skill, meter, mandatory check frequency or guaranteed resource. Preserve essential clue access, actual consent, meaningful uncertainty, feasible time and independent individual hazards. Existing R02 assistance remains available under its own approval, not newly approved by this mapping.
- F20 physical stock is F17's sole ledger; resource flows reference actual lots. One abstract food and water ration unit each per eligible character-day, with altered demand declared before review. Current DESIGN-NOTES 7.3 and F20 deprivation reference supersede the old flat five-stamina shortcut: Standard integer ticks, full demand zero, half to less than full one tick/3 stamina, below half two ticks/5 stamina; four consecutive full days remove two ticks; water thresholds 4/6/10 and food 8/14/42. Advanced/Simulation retain fractional accounting. Guided/compact use the same Standard reference, not a new deprivation rule. Preserve protected recovery accounting, no automatic HP loss or mortality timetable. No four-slot limit adopted in F20.
- F20 actual consumption once per distinct event; no duplicate daily ration charge as travel cost. No future untraveled segment charges. Reservations are not consumption; release restores availability only. Validate unit, quality, expiry, capacity, inputs, labor and elapsed time before crediting production; F21/F22 own projects/facilities. No universal spoilage rate, infinite renewable supply or invented physical conversion. Shelter/sanitation/energy failures are contextual feasibility constraints, not automatic daily damage.
- F20A retention of D-01–D-12 approved; granular infection, incubation, interval, recovery progress, effects, treatment and epidemic-clock parameters remain proposed. No default activation by complexity. Respect Session Zero boundaries and optional omission/abstraction, especially D-05/D-09. Existing F13 illness/exposure and F14 recovery remain authoritative; eligible rest restores stress normally (20 adequate eight-hour sleep, 5 eligible quiet hour or qualifying support under existing limits), no illness-specific stress rate. Do not stack injury penalties for the same affected task.

**Migration:** preserve actual campaign time, completed distance, remaining route, character knowledge, hazard/exposure IDs and next reviews, cumulative exertion and prior charges, stamina and protected shortage loss, daily review IDs, fractional shortage history, consecutive full-day recovery progress, stock/lot quantities and units, reservations, expiry, actual consumption, production commitments, illness history and applicable ongoing effects. Archive finer records when simplifying; do not reset deprivation, round away historical fractions, refill supplies, repeat charges or cure conditions through preset change. Any conversion between fractional and tick accounting must preserve underlying history and use owner-approved adjudication where no conversion rule exists. Unknown data stays unknown. No new numerical mechanics or approval of draft parameters. Production atomicity, partial-day/party-size scheduling, mixed-mode travel, quality adjudication, calibration and F36 human playtesting remain open.

## F28.6 — Crafting, manufacturing, construction and property (2026-12-06)

Source review: Mechanics/Crafting-and-Construction/F21-Crafting-and-Manufacturing.md, F22-Construction-and-Settlements.md; Rules/World-Systems/F22A-Property-and-Headquarters.md; DESIGN-NOTES 7.4 and 8.4. This mapping supersedes broad coverage rows, not owning mechanics. Era eligibility is independent of complexity: specialist Core, expanded Signal Lost, comprehensive Dead Zone, subject to actual catalogue, access and prerequisites.

| Procedure / owner | Quick Start | Casual | Standard | Advanced | Simulation | Custom |
|---|---|---|---|---|---|---|
| F21 project identity and prerequisites | Guided if used | Compact | Recipe card | Component records | Linked production | Mandatory gates |
| F21 labor, elapsed time and capacity | Guided | Compact | Completion block | Worker schedules | Workshop schedules | Mandatory actual time |
| F21 input reservation and consumption | Guided | Compact | Declared inputs | Stage records | Linked lots | Mandatory stock integrity |
| F21 routine guaranteed Standard | Available | Available | Available | Available | Available | Mandatory player choice when eligible |
| F21 uncertain completion and workmanship | Guided | Compact | One canonical check per declared uncertainty | Quality records | Quality records | Approved resolution |
| F21 scale and competency gates | Guided | Compact | Approved scale table | Detailed prerequisites | Same | Mandatory gates |
| F21 substitutions and supervision | Guided if relevant | Compact | Validated substitution | Component detail | Supply chain detail | Approved modifiers only |
| F21 stages, rework and abandonment | Guided if relevant | Compact | Declared stages and costs | Stage ledger | Linked project ledger | Mandatory actual consequences |
| F21 repair and maintenance | Guided | Compact | Instance condition | Component/quality records | Workshop scheduling | Mandatory instance identity |
| F21 manufacturing output | Guided | Compact | Completed output lot | Lot provenance | Production chain | Mandatory unique output |
| F21 quality-sensitive valuation | Actual quote | Same | Actual quote | Quote detail | Quote detail | F18 authority; multipliers proposed |
| F21 recovered recipe data | Proposed content | Same | Same | Same | Same | Explicit validation/playtest only |
| F22 construction and handover | Guided if used | Compact | Size class and project queue | Inspection and dependencies | Linked infrastructure | Mandatory completion gates |
| F22 settlement and population records | Guided if relevant | Compact | Summary | Detailed records | Linked trends | Mandatory actual events |
| F22 installed/operational capacity and demand | Guided | Compact | Service summary | Capacity and staffing | Infrastructure flows | Approved applicable calculation |
| F22 service units and ratings | Guided | Compact | Approved service ratings | Detailed service units | Linked indicators | No independent rating |
| F22 labor and upkeep | Guided if relevant | Compact | Declared commitments | Labor/upkeep ledger | Linked schedules | Approved applicable costs |
| F22 morale and reviews | Guided if relevant | Compact | Recorded event review | Detailed review | Linked world events | Approved review rules |
| F22A property/business/HQ scope | Available if relevant | Same | Same | Same | Same | Scope approved |
| F22A detailed property operating procedure | Proposed | Proposed | Proposed | Proposed | Proposed | Explicit playtest only |
| F22A optional business demand generation | Off unless selected | Same | Same | Same | Same | Independently selectable |
| F22A ownership, access and obligations | Guided | Compact | Existing F17/F18/F16 records | Linked records | Linked records | Mandatory authority and consent |

### Invariants and approved calibration

- F21 project lifecycle planned/ready/active/paused or assessment/completed or abandoned. Declare requirements, output, version, tools, workspace, input quantities, substitutions, labor, elapsed minimum, capacity, difficulty and failure consequences before work. Missing prerequisites block start except the approved supervised exception. F11 owns actual elapsed time and exclusive labor; progress is min(1, credited labor/required labor), not completion without minimum time and dependencies. Reserve capacity and inputs, consume at declared stages, release only unconsumed reservations. F17/F20 own stock; no second inventory or free refund.
- DESIGN-NOTES 7.4 approved scale 1–7 labor hours 2/6/16/40/120/400/1200, crew maxima 1/1/2/2/3/4/6, required competency none/I/II/III/III/IV/V. Elapsed minimum labor divided by actual eligible crew plus declared waiting. Scale 5+ may declare stages with separate meaningful completion checks before work; no per-hour checks. One level short only under qualified supervision with -10 situational modifier; workable inferior substitution -10 when validated, subject to R03 stacking limits. R03 and CCDD-20 own target calculation; no historical roll-high modifier ladder.
- Qualified routine work may take guaranteed Standard without a roll, or player elects one quality-risk roll. Nonroutine uncertainty uses one canonical D100 roll-under per declared completion/stage, one lead and eligible R02 helpers. Resolve canonical success and criticals first. Successful workmanship: Exceptional at level 3/4/5 if natural roll <=6/11/16 respectively; otherwise Superior at level 2+ if margin >=ceil(0.35*T); otherwise Standard if margin >=ceil(0.15*T); otherwise Basic. Level 1 caps at Standard, level 2 at Superior; natural 01 does not bypass gates, natural 100 never produces quality. T is canonical adjusted target. Historical roll-high table is nonoperational. Approved thresholds remain playtest-required; fixed low-roll bands can dominate rare successes at low T.
- Recipe-declared rework or permitted imperfect output on failure, with DESIGN-NOTES 7.4 default rework quarter of labor plus genuinely required replacement materials; critical setback declared before start. No automatic catastrophe, universal bonus or free retry. Repair degraded to usable uses quarter making labor (minimum one hour) and one repair-supply use; unusable to usable half making labor plus required parts. Repair changes existing instance, manufacture creates unique lot only after validated completion. Quality-sensitive market multipliers remain proposed; actual F18 buyer, quote and transaction determine proceeds. Materials half reference price is GM pricing aid only, not guaranteed cost.
- Progressive crafting plan and recovered Stage 1 data are not approved new SKUs or automatic stock grants. Revalidate historical 945-product crosswalk against current authoritative catalogue and seller/package data; F09 qualification, F17 stock and F18 quotes prevail. Complexity never unlocks era-ineligible recipes or substitutes for competencies.
- F22 uses F21 contract plus access, dependencies, inspection and handover. Approved construction classes Small 40 labor hours/crew 2, Medium 400/6, Large 2000/12, Major 8000+/30; Large/Major staged. Elapsed minimum labor divided by crew times hours worked per day (denominator crew * daily hours, default 8). Completion creates facility, not automatic service. Operational capacity min(installed, staffing-supported, input-supported) in consistent units; unavailable dependency may reduce to zero. Delivered min(demand, operational capacity), shortfall max(0,demand-delivered). Preserve facility identity through disruption.
- DESIGN-NOTES 8.4 service units: one unit daily need of ten people for water/sanitation/food distribution, one patient for healthcare, five students for education, one worker-station for workshops. Delivered/demand rating 6 at 100%, 5 at >=90%, 4 at >=75%, 3 at >=50%, 2 at >=25%, 1 above zero, 0 at none. No second rating ledger; zero-demand cases require owner adjudication rather than invented ratio. Labor actual weekly committed hours (40 default full-time); no duplicate worker allocation. Medium+ upkeep 10% construction labor monthly as B2 maintenance; missed upkeep follows usable/degraded half capacity/unusable sequence. Apply recorded review rules, not automatic casualties or population changes.
- Morale 0–6 GM-set, changes only at review on recorded events under 8.4: -1 for any essential service at 2 or lower or death/violent event; +1 completed project raising rating, celebration or resolved dispute. Morale <=2 cue only. Settlement reviews weekly Signal Lost, monthly Dead Zone and major events; no invented Core settlement cadence. F16 governance, F18 trade, F23 faction consequences, F24 events, F13 harm retain ownership. Population changes only on actual recorded events, no automatic demographic rates.
- F22A scope and optional demand generation approved; detailed operating application remains proposed. Existing property access, custody, consent, lease, stock, staffing and obligations use owning rules; no new property action points, passive profit, duplicate lifestyle charge or automatic era confiscation. Optional D20 uncertain business demand per meaningful operating period (normally monthly): 1–2 50%, 3–5 75%, 6–15 100%, 16–18 125%, 19–20 150%. Known orders excluded; no roll for unavailable markets. Declare expected demand and indivisible-unit treatment before roll. Actual capacity, inputs, staffing, F18 agreements/payments constrain delivery; receipts not personal income until agreed distribution. Optional rule independent of preset, no automatic activation or duplicate demand roll.

**Migration:** preserve project IDs/version, actual time and labor windows, progress, stages, prerequisites, reservations, consumed inputs, substitutions, output and repair instance identity, quality, declared setbacks, facilities and inspection status, installed/operational capacity, service delivery and demand, upkeep and staffing commitments, population and morale event history, property ownership/access, obligations, actual business transactions and already resolved demand periods. Archive finer records when simplifying; no free completion, restored material, reroll, duplicated income or erased upkeep. Unknown history remains unknown. No new numbers or approval of proposed applications. Actual scheduling, atomic shared stock, specialized service units and zero-demand adjudication, current recipe crosswalk, valuation and F36 human playtesting remain open.

## F28.7 — Factions, organizations and persistent world systems (2026-12-06)

Source review: Rules/World-Systems/F23-Factions-and-Organizations.md, F23A-Followers-Allies-and-Hirelings.md, F24-Persistent-World-Simulation.md; DESIGN-NOTES 8.1–8.4. Configuration maps existing authority and detail, not new mechanics.

| Procedure / owner | Quick Start | Casual | Standard | Advanced | Simulation | Custom |
|---|---|---|---|---|---|---|
| F23 faction identity and purpose | Guided | Compact | Goals and leadership | Detailed records | Internal divisions | Mandatory identity |
| F23 membership and assets | Relevant summary | Compact | Ledger references | Resource detail | Regional competition | Mandatory provenance |
| F23 audience standing | Guided | Compact | Scoped standing | Relationship map | Linked relationships | F16 scale |
| F23 hidden objectives and standing | GM only | GM only | GM only | GM only | GM only | Mandatory visibility |
| F23 independent actions | Guided | Compact | Relevant objectives | Projects/resources | Linked regional actions | Actual prerequisites |
| F23 optional progress clocks | Off unless selected | Same | Same | Same | Same | Independently selectable |
| F23 review and labor | Guided | Compact | Approved intervals | Scheduling detail | Linked commitments | F11 authority |
| F23 succession/split/merger | Guided if relevant | Compact | Event and transfer record | Detailed provenance | Linked organizational history | Mandatory integrity |
| F23A helper classifications and acquisition | Proposed | Proposed | Proposed | Proposed | Proposed | Explicit playtest only |
| F23A command limits and direction | Proposed | Proposed | Proposed | Proposed | Proposed | Explicit playtest only |
| F23A pay ratios and provisions | Proposed | Proposed | Proposed | Proposed | Proposed | Explicit playtest only |
| F23A loyalty defaults and departure thresholds | Proposed | Proposed | Proposed | Proposed | Proposed | Explicit playtest only |
| Existing NPC action/harm/assistance rules | Guided | Compact | Owning rules | Same | Same | Mandatory when applicable |
| F24 authoritative entity references | Guided | Compact | Relevant state | Regional records | Linked flows | No shadow ledgers |
| F24 campaign clock and event queue | Guided | Compact | Relevant event list | Regional clocks | Linked events | F11 authority |
| F24 prerequisites and blocked events | Guided | Compact | Event review | Dependency detail | Linked dependencies | Mandatory |
| F24 simultaneous event conflicts | GM adjudication | Same | Same | Same | Same | Mandatory |
| F24 event identity and causal triggers | Guided | Compact | Event history | Causal links | Linked triggers | Mandatory replay protection |
| F24 actual state versus knowledge | Separate | Separate | Separate | Separate | Separate | Mandatory privacy |
| F24 regional indicators and era eligibility | Guided if relevant | Compact | Relevant indicators | Regional trends | Relevant linked flows | Approved thresholds |
| F24 collapse scenarios and overlays | Optional direction | Same | Same | Same | Same | No compulsory collapse |
| F24 snapshots and corrections | Guided | Compact | Audited history | Detailed snapshots | Linked history | Mandatory continuity |

### Invariants and approval boundaries

- F23 stable identity, purpose, leadership, membership, territory, assets, influence, relationships, objectives, projects and history. Strength derived from actual members, labor, stock and facilities; no independent global score. F16 owns scoped standing -10 to +10, normally starts 0 unless fiction establishes otherwise; evidenced events +/-1 minor, +/-2 significant, +/-3 major, once per event and clamped. Faction-to-faction standing GM-only unless observable. Bands are cues, not compulsory behavior or violence; optional F16 modifier remains independently selectable. No automatic hostility from service deficits.
- Independent faction actions require plausible objective, resources/access, declared time/cost/uncertainty, F24 scheduling and one application of actual consequences. DESIGN-NOTES 8.4 review monthly Core, weekly Signal Lost, monthly Dead Zone; one objective per review under the approved clock framework when selected. Optional progress clocks targets 4 minor, 6 significant, 8 major, 12 regional; evidenced milestones only, capped, completion requires actual prerequisites. A completed clock visibly affecting an audience may justify standing movement at its tier (8/12 major); standing never advances clocks. No separate player action budget or universal faction turn duration.
- Succession, split, merger, dissolution and rebuilding preserve provenance, actual asset ownership and history. Overlapping membership allowed where fiction warrants, but no duplicate labor hours or stock. Leadership and disputed ownership adjudicated, not silently inherited. F17 assets, F21/F22 labor/facilities, F18 trade, F11 time retain authority.
- F23A is explicitly proposed, including four helper categories, command limit max(1,floor(PRE/25)), wage ratios 0.5/1/2 times comparable daily earnings, hazard +50%, provisions application, initial standing +1 hireling/+3 ally/+4 follower/0 contact, behavioral bands, +4 commitment and -6 departure. None becomes official preset default; no invented daily conversion from F18A monthly income. Source's seven-attribute wording and PRE identifier require reconciliation against current canonical character schema before adoption; do not infer a replacement attribute or change character rules here. Existing NPC rules remain authoritative: separate turns, normal harm/recovery, R02/F11A eligible assistance +5 each capped +10, no free player action. NPC agency and consent remain intact; people are not property. No separate loyalty or advancement track.
- F24 references authoritative entities, never copies stock or world ratings into competing ledgers. F11 clock advances only on GM-authorized elapsed interval, stops at meaningful due event, evaluates current prerequisites, resolves existing uncertainty, applies approved effects once, records ID/time/source/before-after/visibility and continues remaining interval. Same-time conflicts require GM adjudication before competing effects apply. Blocked events explicitly rescheduled or abandoned, never silently completed. Stable causal IDs prevent replay; unchanged triggers cannot duplicate outcomes; recurring same-instant chains require GM review. No wall-clock advancement or compulsory simulation of irrelevant regions.
- Actual world state separate from character knowledge; hidden events and objectives never become public merely by scheduling. Observable consequences disclosed as appropriate. Standard relevant event list; Advanced regional indicators/clocks; Simulation relevant linked flows only. Software may automate deterministic bookkeeping and present consolidated GM review; cannot authorize elapsed time, hidden disclosure, uncertain outcomes or consequential conflicts independently.
- DESIGN-NOTES 8.1 approved eligibility: Signal Lost four of twelve indicators <=3 for 14 consecutive days OR two of electricity/communications/water/government <=2 for seven consecutive days. Dead Zone eight indicators <=2 for 365 days AND no outside restoration expected. Use canonical indicator IDs, not fixture array positions. Eligibility not automatic transition; regional differences possible, GM adjudicates, recovery never reverses era. DESIGN-NOTES 8.2 H04 chronology Core 2026–2030, Signal Lost 2031–2045, Dead Zone begins 2046; alternate dates under F02.05 remain possible. No compulsory collapse or single cause; three independent scenario concepts and overlay direction approved, detailed scenario content remains production work.
- Migration preserves faction IDs, memberships, leadership, assets and provenance, scoped standing and event IDs, actual objectives, milestones, costs, labor commitments, NPC relationships and agreements, campaign clock, scheduled/blocked/resolved events, causal links, regional indicator history and consecutive-day eligibility evidence, visibility and audited corrections. Disabling optional clocks stops future clock effects, not existing obligations or actual achievements; no free completion, repeated rewards, erased consequences, invented historical observations or era reset. Archive detail, preserve unknowns. Proposed F23A rules not activated by migration.

**Acceptance boundaries:** reference fixtures do not certify persistent atomic transfers, concurrent event batches, rollback, actual shared calendars, trigger-chain termination, canonical indicator integration, disclosure projections, regional workload or F36 human playtesting. F23A schema discrepancies and proposed helper mechanics remain open for owner review; no numerical changes or new approval granted here.
