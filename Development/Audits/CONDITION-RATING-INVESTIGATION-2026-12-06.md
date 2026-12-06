# Condition Rating — investigation, Resolve status and provisional conventions (2026-12-06)

Register entries: **N-011** (Condition Rating, material), **N-012** (Resolve status), **N-013** (pregen and sheet conventions). Creator directive of 2026-12-06. No rule was added or changed.

## 1. Condition Rating (N-011) — material finding

**Question.** A D20 Condition Rating system (numeric rating, D20 resolution, escalating psychological and physical consequences, a consequence table, recovery and stabilization, era applicability) was reported as developed earlier. Was it lost, superseded, renamed, incompletely documented, or never promoted into canon?

**Searched (all revisions, all branches).** Blackbox-Protocol: 1,605 commits across 74 branches (searched with `git log --all -S` for "Condition Rating", "ConditionRating", "condition_rating", "condition track", "condition table", "condition consequence", "Stability Threshold", "Health Status", "pressure die"); the working tree; the archived drafts under `Development/`. Companion repositories: Blackbox-GM-Command (294 commits, code and docs), blackboxprotocol-ttrpg (website, 1 commit), Blackbox-Publisher (35 commits), Blackbox-Character-Creator (empty: no commits).

**Evidence.**

| # | Finding | Source |
|---|---|---|
| 1 | The words "Condition Rating" first appear on 2026-12-03, only in software and ownership records (GM Command decision D11, `GLOSSARY-AND-RULES-INDEX.md`, `GAP-REGISTER.md`). Every one states the numeric source is unlocated: "do not substitute or invent." No rule text, table or procedure exists under that name in any revision. | commits 94dbba02, 60257572, 2b997d00; GM Command `docs/BLACKBOX-OS-CAPABILITY-AUDIT.md` |
| 2 | The only numeric form found is a software mockup, `BLACKBOX OS Character Dashboard.png` (website repo). It shows "Condition Rating (D20) 1" beside "Health Status: Uninjured", "Stability Threshold 12" and "Initiative (D20) +6", on a five-attribute model (PHY, AGI, INT, PER, WIL) that is not the canonical seven. The GM Command roadmap already flags that model as an older idea needing confirmation. The mockup has no table, scale or consequences. | website repo `mockups/`; GM Command `ROADMAP.md` line 163 |
| 3 | A separate **D20 psychological pressure die** was proposed and then **removed** on 2026-11-24 (R05: "Remove separate D20 pressure die proposal. Use existing D100 attribute/skill resolution and dedicated stress/resilience records; no new universal die"). DESIGN-NOTES 2.5 marks it Resolved: removed. | commits 51b4d5e2, 6de9cd67; DESIGN-NOTES 2.5, R05, F14 |
| 4 | Each element in the historical description has an approved canonical home today: psychological consequences — Stress 0–100 with Resilience P bands (Composed, Strained −5, Pressured −10, Overwhelmed −20; DESIGN-NOTES 4.4, GM-04); physical consequences and their table — injury severity 1 minor to 7+ critical with penalties and minimum rest (4.3, F13); recovery and stabilization — F13 stable rest, instability, deterioration boxes, definitive care; era and lethality applicability — F28B dials and F13A/F20A; D20 initiative — IM = floor((I−50)/10) (4.1A). | DESIGN-NOTES 4.1A, 4.3, 4.4; F13; F28B; F20A |
| 5 | "Stability" survives as a GM-facing word for injury instability and deterioration boxes (GM-03). It is not a threshold number. | GM-03 |

**Classification.**
- Lost in repository consolidation: **no evidence** (no revision contains such text).
- Superseded by an approved replacement: **yes for the psychological D20 die** (R05, removed) and, in effect, for the rest: the described functions are covered by Stress/Resilience, injury severity, F13 stabilization and F28B.
- Renamed or incorporated: **partly** — the mockup's "Condition Rating", "Stability Threshold" and "Health Status" correspond in function to injury severity, Resilience/Stress band and deterioration state, but no source states the mapping.
- Incompletely documented: **only outside this repository, if at all** (earlier chat discussions are not searchable from here).
- Never formally promoted into canon: **yes, the numeric D20 Condition Rating as named.**

**Confidence.** High that no approved Condition Rating rule exists in any of the repositories above. Unknown whether a fuller design existed only in earlier design conversations, which cannot be searched here.

**Recommended resolution (creator decision).** (A) If you hold the original discussion or text, supply it; I will review it as a candidate and reconcile it against R05 and 4.3/4.4 before any adoption. (B) Otherwise retire the name: the widget and sheet show the canonical injury severity, stress band and deterioration state under their own names, and "Condition Rating (D20)" is recorded as a superseded software-mockup term. No replacement number is invented either way. Until decided, the five-page sheet carries no Condition Rating field (page 1 holds the canonical injury and condition record).

## 2. Resolve (N-012)

| Question | Answer | Source |
|---|---|---|
| Approved? | The *decision* is approved (Jason, 2026-11-30): no hero resource in Core; Resolve exists as an optional module. | F28A header |
| Numbers | Pool 0–3, refresh to 2, earn on accepted complication, Edge +10, Steady halve stress, Team Resolve: **Proposed**, playtest required. | F28A §5, §6 |
| Under F28 presets | **Off** in Quick Start, Casual, Standard, Advanced and Simulation. **Optional in Custom, "proposed procedures excluded."** | F28 matrix, Resolve row |
| Under F28B dials | Intended selection: On at Forgiving, Off at Standard and Unforgiving. Explicitly does **not** ratify F28A. | F28B |
| Required anywhere? | No. | all of the above |

Consequence for the sheet: the Resolve box is not a default Quick Start element. It is correctly labeled optional; its presence is not approval. If kept on the page-1 layout it should be treated as "table option, off unless enabled".

## 3. Provisional conventions (N-013)

The five-page sheets, generator and tests are preserved as **provisional playtest assets pending final mechanical reconciliation**; no further formatting work is planned. The six pregens (Dana, Marcus, Elena, Tomas, Priya, Samuel) are approved as the selection only; their statistics are not mechanically certified until the underlying systems are final.

| Convention | Why provisional | Reconciliation |
|---|---|---|
| Item masses use the heaviest catalogue model per kit item | Arbitrary maximum; several items have multiple catalogue models | Assign specific canonical SKUs per kit item when equipment and catalogue reconciliation completes; recompute carried mass |
| Cash and bank split ($2,500 total, player divides) | Rule is approved (F18, D1); the pregen split is unassigned | Assign a split per pregen, or leave to the player, once D1 procedure is final |
| Income, lifestyle and debts blank (GM-set) | Pregen document defers them | Set from F18A bands by occupation |
| Languages blank | Pregen document records none | Assign from the language rules during pregen reconciliation |
| Specializations blank | Pregen document records none | Assign from occupation grants (creation step 08) |
| Pregen statistics | Selection approved, validity not | Re-verify attributes, skills, competencies, kit and CDR against the final creation rules after systems finalize |
| Resolve box, no Condition Rating field | See sections 1 and 2 | Per decisions above |
