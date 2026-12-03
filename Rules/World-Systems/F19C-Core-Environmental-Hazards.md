# F19C — Core Environmental Hazards

Fictional game mechanics only, not safety or medical advice. **Status: Proposed, playtest required.** Canon kept: D100 checks on R03, D20 environmental harm under F12, injury and recovery under F13, stress fully recoverable under F14. No new die, track, harm adjustment or automatic death.

## Procedure (P)

Describe a warning, the threatened character, a feasible way to avoid the hazard, its harm profile and the next consequential exposure interval before resolution. Routine avoidance needs no roll. If an uncertain attempt can prevent exposure, resolve the applicable ordinary D100 skill check; failure leaves the character exposed. For ongoing internal exposure use F13's CON resistance procedure instead of a second avoidance check for the same event. For an area effect use F12B, not a separate roll against each source. Record the event and next review on the F11 clock. End the exposure when the character is clear; persistent conditions and recovery follow their owning rules.

| Hazard | Core adjudication |
|---|---|
| Fire | Use H-01/H-15's declared profile for contact with the hazard. If the character is Burning, F12B owns its recurring harm and ending condition. Do not count the same burning event twice. |
| Drowning | Use H-18's Moderate or High profile for a consequential water exposure. Allow Athletics or Survival for feasible avoidance; ongoing inability to breathe uses F13 exposure. |
| Suffocation | Use F13 exposure with a Moderate or High profile (P), selected and declared from fictional circumstances. Do not charge a separate drowning event for the same inability to breathe. |
| Electricity | Use H-09/H-10's declared profile; use F12B only when the source is an area effect. |
| Radiation | Use F13's exposure and illness framework with a declared Moderate or High profile (P) for harmful fictional exposure. No real doses, thresholds or universal schedule; delayed effects require an established exposure record. |
| Heat and cold | H-05/H-06 own the Moderate harm profile when actual harmful exposure occurs. Use F20 for changed ration demand and F19B for travel exertion; weather alone never automatically causes HP loss. |

Apply F12 protection only where the gear genuinely covers the harm type. Direct environmental harm has no degree bonus. Apply F13 severity to penetrating harm; no automatic death or stamina-to-HP conversion. Use F14 only for a distinct pressure event, not for every harm roll.

## Example

A character fails an avoidance check for a Moderate environmental hazard. D20 12 gives base 3, Moderate adds 1, applicable protection 1 leaves 3 penetrating harm: a moderate injury under F13. If instead the event is an ongoing F13 exposure and the resistance result is standard success, halve the total before subtracting protection: floor(4/2) − 1 = 1 penetrating harm. These are illustrative existing numbers, not new calibration.

## Judgment-call register

1. (P) Unified declaration and no-double-counting procedure.
2. (P) Suffocation and radiation profile guidance: Moderate or High; these reuse existing harm bands rather than introducing real-world thresholds.

## Acceptance

`tests/block3-reference.test.mjs` checks example arithmetic and the hazard references. Not playtested; F36 must test warning clarity, repeated-exposure pacing and avoidance choices.
