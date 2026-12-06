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
