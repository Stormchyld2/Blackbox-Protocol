# F13A — Lingering Injuries (optional addendum)

Fictional game mechanics only, not medical advice. Addendum to F13. **Status: Proposed, optional, playtest required.** F13 has HP, severity, injury penalties and reassessment, but no list of what a badly hurt character is left with. This file adds one optional list and one recovery procedure that reuse F13's own pieces. It adds no new die beyond a D20 table pick, no pool and no permanent loss by default.

Canon kept: harm and recovery numbers are F12 and F13's; stress is separate (F14) and stays fully recoverable. A table that does not want lingering injuries ignores this file and nothing else changes.

**Marking.** *(P)* marks a new number or judgment call; section 6 lists them.

## 1. When it applies *(P)*

A **lingering injury** can arise when an injury episode ends in one of these ways:

- The character took **critical** harm (7 or more penetrating harm in one event, F13).
- The character reached **zero HP and gained two or more deterioration boxes** before being stabilized.
- The GM judges a specific event (a crush, a severe fall, a serious burn) warrants one and says so before it happens.

At the end of the episode (when the character is stable and above zero HP, or the scene ends), the GM either picks an entry from section 2 that fits the fiction or **rolls one D20** on the table. At most **one** lingering injury arises per episode. If the table prefers drama over variety, the GM always picks.

## 2. The list

Each entry is a functional effect on specific tasks. It uses the existing **−10** moderate injury penalty size, applies only to directly affected tasks, and counts as the character's **one** injury penalty for those tasks (it does not stack with an ordinary F13 penalty; apply the larger).

| D20 | Lingering injury | Affected tasks (−10) | Notes |
|---|---|---|---|
| 1–2 | **Weakened arm or hand** | Heavy lifting, Close Combat with that hand, tasks needing a firm grip | Left or right as the fiction chooses |
| 3–4 | **Damaged leg or foot** | Athletics, running, climbing; and the walking allowance is reduced by 1 m (minimum 1) *(P)* | Leg splint or support can reduce to −5 during use |
| 5–6 | **Torso strain** | Endurance and strenuous tasks; stamina recovery per hour is reduced by 1 (minimum 1) *(P)* | |
| 7–8 | **Head injury** | Concentration tasks (INT checks needing sustained effort) and WIL checks against stress | Not a mental illness; a physical injury with agreed support (F14) |
| 9–10 | **Sight impairment** | Sight-based tasks | Corrective equipment can remove the penalty |
| 11–12 | **Hearing impairment** | Hearing-based tasks | Equipment can reduce it |
| 13–14 | **Fine control loss** (tremor, numbness) | DEX tasks needing fine control (Crafting, Firearms, Electronics) | |
| 15–16 | **Chronic pain** | Any check made after strenuous exertion, until the character has rested an hour | Eases with rest and care |
| 17–18 | **Scarring or disfigurement** | PRE checks where appearance matters (GM call; rarely) | Often a story choice, not a roll |
| 19–20 | **Complication** | The GM chooses a setback tied to the event: an infection scare (F20A), a medication dependency, a nerve problem | Resolves as an ordinary condition |

## 3. Recovery *(P)*

Lingering injuries are not permanent by default. They are **persistent conditions** in the F13 and F14 sense: they clear through reassessment, not through the passage of time alone.

- **Recovery progress.** A lingering injury needs **3 progress** to resolve.
- **Reassessment interval.** Each **28 days** of eligible rest (F13), the patient may attempt **one** recovery check. Qualified care adds to the check; without it the check is harder.
- **The check.** If a qualified provider is available with adequate supplies, they make **one Medicine check** at standard difficulty. If not, the patient makes **one CON check** at challenging (−10). A strong or better success gives **2 progress**, a standard success **1**, a failure **0**. A critical failure is a declared setback (the injury needs one more progress), never a new injury.
- **Partial relief.** At 1 or 2 progress, the effect is **halved** (−5 instead of −10, a reduction of 1 m becomes 0 for walking after the first progress).
- **At 3 progress** the injury resolves and is removed.
- **No double credit.** One reassessment per interval; no repeated rolls for the same interval (F13).
- **Support and aids.** Equipment, therapy and workarounds (a cane, corrective lenses, a brace) can reduce the effect immediately while the character is using them. They do not count as progress.

## 4. Optional: table-agreed lasting effect

Where the player and the GM both want a lasting consequence (the character wants to keep a limp, a scar or a disability as part of who they are), they may agree to record it as a **permanent trait** instead of using section 3. In that case:

- The functional effect is at most **−10** on the named tasks and the character can still do those tasks with the penalty. Accommodations (tools, help) may reduce it.
- It is written on the character record as an agreed trait with the player's consent, not as a punishment.
- It is **never** automatic, never from a roll, and never forces the player to change what the character does.

This keeps the game's rule that lingering consequences are agreed, not imposed, while still letting a table choose permanence.

## 5. Worked example

A character takes 8 penetrating harm in one event (critical), is stabilized with two boxes and is then at 1 HP. After the scene the GM rolls D20: 6 (torso strain). The character has −10 on Endurance and strenuous tasks and stamina recovers 1 less per hour. After 28 days of rest with a competent medic (Medicine 55, standard), the check succeeds on a standard result: 1 progress, effect halves to −5. After another 28 days a strong result gives 2 progress, reaching 3: resolved.

## 6. Judgment-call register

1. Trigger conditions: critical harm, two or more deterioration boxes, or GM judgment.
2. The ten entries and their D20 spread, and the −10 functional penalty size.
3. The walking allowance reduction of 1 m (minimum 1) and the stamina recovery reduction of 1 per hour (minimum 1).
4. Recovery: 3 progress, 28-day interval, Medicine standard with care or CON challenging without.
5. Halving at partial progress.
6. Optional agreed permanent trait capped at −10 and never imposed.

## 7. Acceptance

`tests/block1-nice-reference.test.mjs` checks that the D20 table covers 1 to 20 exactly once, and the progress arithmetic for the worked example. Not playtested; F36 must test whether lingering injuries slow play or add stories.
