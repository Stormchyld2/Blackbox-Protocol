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

## Historical crafting quality calibration — superseded roll-high model, 2026-11-25

Historical record only. Do not use the following roll-high table, difficulty scale or associated probability/value examples for current resolution. The approved roll-under section below governs.

Player-approved design: qualified routine projects may be completed without a roll at **Standard** quality; the player may instead elect one D100 quality-risk roll to pursue better workmanship, accepting Basic output or a recipe-declared failure. Nonroutine uncertain projects require the check. No reroll or duplicate product is awarded for taking the guaranteed outcome. All project prerequisites, labor, elapsed time, material reservations, capacity and F17 transactions remain in force. An automatic outcome does not waive time, costs, or prerequisites.

**Historical D100 roll-high quality table (not operational):**

| Competency | Failure | Basic | Standard | Superior | Exceptional |
| --- | --- | --- | --- | --- | --- |
| 1 | 01–49 | 50–79 | 80–100 | — | — |
| 2 | 01–39 | 40–64 | 65–89 | 90–100 | — |
| 3 | 01–29 | 30–49 | 50–69 | 70–94 | 95–100 |
| 4 | 01–19 | 20–39 | 40–59 | 60–89 | 90–100 |
| 5 | 01–09 | 10–29 | 30–49 | 50–84 | 85–100 |

Percentages for success: 51/61/71/81/91. Exceptional rates: 0/0/6/11/16. These are standalone crafting calibration bands, **not** replacement of general skill percentage or other existing D100 resolution. The correspondence between this five-tier craft competency and canonical competency records must be validated before publication.

**Working difficulty scale (pending core-resolution reconciliation):** favorable +10; normal 0; challenging −10; difficult −20; extreme −30. For a rolled attempt, adjust the D100 total then clamp to 1–100 and read the crafter's own row. The row's unavailable quality tiers remain inaccessible even on natural 100. Required knowledge, tools, material grades and workspace are gates, not modifiers that permit impossible attempts. Routine guaranteed Standard is a separate choice, not a favorable modifier. Do not apply these provisional modifiers in addition to a conflicting canonical modifier system; resolve that integration first.

**Recipe-declared setbacks:** minor = rework labor, usable materials preserved; material = declared replacement components and labor; major = unusable current attempt with only declared salvage credited. The recipe must specify triggering failure severity and exact incremental quantities/hours before a roll; no universal material destruction, second setback roll, free retries or double-counted recovered stock. If no detailed severity rule is yet specified, a failed uncertain project pauses for GM-declared rework, with no automatic catastrophic loss.

**Quality and economy:** proposed market-value multipliers Basic 0.75×, Standard 1×, Superior 1.25×, Exceptional 1.5×, applied only to a quote's quality-sensitive portion where appropriate. These are indicative valuations, not guaranteed offers or payments; F18 determines actual accepted sale, buyer demand, wholesale terms, fees, and inventory transfer. Better quality is not an automatic combat modifier or universal durability bonus.

**Analytical test fixtures (not human playtests):**
- Row partitions cover each integer 1–100 exactly once; successes increase monotonically by ten percentage points per level, Exceptional by five percentage points from levels 3 to 5.
- For difficulty −20/−10/0/+10, success percentages by level: L1 31/41/51/61; L2 41/51/61/71; L3 51/61/71/81; L4 61/71/81/91; L5 71/81/91/100. Clamping makes the L5 +10 outcome exactly 100%, not 101%.
- For a hypothetical Standard $100 item, gross quality-adjusted expected value **per attempted roll**, counting failure as zero and assuming all successful output sells at listed value: L1 $43.50; L2 $57.50; L3 $75.25; L4 $89.00; L5 $102.75. This excludes input losses, labor, fees, overhead, rejection, and unsold goods; it does not establish profitability.
- A qualified routine project may always choose guaranteed Standard, so optional rolling must not be represented as mandatory. For a hypothetical $100 Standard sale, guaranteed Standard gross value is $100 before costs and demand, often a better economic choice than risky rolling at lower levels.
- Regression cases required: absent prerequisites block start; automatic Standard consumes reserved inputs once; opted-in failure follows declared rework; difficulty cannot unlock a prohibited tier; sale without a buyer yields no cash; rejected contract produces no payment; repair never creates a second owned instance.

**Historical status:** the original table was approved in conversation before supersession. Guaranteed Standard versus optional quality-risk roll and recipe-defined failure structure remain in force. Historical difficulty magnitudes are not operational; value multipliers remain proposals subject to F18 and F36. Do not call the numerical system fully validated or publication-ready.

## Canonical D100 reconciliation audit — 2026-11-25

**Material conflict found:** The canonical R01–R03 system is D100 **roll-under** with final target clamped to 1–99, natural 01 critical success and natural 100 critical failure. R03's difficulty ladder is +30 very easy, +20 easy, +10 favorable, 0 standard, −10 challenging, −20 difficult, −30 severe, −40 extreme. CCDD-20 contributes +0/+5/+10/+15/+20 by competency level. The previously proposed F21 **roll-high** five-row outcome table, its natural-100 best-result behavior, the proposed −30 extreme label, and roll-total clamping to 1–100 therefore **conflict** with canonical resolution. They must not be presented as integrated or mechanically final.

**Nonconflicting decisions retained:** prerequisites and F11 labor; automatic Standard on qualified routine work, with an optional single risky roll; tier unlocks (L1 Standard maximum, L2 Superior, L3+ Exceptional); relative Exceptional target bands (L3 95–100, L4 90–100, L5 85–100) as approved design intent; recipe-declared setbacks; market value only on an actual F18 quote. Canonical difficulty and CCDD-20 modifiers apply to skill checks; do not add the former provisional crafting modifier ladder.

**Reconciliation proposal requiring explicit mechanical approval:** perform a single canonical roll-under check for success using R01–R03 and CCDD-20, then derive workmanship from the *same die* and the margin/competency (no second roll). Preserve the L1/L2/L3 quality gates. Calibrate margin-to-quality thresholds to preserve intended rarity, including a rare L3 Exceptional and a higher but still limited L5 rate. The exact former raw 95–100 Exceptional intervals cannot be preserved literally while natural 100 is a canonical critical failure; they are therefore recorded as target frequencies, not operational die faces. This historical proposal was resolved by the approved roll-under workmanship thresholds below.

**Preliminary regression checks:** no die result may both be canonical critical failure and Exceptional; final targets never exceed 99; routine auto-Standard is not a die roll and does not trigger natural 100; a single die decides an uncertain completion; missing required tools blocks the attempt; every failure/rework conserves stock; the maximum workmanship tier is gated by competency. Full statistical calibration against R01–R03 and the underlying skill range is still required.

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
