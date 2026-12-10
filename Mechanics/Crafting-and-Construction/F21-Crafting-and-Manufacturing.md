# F21 Crafting and Manufacturing

Canonical DESIGN-NOTES F21; delegated working foundation, not final publication. Existing shared mechanics remain authoritative.

## Project contract
Use F11 time and F17/F20 stock ledgers, not a separate inventory. Recipe/project ID, version, output/unit, prerequisites, competency, tools, workspace, input quantities, substitutions, labor hours, elapsed minimum, capacity, difficulty, quality criteria, maintenance and waste. Repair targets existing instance; manufacture creates new lot. Declare all requirements and failure consequences before work. No real-world hazardous fabrication instructions.
## Procedure
Planned → ready → active → paused/assessment → completed or abandoned. Reserve inputs and capacity, validate access, allocate exclusive labor once, record actual elapsed time. Inputs consumed at declared stages, reservations released on cancellation; consumed material not magically refunded. Work progress=min(1,credited labor/required labor), subject to elapsed minimum and dependencies. Multiple workers contribute distinct hours only where task allows; no automatic speedup beyond capacity. At meaningful uncertain completion use existing D100, one lead and R02 helpers; no extra check per hour. Routine feasible work succeeds without roll. Impossible missing prerequisite blocks start.
## Quality and failure
Delegated qualitative outcomes: ordinary success meets specification, strong or better may improve a predeclared quality criterion, failure yields incomplete/rework or declared imperfect output, critical failure invokes predeclared fictional setback. No automatic catastrophe or free extra output. Rework requires declared additional time/materials; preserve usable work. Output transaction idempotent; maintenance updates condition not duplicate ownership. Substitution explicitly validated for compatibility and revised requirements.
## Modes and deliverables
Standard recipe card and completion block; Advanced components, substitutions and repair quality; Simulation production chain, workshop capacity and scheduling. Example fictional project requires 12 labor hours and 6 elapsed hours, two eligible workers each contribute6; completion possible after6h, not3h. F22 uses same project schema; F36 calibrates recipe times, quality and costs. Catalogue recipe data remains production work.

## Approved calibration (2026-11-25)
User-approved numbers for this foundation are recorded in Development/DESIGN-NOTES.md, Outstanding work 7.4. That section is authoritative where it fills values this file left to calibration.

## Progressive crafting expansion
User-approved direction 2026-11-25: specialist-oriented small Core crafting system and corporate supplier opportunities, expanded Signal Lost crafting, comprehensive post-collapse Dead Zone crafting. See `Mechanics/Crafting-and-Construction/PROGRESSIVE-CRAFTING-PLAN.md` for discipline mapping, cumulative recipe targets and implementation dependencies. Existing F21 project contract remains authoritative; proposed ratings and recipe allocations are not final mechanics.

## Amendment history (moved)

The superseded roll-high calibration model (2026-11-25) and the canonical D100 reconciliation audit (2026-11-25) were moved verbatim to [F21-CRAFTING-AMENDMENT-HISTORY-2026-11-25.md](../../Development/Archives/F21-CRAFTING-AMENDMENT-HISTORY-2026-11-25.md). They are historical record only; the roll-under sections below govern.

## User decision — canonical roll-under quality resolution (2026-11-25)

The user explicitly selected canonical R01–R03 **D100 roll-under** for crafting, with workmanship determined from the **margin of success on that same roll**. This supersedes the earlier operational roll-high quality table. Natural 01 remains critical success and natural 100 remains critical failure; difficulty and competency modifiers come only from canonical R03 and CCDD-20. Routine qualified work may be accepted at guaranteed Standard quality, or the player may opt into one uncertain roll to seek higher quality with the recipe-declared downside. Nonroutine uncertain projects roll as usual. Tier access: level 1 up to Standard, level 2 up to Superior, level 3+ up to Exceptional; prerequisites still apply. Exceptional frequencies of 6%, 11%, 16% for levels 3, 4, 5 are *design calibration targets*, not automatic fixed probabilities under varying skill targets. The thresholds below were subsequently approved on 2026-11-30; playtest validation remains required. Recipe-specific failure costs and F18 sale/quote constraints remain in effect.

## Approved roll-under workmanship thresholds — 2026-11-30

**Approved by Jason 2026-11-30 (Block 2 ruling 3), playtest required; formerly candidate only.** Let T be the canonical adjusted D100 target (1–99), r the natural die result, and margin M=T-r. Resolve canonical critical success/failure and success first. For a successful rolled project, assign quality in this priority order:

1. Exceptional if competency level 3+ and r <= E, where E=6 at level 3, 11 at level 4, 16 at level 5. This is equivalent to M >= T-E, preserving margin-of-success resolution. The chance is min(T,E)% for ordinary targets, including the natural 01 critical success. No Exceptional below level 3.
2. Superior if level 2+ and M >= ceil(0.35*T), unless already Exceptional.
3. Standard if M >= ceil(0.15*T), unless already higher.
4. Otherwise Basic. A level 1 crafter's best result is Standard; a level 2 crafter's best is Superior. Natural 01 is a critical success but **does not bypass the tier gate**; apply any canonical critical-success effects separately without upgrading the prohibited workmanship tier.

On a failed check, use recipe-declared rework/material consequences. Natural 100 is always critical failure and never Exceptional. For routine qualified projects the player may take guaranteed Standard with no roll or opt into this one-roll procedure. Required materials, tools, labor and elapsed time are unchanged. The original roll-high table is historical, not operational.

**Example T=60 (standard difficulty, illustrative final target):** L1 Basic 9, Standard 51, Superior 0, Exceptional 0, Failure 40; L2 Basic 9, Standard 12, Superior 39, Exceptional 0, Failure 40; L3 Basic 9, Standard 12, Superior 33, Exceptional 6, Failure 40; L4 Basic 9, Standard 12, Superior 28, Exceptional 11, Failure 40; L5 Basic 9, Standard 12, Superior 23, Exceptional 16, Failure 40. Each row sums to 100. These outcomes are for the same *final target*, not typical target by competency; actual targets include CCDD-20 bonuses.

**Known design caveat:** At very low T, natural 01 and the fixed Exceptional low-roll band make a large share of rare successes Exceptional; the absolute chance still cannot exceed min(T,E)%. At high T the absolute Exceptional rates remain 6/11/16%, rather than growing with skill. The 35% and 15% margin boundaries were owner-approved on 2026-11-30 and require playtesting. Canonical R03 difficulty shifts T, not the roll or the Exceptional cutoffs. Do not present this as fully validated.

## Reference regression verification (2026-11-26)

`tests/f21-crafting-reference.test.mjs` adds eight passing reference fixtures for prerequisite and stock gates, credited labor plus minimum elapsed time, worker capacity, one-time output and input commitment, abandonment reservation release, and candidate canonical roll-under workmanship boundaries. Fixtures were executed in an equivalent JavaScript harness, not a certified full Node CI run or a production manufacturing engine.

**Important reference limitation:** the test fixture models accumulated labor and elapsed time simply; it does not certify overlapping worker schedules, exclusive worker time allocation, actual F11 calendar arithmetic, partial-stage material consumption, repair-versus-new-lot output, recipe substitutions, or the canonical D100 modifier integration. Those remain acceptance gates, along with F17/F20 durable atomic stock transactions, F22 facility constraints, F18 quality-sensitive valuation, F36 balance calibration and human playtests. A reference fixture's cancellation returns only its unconsumed reserved inputs; it is not evidence that already consumed materials can be refunded. Do not silently elevate proposed difficulty modifiers to approved core rules.

## Canonical-resolution regression correction (2026-11-26)

The initial `tests/f21-crafting-reference.test.mjs` quality fixtures incorrectly exercised the superseded roll-high table. They were replaced with checks of the later user-selected **canonical R01–R03 roll-under** method and the documented *candidate* margin-of-success workmanship thresholds. The eight revised reference fixtures pass equivalent JavaScript execution. At the date of this historical regression the thresholds were candidates; they were subsequently approved 2026-11-30, playtest required; the earlier roll-high table is historical and must not be used operationally. Natural 01 and 100 and tier caps remain governed by the current resolution decision. The quality reference helper does not replace canonical skill-target computation, critical-effect adjudication or the unresolved R03/CCDD-20 calibration.

## Advanced reference acceptance (2026-11-26)

`tests/f21-crafting-advanced-reference.test.mjs` adds ten passing equivalent-JavaScript reference fixtures for exclusive worker time windows, distinct simultaneous workers, staged reserved-input consumption, cancellation without material restoration, failed-event retry, repair instance identity, unique manufacturing output, recipe-approved substitutions, and candidate roll-under distribution boundaries. With the corrected original eight fixtures, F21 now has 18 passing reference cases. The fixture's worker-window exclusivity is a simplified local reference, not a certified F11 scheduling implementation; material stages and repair outcomes likewise remain reference examples, not universal recipes or free condition upgrades.

**Unresolved acceptance:** integrate actual F11 calendars, F17/F20 authoritative lots and staged transactions, F22 facility capacity, prerequisite competency IDs, recipe-declared repair material/time requirements, critical effects, canonical R03/CCDD-20 adjusted target computation and validation of the approved workmanship thresholds, quality-sensitive F18 quotes, and F36 human playtests. The historical roll-high quality table is superseded; only canonical roll-under resolution may be used. Do not claim full F21 closure until these boundaries have been tested in their actual implementation.

## Proposed crafting data recovered from Stage 1 (2026-12-03)
See `Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json`, `Mechanics/Crafting-and-Construction/CRAFTING-MARKETPLACE-CROSSWALK.json`, `Mechanics/Crafting-and-Construction/CRAFTING-PURCHASE-REFERENCES.json`, `Mechanics/Crafting-and-Construction/CRAFTING-RECIPES-CORE.json` and `Development/Audits/CRAFTING-BLOCK-3A-MAPPING-AUDIT.md`. These are proposed content, not new rules or approved SKU additions. Crosswalk was based on the historical 945-product catalogue; current R8–R10 seller/stock and released catalogue data prevail. Revalidate individual package quantities and seller offers before use. F17 owns actual stock; F18 actual quotes; F09 qualification. Do not import or grant stock automatically from these records.

## Block 4: ordinary crafting at the table (author direction 2026-12-09)
This is the standard procedure; it changes no approved value and the sections above are the detail behind it. Competencies, materials, quality, specialized equipment and the consequences of failure are unchanged.

1. **Routine work (no roll).** If the crafter has the competency, the tools and the materials, and nothing uncertain depends on the result, the work succeeds. Spend the listed time and materials and update the inventory once. No roll, reservation, staging or ledger.
2. **Important work (one D100).** If a meaningful risk or a quality choice exists (a rare or specialized item, damaged or poor materials, a deadline, a repair that matters), roll once against the approved roll-under workmanship thresholds with one lead and the usual helpers. Success meets the specification; a strong result may improve one quality criterion named before work; failure means rework (declared extra time and materials, usable work kept) or a declared imperfect output; critical failure triggers the setback the GM named before work. No roll per hour.
3. **Repair decisions.** A repair restores the item one condition step; the player decides whether to repair, rebuild or replace. A routine repair with tools and parts needs no roll; a repair that matters is important work.
4. **Major projects.** **Named facilities.** For a named facility (the 14 mapped in F22D), the hours, crew, scale and stages come from `Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md` (author decision DR-09, 2026-12-09); the generic size classes in DESIGN-NOTES 7.4 apply only where F22D has no mapping. Staged construction and production chains follow F22D section 7 and keep their stages and checks; a failed construction stage without an announced consequence follows the F22D 7 default (spent time and materials stay spent, stage recorded Failed / Pending Rework and not completed, redo allowed). Repairs keep the rework rule of item 2.
5. **Resources.** Valuable materials, specialized equipment and power are spent as listed; ordinary consumables covered by a lifestyle are not tracked.

Component lots, reservations, workshop capacity and scheduling are optional detail for a GM who wants them. Paper play needs only the recipe card, the inventory list and one D100.
