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
