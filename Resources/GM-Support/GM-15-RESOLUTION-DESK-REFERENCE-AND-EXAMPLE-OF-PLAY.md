# GM-15 — Resolution Desk Reference, Worked Examples and an Example of Play

Printable aid, Phase 02 deliverable 2 plus the worked examples and example of play the benchmark found missing. **Status: Proposed.** The examples use R01 to R06, F11, F12, F12A, F13 and F14; any F11A standard-action or provisional F11 procedure remains subject to its owning source's approval status; the only new material is the example's story. It cites its sources, adds no mechanic and uses no real person or event.

## 1. Desk reference: one task in six steps

| Step | Ask | Rule |
|---|---|---|
| 1. Stakes | What does success or failure change? If nothing, or only one thing can happen, do not roll. | R01 |
| 2. Approach | What is the character actually doing? Name one lead skill by the task, not the occupation. | 3.2, F09B |
| 3. Difficulty | Choose one R03 step for the task: +30, +20, +10, 0, −10, −20, −30, −40. | R03 |
| 4. Modifiers | Add distinct ones once each: helpers (+5 each, max +10), specialization or competency bonus (one, the highest; competency level I +0, II +5, III +10, IV +15, V +20, untrained +0), cover (−10, −20), tools, aim (+10). Do not double count. | R02, R03, F11A |
| 5. Roll | One D100. At or under the target (clamped 1 to 99) succeeds. Read the degree (R06). | R06 |
| 6. Result | State the consequence. Retry only after changed circumstances (R02). Optional D20 circumstance die only if an outside factor matters (R04). | R02, R04 |

Success degrees at target T: critical 01; exceptional 02 to floor(T/5); strong up to floor(T/2) (for T of 5 or more); standard up to T. For T = 50: critical 01, exceptional 02 to 10, strong 11 to 25, standard 26 to 50.

## 2. Six worked examples

1. **Standard check.** Search 55, a hidden letter in a cluttered office, standard difficulty (0), target 55. Roll 31: standard success. Degrees at 55: exceptional 02 to 11, strong 12 to 27, standard 28 to 55.
2. **Helpers and difficulty.** Mechanics 55, a difficult repair (−20), two helpers (+10 in total): 55 − 20 + 10 = 45. At 45: exceptional 02 to 09, strong 10 to 22, standard 23 to 45. Roll 40: standard success.
3. **Opposed.** A hider's Stealth 45 against an observer's Search 40. Both roll; the better degree wins, ties keep the status quo (F11 4.2, R01). Stealth rolls 30 (standard, T 45); Search rolls 20 (strong; at 40 exceptional is 02 to 08, strong 09 to 20). The observer's strong beats the hider's standard: the observer spots the hider.
4. **No roll.** The ledger page is in the drawer the player opened. The essential clue needs no check (F15); a Search roll would only decide whether they notice a second, nonessential detail.
5. **Push.** Persuasion 35, a wary clerk (−10), target 25, roll 61: failure. The player pushes: declares the extra risk (the clerk will remember the face) and rolls again at 25. Roll 14: success, with the declared cost applying. A second failure would carry the declared consequence; a critical failure cannot be pushed (R02).
6. **Extended task.** Rebuild a radio mast: lead skill Electronics, target six progress, one roll per interval. Intervals: strong (+2), failure (0), exceptional (+3), standard (+1). Total 6 after four intervals; done.

## 3. An example of play

Setting: contemporary, Standard mode, Tense tone, Standard lethality. The party is one character for clarity.

**The character.** Mara Osei, a private investigator. STR 40, CON 45, DEX 55, INT 65, PER 60, WIL 45, PRE 40 (350 total). Derived: Health max floor((40+45)/10) = 8; Stamina floor((45+45)/2) = 45; Resilience floor((45+45)/2) = 45; Initiative floor((55+60)/2) = 57, so IM = floor((57−50)/10) = 0. Skills: Search 55 (PER 60 base 30 plus 25), Research 52 (base 32 plus 20), Firearms 37 (base 27 plus 10), Persuasion 35 (base 20 plus 15).

**The brief.** A client says a warehouse owner skimmed funds. Mara wants proof. Three approaches: search the warehouse office, trace the shell company, or talk to a clerk.

**Scene one: the office.** Mara searches the office by lamplight, standard difficulty, Search target 55. The player rolls **31**: a standard success (standard is 28 to 55). She finds a ledger page. Nothing was gated behind a roll (F15); the roll decides how much she notes about the second drawer too.

**Scene two: the records.** Tracing the shell company at the county office is challenging (−10): Research 52 − 10 = 42. The player rolls **67**: failure. The clue is still reachable (the clerk route), but the failure costs the afternoon: time passes (F11). No retry on the same route unless something changes (R02); she changes route and speaks with a clerk. Persuasion 35, the clerk wary (−10), target 25; roll **14** (at 25: exceptional 02 to 05, strong 06 to 12, standard 13 to 25, so 14 is a standard success). The clerk shares the name of a courier.

**Scene three: the shot.** Back at the warehouse a man fires through a door. The GM calls a pressure event, intensity 10 (F14A moderate): one WIL check, target 45, roll **52**: failure, so Mara gains the full 10 stress. Her bands: composed below ceil(45/2) = 23, so she is still composed.

*Initiative.* Mara rolls D20 **12** plus IM 0 = 12. The gunman, Initiative 50 (IM 0), rolls **9**. Mara acts first (F11).

*Attack.* Mara takes a main action: aim (F11A, +10 to her next ranged attack). Next round she fires: Firearms 37 + 10 = 47 (aim), near range +0 for a handgun, standard difficulty. She rolls **18**; target 47: exceptional 02 to 09, strong 10 to 23, standard 24 to 47, so 18 is strong (+1). The gunman has no defense: he is surprised by the aimed shot, and the GM rules he has not declared a reaction. Harm: D20 **14** gives base 3; handgun profile High (+2); strong degree (+1); armor 1 (a heavy jacket). Loss = max(0, 3 + 2 + 1 − 1) = **5**.

*Consequence.* The gunman has Health 7 and drops to 2. A post-protection loss of 5 is severe (4 to 6): −20 to his tasks. He drops the weapon and surrenders. Mara spends a main action to disarm and search him: no roll, the situation does not call for one.

**Close.** The GM records changed world facts (the warehouse owner is now wary), Mara's stress of 10, one handgun round used, the afternoon lost and the faction standing of the owner's firm toward Mara (−2, a significant event, F23). The session ends with the ledger page and a courier's name as two hooks.

## 4. Judgment-call register

1. The six steps are an order of questions, not new rules.
2. The example's difficulty choices and the GM's rulings (no roll for clue, no defense for a surprised gunman, −2 standing) are story choices within existing rules.
3. The character's numbers are illustrative.

## 5. Acceptance

`tests/block2-calibration-reference.test.mjs` recomputes every number here: attributes sum to 350, derived statistics, the category boundaries at each target, the aim and harm arithmetic, and the severity band. Not playtested; F36 must test the examples at the table with a first-time GM.
