# Block 3 — Completion and owner review

**Status: Proposed, playtest required.** Base main after PR 21 merged. Branch chatgpt/block-3-rules. No changes to approved occupation profiles, starting inventories or sheet PDFs.

| Item | Disposition |
|---|---|
| 1 Hazards | F19C and Survival Handbook outline |
| 2 Animals | Horses-only riding approved; existing roles cross-referenced; no new wildlife |
| 3 NPCs | Existing GM-05 card reused; GM-02 danger guidance; L11 open |
| 4 Anomalies | Approved A-02/A-05 recovery corrections and production outline |
| 5 Glossary | Supplement and single-book ownership rows |
| 6 Session Zero | GM-16 worksheet layout source and procedure; approved questions unchanged |
| 7 Encumbrance | Already complete F19B; F17 pointer |
| 8 Languages | F07B player reference and field specification; PDFs untouched |
| 9 Less-lethal | F13 cross-reference to F12, F07A and F28B |
| 10 Corrections | F10 chronological audit and reconciliation |
| 11 Zero Day | Dead Air scenario and H-1–H-7 handout pages |
| 12 Dead Zone history | Deferred by Jason |

## Judgment-call register

1. (P) F19C warning, exposure declaration, avoidance/resistance separation and Moderate/High suffocation and radiation profile guidance. Existing arithmetic: D20 12 gives base 3; Moderate +1 minus protection 1 gives 3; standard resistance floor(4/2) minus 1 gives 1.
2. (P) GM-02 qualitative danger labels and preparation guidance, no rating. 3 HP versus 4 loss incapacitates; 8 HP leaves 4.
3. (P) GM-16 discussion order, read-back and printable layout, not new questions.
4. (P) F07B language field labels; existing ceiling example min(65,40)=40.
5. (P) F13 less-lethal explicit agreement and pointers; no changed harm formula.
6. (P) F10 correction audit trail, chronological re-evaluation and pending disputed entries.
7. (P) Publication and glossary subdivisions, no numerical mechanic changes.
8. (P) Zero Day scene framing, unnamed NPC portrayal, remote/intermediary access, GM-selected refuge, High Hilltop hazard profile from H-09, optional circumstance example, mixed endings and schematic map/page separation. Existing names and dates preserved.

## Owner tasks

PR 21's six rulings approved; playtest required. Combat pack 12 calls and Block 1 15 calls still require review. Print test existing sheets and trackers and proposed new worksheet/handouts; approve six pregens; human PT-08. L11 sample NPC inclusion and Lock/Security tags remain open. Canon count confirmed; Dead Zone history deferred. F20A Sleepless is Proposed and modifies stress recovery; flag for owner review, no new approval implied. Signal Lost and Dead Zone chapters out of scope. Block 4 awaits acceptance.

## Canon kept

Human only, seven attributes/350 points, point creation, D100/R03, D20 initiative and harm, fully recoverable stress, agreed lasting effects, competency advancement with hours, bows/crossbows near +0/far −20, applicable stacked armor cap 3, no Core hero resource, optional Resolve, standing −10 to +10, approved inventories, fictional statistics separate from research, licensing deferred, tabletop independent of software.

## Sources and verification

AGENTS.md, DESIGN-NOTES relevant sections, GAP-REGISTER, GLOSSARY-AND-RULES-INDEX, F07/F10/F12/F13/F14/F17/F19/F19A/F19B/F25/F26/F28B, GM-02/05/13/14, HAZARDS-AND-ANIMALS, NPC-ARCHETYPES, ANOMALY-CATALOGUE, CANON-AND-SESSION-ZERO, ZERO-DAY-BRIEF and REGIONS-AND-SETTLEMENTS. PR 22 remains separate. Pre-push test execution waived by Jason. New reference fixture authored, local suite not executed; CI status separate. No existing tests disabled. No human playtest or print check. Markdown layout sources are not final typeset PDFs.

## Acceptance

tests/block3-reference.test.mjs checks reference arithmetic, profile references, worksheet wording, manuscript clues and handouts. Not playtested; F36 must test each procedure. Owner review before Block 4.
