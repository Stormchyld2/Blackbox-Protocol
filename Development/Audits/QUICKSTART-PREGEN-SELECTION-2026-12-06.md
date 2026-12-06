# Quick Start pregenerated characters — selection proposal (2026-12-06)

**Status.** **Selection APPROVED by the creator 2026-12-06** (the original six: Dana, Marcus, Elena, Tomas, Priya, Samuel). Approval covers the selection, not the final mechanical validity of their statistics; see CONDITION-RATING-INVESTIGATION-2026-12-06.md section 3 for the provisional conventions. The other four characters are preserved for future use.

## Search for a prior authoritative selection

- `Development/GAP-REGISTER.md` (F9): Quick Start and Zero Day require "six pregens built with the standard creation procedure and approved packages, one per major family used in Zero Day".
- `Development/Audits/PREGEN-APPROVAL-REVIEW.md`: review 1 covers "the original six"; review 3 (2026-12-01) added four, making ten. The original six are the first six entries of `World/Characters/PREGENERATED-CHARACTERS.md`.
- `BLOCK3-COMPLETION-REVIEW.md` lists "approve six pregens" as an open item. No branch or record names a different six. No document names the Quick Start six explicitly.

**Reading of the records:** the only recorded six is the original six, so I propose preserving them. No material mechanical problem was found (`tests/pregen-canon-reference.test.mjs` validates attributes, derived values, and, after this change, carry weights for all ten).

## Proposed six

| Character | Occupation (family) | Strongest skills (approx., from the pregen sheet) | Role in a group |
|---|---|---|---|
| Dana Reyes | Private Investigator (Investigator) | Search 55, Persuasion 50, Computing 50 | Evidence, interviews, records |
| Marcus Oyelaran | Radio Communications Specialist (Technology Specialist) | Electronics 72, Mechanics 67, Communications 62 | Technical and signal analysis |
| Elena Vasquez | Firefighter (Emergency Responder) | Search 65, Medicine 57, Communications 52, Athletics 50 | Rescue, first aid, physical and defensive capability |
| Tomas Whitfield | Chef (Civilian) | Crafting 60, Persuasion 60 | Social contact, an ordinary civilian point of view |
| Priya Nair | Automotive Mechanic (Tradesperson) | Search 55, Mechanics 55, Crafting 52 | Vehicles, repair, practical tools |
| Samuel Okafor | Nurse (Medical) | Search 62, Medicine 62, Persuasion 62 | Medical care, calm social presence |

Coverage: investigation (Dana), technical and forensic (Marcus, Priya), medical (Samuel, Elena), social (Tomas, Samuel, Dana), physical (Elena's Athletics). Six different occupation families, each with a distinct contribution; PRE ranges 30–50. Skill figures are the top entries on each sheet's skill line, read directly; I have not yet checked every Zero Day task against them.

## Weakness and optional swap

The original six have **no trained combat specialist**: none lists Close Combat or Firearms among its trained skills (they sit at the base value, half the governing attribute), and the highest physical skill is Athletics 50 (Elena). Imani Brooks (Police Officer, Law Enforcement; Search 57, Persuasion 47, Firearms 45) is the only one of the ten with a trained weapon skill in her top five. If you want a combat-capable character in the Quick Start, the proposed swap is Imani for Tomas (his Persuasion 60 overlaps Samuel's 62 and Dana's 50). This is your call; I recommend keeping the original six unless playtest shows a combat gap, because it is the recorded selection and Zero Day is not combat-centered.

## Other checks done

- Carry weights for all ten pregens converted from kilograms to pounds and ounces (STR × 1.10231 lb, to the ounce, rounded down), with the test updated and shown to catch a wrong value.
- Pregen sheets omit starting funds, contacts and access records; these are listed fill-ins for the GM (known from the pregen document).
