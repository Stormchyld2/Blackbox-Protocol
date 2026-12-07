# F28B — Tone and Lethality Dials

Fictional tabletop reference. Companion to F28 (complexity presets), F03 (agency and GM authority), CANON-AND-SESSION-ZERO and the Session Zero worksheet. **Status: approved by Jason 2026-11-30 (Block 2 ruling 6, as drafted); numbers still need playtest. Originally Proposed.** Session Zero asks about tone, realism and complexity in words only. This one-page file turns the tone and lethality answers into **three dials with three settings each**. Every setting is either an existing rule switched on or off, or a named, small change to one existing number. Defaults are the approved canon, so a table that does nothing plays the standard game.

**Marking.** *(P)* is a new number or judgment call. Section 4 lists them. Dials change presentation and risk only: they never change D100 skill arithmetic, the R03 ladder, the harm formula or the approved training and advancement numbers. Dials are chosen at Session Zero, written on the one-page campaign agreement and revisited by table agreement at any time (F03, F28 changes procedure).

## 1. The three dials

| Dial | Left | **Default** | Right |
|---|---|---|---|
| **Tone** | Grounded | **Tense** | Harrowing |
| **Lethality** | Forgiving | **Standard** | Unforgiving |
| **Complexity** (existing F28 preset) | Casual | **Standard** | Simulation |

Complexity is F28's own preset list and is only listed here so the page covers all three Session Zero answers.

## 2. Tone dial

Tone controls how often and how hard the GM brings pressure, and whether the anomalous is in play. It adds no number.

| Setting | Pressure events (F14) | Circumstance D20 (R04) | Anomalies (F25) | Table feel |
|---|---|---|---|---|
| **Grounded** | The GM calls an event only for a clear threat; intensity 5 is common, 20 is rare | Rarely, only for time and resource costs | Off | Competence, problem solving and the world as it is |
| **Tense** *(default)* | The GM calls events for threats and hard choices; the three approved F14 intensities (5, 10, 20); F14A supplies proposed examples | When an independent uncertainty matters | Optional, grounded or ambiguous readings | The standard game |
| **Harrowing** | The GM calls events more readily and favors intensity 10 and 20 | Whenever a scene could turn on an outside factor | On, any reading the table chose | Dread, isolation, loss |

Content boundaries and safety tools (F03, the worksheet) override tone at all times. Tone never forces violence, a lasting mental condition or a character's loss of control: F14's player-chosen responses stay (a major event creates, at most, an agreed fictional pressure condition, DESIGN-NOTES 4.4a).

## 3. Lethality dial

Lethality is how close harm brings a character to death and how much it costs afterward. Nothing here changes harm rolls, armor or Hit Points.

| Lever | Forgiving *(P)* | **Standard (canon)** | Unforgiving *(P)* |
|---|---|---|---|
| Deterioration boxes for an unstable character (F13) | **4** | **3** | **2** |
| Lingering injuries (F13A) | Off | Off, GM may turn on | On |
| Resolve module (F28A) | Intended on, the individual pool, once F28A is completed and approved; until then only as an explicit playtest (Custom) selection with table agreement | Off | Off |
| NPC morale and surrender | NPCs break off or surrender after a clear loss of one participant or the leader (GM judgment, no roll) | GM judgment | NPCs fight on unless there is a reason not to |
| Stabilizing (F13) | Medicine check gets +10 *(P)* | As canon | As canon |
| Stress | Unchanged (always fully recoverable) | Unchanged | Unchanged |

The F28 manifest keeps the Resolve option proposed and off in every preset (Custom only as an explicit playtest), so choosing Forgiving does not switch Resolve on by itself; the dial then still sets the box count and the stabilization modifier. The approved dial settings identify intended module selections; they do not independently ratify F28A Resolve or F13A lingering-injury procedures, which remain proposed. Use those detailed procedures only as explicitly agreed playtest content or authorized house rules until approved. F07A's approved optional Gentle and No death alternatives govern the outcome at the configured deterioration limit when selected; the dial governs the box count and stabilization modifier.

Two safeguards hold on every setting.

1. **No setting kills automatically.** Under Standard mortality, death comes through F13 instability, the configured deterioration limit and the GM's recorded reason; apply F07A's approved alternative outcome when selected. No setting introduces an automatic instant-death roll. At two boxes (Unforgiving) a medic with supplies can still try to stabilize on the main action in each of those rounds.
2. **Stress is never made permanent.** Stress remains fully recoverable (canon). The tone dial changes how often stress is pressured, never whether it can be recovered.

Examples. A medic with Medicine 60 tries to stabilize a fallen character. At **Forgiving** the check gets +10, so the target is 70 (70% success), and the character has four boxes. At **Standard** the target is 60 with three boxes. At **Unforgiving** the target is 60 with two boxes; one helper (R02, +5) makes it 65, and one box is marked at the end of each round the character is still unstable (F13), so there are two attempts.

## 4. Judgment-call register

1. Boxes 4, 3 and 2 across the lethality settings; canon default is 3.
2. +10 to stabilize at Forgiving.
3. Resolve on at Forgiving, off elsewhere; lingering injuries on at Unforgiving.
4. NPC morale at each setting is GM judgment, no new roll.
5. The tone settings' pressure frequency guidance (no formula).

## 5. Campaign agreement line

Add two lines to the Session Zero campaign agreement: **Tone: ____ (Grounded, Tense or Harrowing). Lethality: ____ (Forgiving, Standard or Unforgiving).** Optional notes: any lever changed from the table above.

## 6. Acceptance

`tests/block2-calibration-reference.test.mjs` checks the box counts, the stabilize arithmetic and that the default column equals the approved canon. Not playtested. F36 must test whether two boxes makes the game feel lethal without becoming a coin flip, and whether four boxes removes all tension from a fall.
