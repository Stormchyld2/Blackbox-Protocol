# Handoff for ChatGPT: finish the remaining Blackbox Protocol rules (Blocks 3 and 4)

> ## STATUS UPDATE, 2026-11-30 (read this first)
>
> **Blocks 3 and 4 are already done and merged.** This file is kept as the record of the instructions that were used. Do not redo the work in sections 3.1 and 3.2.
>
> | Work | PR | State |
> |---|---|---|
> | Combat numbers pack (F12A, F12B) | 19 | merged |
> | Block 1, the 20 missing items | 20 | merged |
> | Block 2, finish items and sheets | 21 | **merged** |
> | Block 3, started-but-incomplete items and Zero Day draft | 23 | **merged** |
> | Combat numbers pack marked approved by Jason (all 12 judgment calls, including bows no penalty near and -20 far, crossbow the same) | 24 | **merged** |
> | Block 4, optional rules and Minor NPC / NPC Group terminology | 25 | **merged** |
>
> **Approved since this handoff was first written:** the Block 2 rulings (survival counter, stacked armor cap 3, workmanship thresholds, and the Block 2 numbers); the 12 combat-pack judgment calls (PR 24); the 15 Block 4 review decisions (`Development/Audits/BLOCK4-COMPLETION-REVIEW.md`); the terminology Minor NPC and NPC Group; the fifteen canon principles confirmed (PR 23); A-02 and A-05 recovery correction; horses as riding animals. The creator apps are reported built outside this repository.
>
> **Still open, and only Jason can close them:** the unreviewed Block 1 numerical proposals (15 judgment calls in PR 20); the F20A Sleepless recovery interaction with F14 (flagged, no automatic exception); sample NPCs in Core (L11); whether to add Lock and Security specialization tags; approval of the six pregenerated characters; the physical print test of the sheets and trackers; the human tabletop playtest PT-08; Dead Zone history (deferred); the Signal Lost and Dead Zone era chapters; and the strategic-play supplement (approved for the roadmap after the first twelve books only).
>
> Note: PRs 23 and 25 were merged with the pre-push test run waived by Jason and CI unverified at the time. If this repository is used again, run the full suite first.
>
> **What the rest of this file is:** the original instructions, with sections 2, 3.1, 3.2 and 3.3 now historical. Sections 1 (canon) and 4 (how to write and submit) are still the working rules for any further rules work.

**Status of the original text: Proposed working instructions, 2026-11-30.** This document is self-contained. Copy the prompt in section 0 into ChatGPT, then let ChatGPT read the rest from the repository (or paste this whole file if it cannot open GitHub).

Repository: https://github.com/Stormchyld2/Blackbox-Protocol (default branch `main`). Source benchmark: https://claude.ai/artifact/8YJJ3zaHvmmSAL8w1Dqbnp (Rules Completeness Benchmark, 2026-11-30). If ChatGPT cannot open it, section 3 below reproduces the lists it needs.

---

## 0. Paste-ready prompt for ChatGPT

> You are taking over rules-writing for **Blackbox Protocol**, a tabletop role-playing game designed by Jason. Repository: https://github.com/Stormchyld2/Blackbox-Protocol. Read `Development/Software/CHATGPT-HANDOFF-BLOCKS-3-4.md` in that repository (on branch `main` once its pull request is merged, otherwise on the branch of the pull request that adds it) and follow it exactly. It tells you the canon you must never change, what is already written, exactly which items remain (Block 3, then Block 4), and how to write, test and submit them.
>
> Work in this order: (1) read `AGENTS.md`, `Development/DESIGN-NOTES.md` and the files named in section 4.1 of the handoff; (2) tell Jason which branch you are starting from and list the Block 3 items you will do; (3) write Block 3 as one pull request into `main`; (4) stop and report to Jason before starting Block 4.
>
> Non-negotiable rules: never overturn canon; never invent anything and present it as approved: every new number or judgment call is marked **(P)** for Proposed and listed in the file's judgment-call register and in the pull request description; never copy text, tables or wording from other games; commit often; run the repository test suite before every push; when something needs a ruling from Jason, stop and ask him a plain question instead of guessing.

---

## 1. What Blackbox Protocol is, and the canon you must not change

Blackbox Protocol is a classless, skill-based, open-world tabletop RPG with three eras on one rules system: the Blackbox Protocol era (contemporary, default 2026), Signal Lost (crisis) and Dead Zone (sustained collapse). "Blackbox" is the game; "BlackBox" (capital B) is software (BlackBox GM Command, BlackBox OS). The tabletop never depends on software.

**Canon constraints (approved; do not reopen, reword into something different, or work around):**

1. **Human only.** No ancestries, races or species.
2. **Stress is fully recoverable.** Stress never causes permanent loss. Lasting consequences are agreed at the table, never imposed by a roll.
3. **Skills use D100** (roll at or under the target; difficulty ladder +30, +20, +10, 0, -10, -20, -30, -40). **Initiative is a D20 roll** with the surprise round, delay, ready and joiner rules (F11, PR 16). Harm uses a D20 base of 1 to 4 plus a weapon-profile adjustment (F12). Do not add another die, scale or pool without Jason's ruling.
4. **Seven attributes** (STR, CON, DEX, INT, PER, WIL, PRE) totaling **350** points. Five-attribute material is superseded.
5. **Point-based character creation** (F07). No random attribute rolling.
6. **Competency-based advancement with training hours** (F10, plus the training notes). No XP levels.
7. **Bows and crossbows: +0 at near range, -20 at far range** (Jason's ruling, in F12A).
8. **Stacked armor is summed and capped at 3**, subtracted once per hit, only where each piece protects against that harm type (F12, PR 18).
9. **No hero resource in Core.** Approved 2026-11-30. **Resolve** is an optional module only (F28A). Its numbers are still Proposed.
10. **Factions use a numeric standing from -10 to +10** (F23, PR 15).
11. Starting inventories are approved; pregenerated characters, the combat numbers pack, the Block 1 items and the Block 2 items are **Proposed**, not approved. *(Historical: the combat pack and the Block 2 rulings have since been approved; see the status update above.)*
12. Equipment prices follow the estimation policy approved 2026-11-25: researched real-world prices are a separate matter from fictional game statistics, and the research item is closed.
13. Licensing is deferred until pre-release. Do not use real company names for fictional organizations. Rules describe fictional game situations, never real-world instructions.

If anything you read seems to contradict this list, **document the conflict and ask Jason**. Do not silently pick a side.

---

## 2. State of `main` when this handoff was written (historical)

All of the following were merged unless marked open at the time. Everything new in them was marked Proposed except where this handoff says Approved. See the status update at the top for the current state.

| Work | PR | State at the time |
|---|---|---|
| Numeric faction standing, -10 to +10 | 15 | merged |
| D20 initiative, surprise, delay/ready, joiners | 16 | merged |
| Starting inventories approved | 17 | merged |
| Stacked armor (sum, cap 3), provisional | 18 | merged |
| **Combat numbers pack**: F12A weapons, ranges, armor; F12B conditions, area effects, vehicles; `Mechanics/Combat-and-Health/FIREARM-COMBAT-STATS.json` | 19 | merged |
| **Block 1**: all 20 items the benchmark found missing (F07A, F11A, F12C, F13A, F14A, F15A, F15B, F15C, F16A, F19A, F20A, F23A, F28A, GM-11, GM-12, GM-13, `Resources/Reference/RANDOM-TABLES.json`) | 20 | merged |
| **Block 2**: F09B skill examples, F18A lifestyle costs, F19B travel and exertion, F28B tone and lethality dials, GM-14 first-session checklist, GM-15 desk reference and example of play, regenerated sheets and trackers, decision sheet `Development/Audits/BLOCK2-PROVISIONAL-ITEMS-DECISION-SHEET.md`, stale-text cleanup | 21 | open (since merged) |

**Which branch to start from (original instruction).** If PR 21 has merged, branch from `main`. If it has not, branch from PR 21's branch (`claude/project-thread-nqqwnb`), say so at the top of your pull request, and note that your PR sits on PR 21. Ask Jason which he wants if unsure. PR 21 has now merged, so branch from `main`.

**Where files live.**

- Rules: `docs/rules/core-rules/` (F-files, for example `F13A-Lingering-Injuries.md`), `docs/rules/world-systems/`, `docs/rules/characters/`, `docs/rules/publishing-and-tools/`.
- GM aids: `docs/gm-support/GM-NN-*.md`.
- Foundation and book outlines: `docs/foundation/`, `docs/publications/`, `docs/manuscripts/`.
- Design notes and registers: `notes/` (key files: `DESIGN-NOTES.md`, `GAP-REGISTER.md`, `GLOSSARY-AND-RULES-INDEX.md`, `HAZARDS-AND-ANIMALS.md`, `NPC-ARCHETYPES.md`, `ANOMALY-CATALOGUE.md`, `CANON-AND-SESSION-ZERO.md`, `PREGENERATED-CHARACTERS.md`).
- Tests: `tests/*.test.mjs`.

---

## 3. What remained when this handoff was written (historical: Blocks 3 and 4 are now merged)

Verified against the repository by the benchmark on 2026-11-30. The benchmark's four lists were: what is absent (20 items), what is needed before the books are final (19), what is started but incomplete (12) and what is nice to have (15). Blocks 1 and 2 covered the first two lists. What was left is below.

### 3.1 Block 3: "started but not complete" (12 items) — done in PR 23

None of these gates the books, but each is a half-built thing. Check each one on `main` before writing; Blocks 1 and 2 may already have closed part of it, and if so say so and do only what is left.

| # | Item | What exists | What is left to write |
|---|---|---|---|
| 1 | Hazards | 22 hazards H-01 to H-22 in `World/Setting/HAZARDS-AND-ANIMALS.md`, provisional | Core hazard rules (a Core-level section using the existing D20 harm roll: fire, drowning, suffocation, electricity, radiation, heat and cold) and the Survival Handbook catalogue outline |
| 2 | Animals | 12 entries AN-01 to AN-12, provisional; mounts and animal travel are in F19A | More wildlife only if Dead Zone needs it; cross-check that animal entries match F19A. Ask Jason before adding creatures |
| 3 | NPC archetypes | 12 archetypes, 36 profiles at Novice, Competent, Expert, provisional | An NPC template page and a plain encounter-danger guide with no challenge ratings (extend GM-02's short scaling section). Sample NPCs in Core is **Jason's decision (L11): do not decide it** |
| 4 | Anomalies | F25 framework, 12 catalogue entries, 20 reference tests | Anomaly Compendium production notes; reconcile anomalies A-02 and A-05 recovery with F14 (stress fully recoverable) and document the result |
| 5 | Glossary and rules index | `Rules/GLOSSARY-AND-RULES-INDEX.md` | Add the terms and conditions from F12A, F12B, Block 1 and Block 2; give every mechanic exactly one owning book |
| 6 | Session Zero | Approved worksheet and one-page campaign agreement in `Rules/CANON-AND-SESSION-ZERO.md` | A printable one-page Session Zero sheet and the full procedure for the GM Handbook. Do not change the approved worksheet's questions |
| 7 | Encumbrance | F17 load bands (normal, burdened, heavily burdened), provisional | The travel effect of each band, tied to F19B (speed and stamina). All new numbers marked (P) |
| 8 | Languages | 0-5 capability record per modality in DESIGN-NOTES | A short player-facing section and a character sheet field description (do not regenerate PDFs without Jason; describe the field) |
| 9 | Less-lethal variant | F12 noninjurious effects use stamina | One variant statement in F13 for a table that wants non-lethal play, consistent with the F28B lethality dials |
| 10 | Post-play corrections | The advancement ledger says corrections are recorded | One short paragraph in F10 on fixing a wrongly marked skill or a wrongly recorded roll |
| 11 | Zero Day adventure | 6 KB brief (`Development/ZERO-DAY-BRIEF.md`), F26 teaching sequence, GM-13 handout kit | A written scenario with handouts. Use the names and dates in GM-13 unless Jason changes them |
| 12 | Dead Zone history | Deferred by Jason's decision (history file 08) | **Do not start.** Leave deferred. Say "deferred by Jason" in your report |

### 3.2 Block 4: "nice to have" (15 items) — done in PR 25

The benchmark listed 15 optional topics. **Block 1 (PR 20) already wrote a first version of every one of them**, as optional Proposed files. So Block 4 was framed as: for each item, read the existing first version and complete the treatment in the book that owns it, without changing the numbers Block 1 already proposed.

| # | Topic | First version already on `main` | Block 4 work |
|---|---|---|---|
| 1 | Personal traits and backstory prompts | F07A | Core chapter 4 optional box; no new numbers |
| 2 | Age effects | F07A (none by default; optional review at 50+) | Keep as is; add to the Core creation chapter outline |
| 3 | Character death and successor | F07A | Link from F10 and Session Zero |
| 4 | Followers, allies, hirelings | F23A | GM Handbook chapter outline and examples |
| 5 | Law and legal consequences | F16A | Core summary paragraph plus GM Handbook chapter outline |
| 6 | Group, strategic and mass play | F12C force clashes cover the minimum | Probably does not fit Core; write a one-page proposal for a later book and **ask Jason** whether to proceed |
| 7 | Random tables and generators | GM-11 and `Resources/Reference/RANDOM-TABLES.json` | Add tables only where the GM Handbook outline calls for them; keep the JSON valid and in sync |
| 8 | Treasure and reward guidance | GM-12 | Recalibrate sizes against F18A lifestyle costs (GM-12 used percentages of starting funds because lifestyle was pending); mark changes (P) |
| 9 | Permanent injury list | F13A (lingering injuries) | Cross-reference; no new mechanic |
| 10 | Minion and mob rule | F12C | Add worked examples to the GM Handbook outline |
| 11 | Mounted and animal travel speeds | F19A | Survival Handbook outline entry |
| 12 | Infiltration and heist subsystem | F15C | GM Handbook module outline and one example heist |
| 13 | Shared party resource | F28A Team Resolve | Cross-reference only |
| 14 | Disease list | F20A (D-01 to D-12) | Survival Handbook catalogue outline |
| 15 | Scenario handouts and props | GM-13 | Done with the Zero Day scenario in Block 3 item 11 |

### 3.3 Not ChatGPT's: these needed Jason (see the status update for what is still open)

1. **Review of the combat numbers pack's 12 judgment calls** (F12A, F12B). *Approved in PR 24.*
2. **The three provisional rulings** in `Development/Audits/BLOCK2-PROVISIONAL-ITEMS-DECISION-SHEET.md`: the survival counter (Standard whole-day lookup), the stacked armor cap (recommended: approve, cap 3), and the workmanship thresholds (0.35, 0.15, Exceptional at 6, 11, 16). *Approved.*
3. **The Block 2 numbers:** lifestyle $1,400 / $2,600 / $4,200 / $7,500 / $15,000 per month; foot speed 4 km/h, terrain x1 / 0.75 / 0.5 / 0.25, pace stamina 1 / 2 / 5 / 10 per hour, 8-hour day; lethality dial boxes 4 / 3 / 2. *Approved.*
4. **Print test of the regenerated character sheet and trackers** (`docs/sheets/`). He must print and check them. *Still open.*
5. **Approval of the six pregenerated characters** (`World/Characters/PREGENERATED-CHARACTERS.md`, `Development/Audits/PREGEN-APPROVAL-REVIEW.md`). *Still open.*
6. **Human tabletop playtest PT-08.** Simulations do not count as playtests. Nothing in the rules has been playtested by humans, so never claim balance has been verified. *Still open.*
7. **The Block 1 judgment calls**, 15 of them, listed in PR 20's description. *Still open, except where PR 25 recorded decisions.*
8. **Open canon questions:** sample NPCs in Core (L11) and Lock and Security specialization tags are *still open*; the canon principles count was *confirmed at fifteen*; Dead Zone history is *deferred*.
9. **Signal Lost and Dead Zone rulebook chapters** are the era books' own work and come after Core is settled. *Still not started.*

---

## 4. How to write it (still the working rules)

### 4.1 Read first, in this order

1. `AGENTS.md` (development rules; includes the standing editorial rule that narrative text must match the voice of the existing approved prose, so read the real source before writing story text).
2. `Development/DESIGN-NOTES.md`, especially the decision records near section 4.2 and the Outstanding work list.
3. `Development/GAP-REGISTER.md`, `Rules/GLOSSARY-AND-RULES-INDEX.md`.
4. The F-file or GM-file you are about to extend, in full, plus one sibling Proposed file as a style model: `Rules/Combat-and-Health/F13A-Lingering-Injuries.md` is a good one.
5. `Development/Audits/BLOCK2-PROVISIONAL-ITEMS-DECISION-SHEET.md` (shows how a recommendation is laid out for Jason).

### 4.2 File and numbering conventions

- **New rules file for an existing mechanic:** same F-number with the next unused letter (F11A, F12B, F13A exist; use the next free letter). Name pattern: `F13B-Short-Title.md`. GM aids continue the GM-NN series (next free number after the highest existing one).
- **Top of every new file:** title line, a one-sentence "fictional game mechanics only" notice where relevant, then `**Status: Proposed, playtest required.**` and the canon you kept.
- **Marking:** put **(P)** beside every new number, threshold, cost, interval or judgment call.
- **End of every new file:** a numbered "Judgment-call register" listing every (P) item, then an "Acceptance" section naming the test file and what it checks, and "Not playtested; F36 must test ..." wording.
- **Decision records:** add a record in `Development/DESIGN-NOTES.md` following the 4.2B, 4.2C pattern. Do not edit older approved text except to add a pointer.
- **Docs index and pointers:** add the new file to the docs index and add a one-line pointer in the file it extends. Do not duplicate a mechanic: each mechanic has one owning file; cross-reference it.
- **Wording:** plain and playable: a rule, why it exists, a worked example. Express every bonus and penalty on the existing ladder (+30, +20, +10, 0, -10, -20, -30, -40) wherever a D100 check is involved. Harm uses the F12 and F13 arithmetic.

### 4.3 Hard rules

1. **Never overturn canon** (section 1). A proposal that would change canon is not written; it is a question to Jason.
2. **Every new number or judgment call is marked Proposed (P)**, listed in the file's register, and listed again in the pull request description. Nothing you write is Approved unless Jason has said so in writing in the repository or the thread.
3. **Never invent and present as approved.** If the repository does not define something you need, either mark your proposal (P) with its reasoning, or list it as a question for Jason. Prefer the smallest rule that works. Reuse existing dice and scales.
4. **Never copy text, tables or wording from other games.** Write original rules in your own words. Do not name other games' proprietary terms as if they were Blackbox terms.
5. **Do not mix real-world data and game statistics.** Real prices, weights and specifications need a source, URL and date. Everything else (harm, availability, era behavior) is a fictional gameplay statistic.
6. **Software stays optional.** The tabletop must work with paper and dice alone.
7. **Do not touch** the approved Session Zero worksheet questions, the 352 occupation profiles, the starting inventories, or the sheet PDFs without Jason.

### 4.4 Process

1. **One pull request per block, into `main`.** Branch names follow `claude/...` or `chatgpt/block-N-...`; use a descriptive branch.
2. **Commit often**, small commits with plain messages (one item or one file per commit is ideal). Jason also uses other tools on this repository, so frequent commits and a pushed branch protect the work.
3. **Run the repository test suite before every push.** All test files live in `tests/*.test.mjs` and run with Node (check `.github/workflows` for the exact command). Do not skip, disable or loosen a test to get green. If a test fails because your change is correct and the test is outdated, say so and ask Jason.
4. **Add a test for each new file** in the same style as `tests/block1-nice-reference.test.mjs`: recompute every number in your worked examples, check table coverage (for example a D20 table covers 1 to 20 exactly once), and check cross-references exist.
5. **Pull request description** must contain: a plain summary; which items it covers; what was already done and skipped; the full list of judgment calls that need Jason (numbered, with your recommendation and the arithmetic behind it); the canon list kept; the test result; and "Not playtested."
6. **Assign Jason** (GitHub user Stormchyld2) to the PR and request his review. Do not merge your own pull request.
7. **Stop and ask Jason for a ruling rather than guessing** whenever: canon seems to conflict; a needed number is undefined and no sensible proposal exists; an item needs Jason's ruling; or two files disagree. Ask one plain question with your recommendation and the options.
8. **Report after each block:** what you wrote, which sources you used, what you left out because it was undefined, conflicts found, and the list of rulings you need.

### 4.5 When you are finished

Report to Jason with: the PR link, a one-paragraph summary, the judgment-call list, the list of things only he can do, and the next block you propose. Then stop. Do not start a new audit and do not reopen foundation decisions. The goal is a complete, consistent rule set built from what is already decided.
