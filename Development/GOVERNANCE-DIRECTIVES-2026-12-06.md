# Governance directives recorded 2026-12-06

Recorded from creator directives of 2026-12-06. These are governance, not mechanics; they change no rule. Creator decisions D1–D16 and their implementation status are tracked in `Development/Audits/CICA-REMEDIATION-REGISTER-2026-12-06.md`.

## 1. Paper tabletop is authoritative

The paper tabletop game is the foundation. Companion software must conform to it, never the reverse. All mechanics must be executable on paper, without software, the internet or the development repository.

## 2. Universal GM authority and mechanical consistency (creator, 2026-12-06)

Every applicable system, in all three eras, provides: standardized defaults; clear resolution procedures; required reference tables; routine GM discretion within established mechanics; exceptional GM overrides; consistency across comparable circumstances; player transparency about changes to fundamental player-facing mechanics; minimal mandatory administrative work; complete paper executability. Routine discretion, exceptional campaign overrides and house rules are distinct. **GM authority never substitutes for a missing mechanic, undefined calculation, incomplete table or unresolved design requirement.** Ordinary GM override provisions do not need repeated creator approval.

## 3. Temporary companion-software development freeze (creator, 2026-12-06)

**Suspended** until the Core tabletop Quick Start is mechanically complete, verified and delivered to the independent human playtest group: Blackbox GM Command; Blackbox OS (Android and browser); shared inventory engine software; Blackbox Publisher; standalone Dice Tray; other companion software and integrations.

**Still authorized:** paper rules and mechanics reconciliation; canonical equipment and inventory *data* needed for tabletop play; competency and occupation reconciliation; historical disclosure reconciliation; Quick Start Player and GM Handbook preparation; playtest package preparation; regression, mutation and scenario verification; recording future software adaptation requirements.

Rules of the freeze: preserve all existing software work, branches, plans and documentation; do not close or discard unfinished software tasks because of it; record software adaptation requirements as tabletop mechanics change, and do not implement them. Software resumes only on explicit creator authorization after the verified Core Quick Start has been delivered to the playtest group. Existing CI that builds or tests already-committed software keeps running; it is not development.

### Conflicts with existing plans (checked 2026-12-06)

| Existing document | Conflict | Handling |
|---|---|---|
| `Development/Marketing/PLAYTEST-RELEASE-ROADMAP.md` milestone MV04 (verify GM Command, Blackbox OS, offline LAN) | Schedules software verification before playtest release | Deferred by this directive. The roadmap itself already says tabletop play must not be blocked on unfinished tools. |
| Same roadmap: "four pregenerated characters" | Repository holds ten Zero Day pregenerated characters; count must be reconciled in the Quick Start review | Quick Start verification block |
| `Development/Software/F31`–`F35`, `GM18-GM-COMMAND-HANDOFF.md`, `CHATGPT-HANDOFF-BLOCKS-3-4.md`, `SOFTWARE-RULES-RECONCILIATION-2026-12-03.md`, `CINDRIX-FINANCIAL-SOFTWARE-HANDOFF.md` | Describe software to be built or adapted | Preserved unchanged. Their open discrepancies are logged below as adaptation requirements, not worked. |
| `dice-tray/` and the `dice-tray-android` / `dice-tray-windows` workflows | Standalone Dice Tray development suspended | No changes. Existing builds may run on their triggers. |
| `canonical-gameplay-audit.yml` references `dice-tray` | Audit workflow touches software | No change needed; read-only use. |

## 4. Software adaptation requirements log

Append an entry whenever a tabletop mechanic changes. Do not implement.

| Date | Tabletop change | Software affected | Requirement |
|---|---|---|---|
| 2026-12-06 | D4/D5: Dead Zone and Signal Lost market states (×0.75, ×1.00, ×1.25, ×1.50, ×2.00, Unavailable) replace the old scarcity ranges | GM Command marketplace, shared inventory engine | Replace scarcity multipliers; apply once per shortage; keep transport, tax and fee modifiers separate |
| 2026-12-06 | D4/D13: BVU accounting unit, 0.25 BVU rounding applied once at final transaction, halves up, bundles priced before rounding, no minimum for worthless goods | Any currency or ledger code | Use exact decimal arithmetic; no automatic dollar-to-BVU conversion |
| 2026-12-06 | D1: starting wealth $2,500 / $1,500 / 100 BVU; occupation kits not charged; no new allowance on era change | Character creation tools | Per-era allowance; kit not deducted |
| 2026-12-06 | D13: merchant capacity, saturation and weekly refresh | GM Command marketplace | Capacity state per merchant, refreshed on the restocking cycle (details when tables are approved) |
| 2026-12-06 | D14 fall bands | Any damage helper | Follow the reconciled band table once merged |
| 2026-12-06 | Carry capacity published in pounds and ounces on pregens and sheets (STR × 1.10231 lb, to the ounce, rounded down; F17A Athletics adjustment) | Character creator, sheet, inventory display | Display and compute carry in lb/oz; the older kilogram definition remains in F17 as the origin |
| 2026-12-06 | Condition Rating retired as a standalone mechanic (N-011, Option B); Resolve is an optional module, disabled by default (N-012) | Blackbox OS home widget, character sheet | Do not display a Condition Rating number; show injury severity, stress band and deterioration state under their canonical names until the creator decides; show Resolve only when the table enables it |
| 2026-12-06 | Dead Zone BVU salvage is component-based; merchants have weekly purchasing expenditure capacity (D13) | GM Command market and trade screens, Blackbox OS inventory | Salvage valued only from identified components with reference BVU, never from weight; show one running weekly total per merchant (40/80/120 default, adjustable), refusal, seven-day refresh; keep Signal Lost dollar-based and never show BVU there |
| 2026-12-06 | Dead Zone labor valuation (D13): 2/3/5/8/12 BVU per labor day by competency level, labor only | GM Command services, employment and crafting screens | Value hours as one-eighth of a day, round once per engagement, show materials, equipment, facility and transport as separate lines, never show BVU outside Dead Zone |
| 2026-12-07 | R11: category availability defaults written to the 1,244 expansion products as Proposed (two positions, Core and Signal Lost); stock still unknown | Inventory engine, storefront, website projection | Read `availability_status`, `availability_category`, `availability_rule`; do not derive stock from prices or invent Dead Zone positions |
| 2026-12-07 | D5/F18B: five Signal Lost market states, crisis pricing x3/x10 as an exceptional option, category purchase limits, 75% merchant baseline with demand, funds and no-reflux bounds | GM Command marketplace | Per market and category state; limits are ceilings, never stock; no universal weekly per-item limit |
| 2026-12-07 | D13: salvage degree table (extraction, quantity, damage), verified condition retained, cap at item New value, one dismantling per item | GM Command, Blackbox OS inventory | Record contents and verified condition per item; refuse a second dismantle |
| 2026-12-07 | F17B: Dead Zone catalogue filtered by campaign year (settlement founding years) | Inventory engine, GM Command | Filter settlements, branches and chains by campaign year; do not invent chain or local-item dates |
| 2026-12-07 | F28 manifest pins refreshed to current owner files (R01-R06 re-pointed to the rule owner); manifest version unchanged at 1.0.3; Resolve completion rules in F28A section 5.6 | GM Command module resolver | Re-pin to the manifest's blob revisions; Resolve stays proposed and off in every preset |
| 2026-12-03 (existing) | GM Command stores holdings in `financeLedger` rather than F17 lots (see `SOFTWARE-RULES-RECONCILIATION-2026-12-03.md`) | GM Command | Unify on F17 with lossless migration (not started) |

## 5. Historical publishing strategy (creator, 2026-12-06)

- **Official website:** extensive public-facing history as a marketing and worldbuilding resource. No percentage cap on player-safe history online. Existing coverage (including 1962–1990 and 1991–2000) is preserved, subject to disclosure rules.
- **Player's Handbook:** enough public history to understand the setting and create believable characters without internet access. It may overlap the website.
- **GM Handbook:** relevant public history plus restricted history, hidden motivations, classified events and guidance on using history in campaigns.
- **World Encyclopedia:** exhaustive depth (chronologies, regional histories, corporate development, geopolitics, biographies, maps, reference). Its value comes from depth, not from withholding public history from the website.
- **Universal rules:** one authoritative canonical historical source; the same content may appear in several publications at different depth and perspective without contradicting canon; player and GM disclosure boundaries (D3, H05) hold everywhere; classify historical material by era, disclosure status, publication destination and website eligibility; offline ownership philosophy preserved; no internet needed to understand the setting or play.
- **Limits for the current reconciliation:** do not modify the website; do not start new Global History development. The creator intends to resume Global History with ChatGPT after the disclosure reconciliation is complete, merged and verified. A handoff report will be delivered at that point.
- The "destination" and "website eligibility" classification fields do not yet exist in the H05 register; adding them is part of the disclosure block.

## 6. Official readiness baseline (adopted 2026-12-06)

Adopted: `Development/Audits/READINESS-BASELINE-2026-12-06.md` and `.json` (overall 66%, projected 90%; Core 74, Signal Lost 50, Dead Zone 38). Rules: keep the seven-dimension method, category weights and evidence requirements; do not change the method without documenting why and preserving comparability; keep the original baseline permanently and append dated assessments; update at the end of each major block, not after every commit. Each update shows: previous baseline, last assessment, current assessment, point changes, repository evidence, remaining work, confidence, publication blockers, revised projections. Approval alone never raises implementation; green CI alone never raises implementation or executability; simulations never raise human playtesting.

## 7. Conditional merge authority (creator, 2026-12-06)

The remediation work stream may merge its own authorized tabletop reconciliation PRs when all twelve gates are met (verify against current main, review full changes, confirm canonical ownership, check overlapping work, resolve legitimate conflicts, confirm no approved content lost, regression tests, targeted mutation tests, CI, scenarios, disclosure intact, scope). Passing CI alone is not sufficient. #42, #47, #50 and #60 require ownership and relevance checks first. No force-push, no bypassing protection, no weakened tests.
