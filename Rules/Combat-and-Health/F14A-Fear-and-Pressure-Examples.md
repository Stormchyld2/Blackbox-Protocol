# F14A — Fear and Pressure Examples

Fictional game mechanics, not clinical assessment or advice. Companion to F14 and GM-04. **Status: Proposed, playtest required.** F14 already owns the mechanics: one WIL check per meaningful, distinct pressure event at intensity 5 (low), 10 (moderate) or 20 (high), stress 0 to 100, bands, recovery. This file adds no new numbers to that system. It gives the GM a table of worked examples so that "low, moderate or high" is a decision made against examples instead of a guess.

Stress stays fully recoverable. Nothing in this file creates permanent loss, a sanity pool, an insanity table or a forced behavior. Player agency stays intact (F14).

**Marking.** *(P)* marks a judgment call. Section 6 lists them.

## 1. Choosing the intensity

Ask three questions about the event, in order:

1. **Is it a distinct, consequential event?** Ordinary tension, a repeat of something already faced, or routine unpleasantness gets no check (F14).
2. **What is at risk right now?** Position or comfort points toward 5. Serious harm, loss or exposure to the character or someone they care about points toward 10. An immediate threat to life, or a loss that cannot be undone, points toward 20.
3. **How close and how sudden?** Something seen from a distance, expected, or already understood sits a step lower than the same thing arriving without warning. *(P)* Move the intensity **one step** (20 to 10, or 10 to 5) when the character is **prepared for that kind of event by occupation, training or direct recent experience**, and **one step up** (5 to 10, or 10 to 20) when it is close, sudden and personal. Never move more than one step in total, and never above 20 or below 5.

## 2. Examples by intensity

These are examples of the *fiction*, not a list of triggers. Use the closest row.

### Low pressure (intensity 5)

| Event | Notes |
|---|---|
| A tense but civil confrontation with someone who has authority over the character | Pressure, not danger |
| A near miss: a vehicle swerves, a ledge gives, a shelf falls an arm's length away | Over before it matters |
| Being followed for a few blocks by someone who might be nothing | Uncertain threat |
| Finding evidence of a break-in at home or at work | Violation without a present threat |
| A public embarrassment or accusation in front of colleagues | Social, no physical risk |
| Working in total darkness or a collapsed space for the first time | New and unpleasant, manageable |
| Hearing a gunshot at a distance | Alarming, not close |
| A sudden loud alarm in a place that should be quiet | Startle |

### Moderate pressure (intensity 10)

| Event | Notes |
|---|---|
| Being shot at, or threatened at close range with a weapon | Present danger, escape possible |
| Finding a body or serious scene of violence the character did not expect | Shock, no immediate threat |
| A trusted person turning on the character, or a betrayal confirmed | Loss of footing |
| Being trapped for an extended time with no clear way out | Rising helplessness |
| Realizing the character has been deceived at serious cost to others | Guilt and exposure |
| Watching an ally take a serious injury | Close and personal |
| A vehicle crash the character survives | Sudden, bodily |
| Facing an inexplicable event in an optional anomaly scenario (F25) that is distinct and close | Only when the scenario calls for it |

### High pressure (intensity 20)

| Event | Notes |
|---|---|
| The character's own life in immediate doubt: unstable at zero HP and aware of it, trapped in a failing structure, held at gunpoint with a fired weapon in the room | Immediate and personal |
| Witnessing the death of someone close | Irreversible loss |
| Being forced to choose between two people in immediate danger | No safe choice |
| Being hunted by someone who has already hurt the character, with no safe place left | Sustained, personal |
| Waking at the center of a disaster the character cannot affect | Overwhelming scale, personal stake |
| A direct confrontation with an anomaly in an optional horror scenario, at the scenario's climax | Only when the scenario calls for it and the table agreed to it (F14, F25) |

## 3. Reading the result

An example roll for a character with P = 50 (bands: composed 0 to 24, strained 25 to 49, pressured 50 to 74, overwhelmed 75 to 100):

| Event | Intensity | WIL check result | Stress gained | Resulting band (start 0 unless stated) |
|---|---:|---|---:|---|
| Distant gunshot | 5 | Failure | 5 | Composed |
| Close threat with a weapon | 10 | Standard success | 5 | Composed |
| Close threat with a weapon | 10 | Failure | 10 | Composed |
| Witnessing a death | 20 | Failure | 20 | Composed |
| Witnessing a death | 20 | Critical failure | 25 | Strained |
| Witnessing a death, with stress already 40 | 20 | Failure | 60 | Pressured |

Remember the benefit of a good roll: strong, exceptional or critical successes add nothing. The band penalty (−5, −10, −20) applies only to tasks the pressure actually affects.

## 4. Handling it at the table

- **Stakes first.** State the intensity and what is at risk before the player rolls.
- **One check per event.** A fight does not call for a WIL check each round. The distinct events within it (a close shot, an ally down, being cornered) each qualify once.
- **Offer the exits.** The player decides whether the character pauses, seeks support, withdraws or continues with the band penalty.
- **Aftermath.** Recovery follows F14. A scene in which the characters can sit quietly, eat and sleep does the work; GM-04 section 5 is the table.
- **Safety.** The table's agreed boundaries from Session Zero come first. Any example here may be omitted, abstracted or handled off-screen (F14).

## 5. Where this lives

GM-04 carries a short pointer to this table. The printable GM table for intensity 5, 10 and 20 is section 2 as written.

## 6. Judgment-call register

1. Preparedness lowers the intensity one step, and a close, sudden, personal event raises it one step; never more than one step total and never outside 5 to 20.
2. The placement of every example in a tier. The tiers themselves are F14 canon; the placement is a recommendation the GM can override.
3. Anomaly examples appear only for optional horror scenarios and only as distinct events the scenario calls for.

## 7. Acceptance

`tests/block1-reference.test.mjs` checks that the table has examples in all three tiers, that the worked results match the F14 formulas, and that the intensity steps stay within 5 to 20. No human playtesting has taken place.
