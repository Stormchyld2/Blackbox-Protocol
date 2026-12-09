# Cross-era comparison and preset validation

**NONCANONICAL — PLAYTEST ONLY.** No new presets are created. The six approved presets are quick-start, casual, standard (default), advanced, simulation and custom (`Rules/Optional-and-Configuration/F28-module-manifest.v1.json`, key `presets`; summary in `Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md` §"Presets").

## 1. Four comparable scenes across the three eras
Each scene has the same shape in every era: same difficulty logic, different economy and catalogue. Run the scene once per era in the track listed and copy the figures into the matrix in section 2.

| Scene | Core (Track A) | Signal Lost (Track B) | Dead Zone (Track C) |
|---|---|---|---|
| S-A Skill or competency resolution | A1.2 | B1.3 (the pump repair roll) | C1.3 (filter check) |
| S-B Equipment and inventory | A1.5 | B1.4 | C1.2 and C2.3 to C2.5 |
| S-C Travel and resource management | A2 travel step if used, otherwise A1.6 | B1.6 | C1.3 |
| S-D Consequential action and recovery | A2.1 to A2.4 | B1.7 | C1.6 |

Expected consistency: a D100 roll-under check resolves the same way in every era (`Resources/GM-Support/GM-01-DIFFICULTY-AND-CHECKS-REFERENCE.md`); only the unit of value (dollars, dollars with market state, BVU), the catalogue, availability code order and the era occupation kit differ. A difference in a check procedure between eras is a finding.

## 2. Comparison matrix (fill in at the table)
| Scene | Era | Resolution minutes | Rule located without help (y/n) | Bookkeeping items touched | Ambiguities | Outcome consistent with other eras (y/n) |
|---|---|---|---|---|---|---|
| S-A | Core | | | | | |
| S-A | Signal Lost | | | | | |
| S-A | Dead Zone | | | | | |
| S-B | Core | | | | | |
| S-B | Signal Lost | | | | | |
| S-B | Dead Zone | | | | | |
| S-C | Core | | | | | |
| S-C | Signal Lost | | | | | |
| S-C | Dead Zone | | | | | |
| S-D | Core | | | | | |
| S-D | Signal Lost | | | | | |
| S-D | Dead Zone | | | | | |

## 3. Preset validation checklist
Use the manifest, not memory. For each preset the GM checks one line per item and writes the finding class from file 01 for any failure.

1. The preset id exists in `presets`, and exactly one preset is marked default (standard).
2. The preset only changes detail and record depth; arithmetic and character systems are unchanged (manifest `invariants`).
3. Proposed and provisional options are not active (for example F19A, F19C, F19D, F20A diseases, F23A, F28A, F18B financing defaults stay off).
4. Era applicability: the options the scene uses apply to the era (Core, Signal Lost, Dead Zone); no Dead Zone barter in Signal Lost, no dollars in Dead Zone.
5. Tracking fields: the sheet or tracker has a field for every record the preset asks for (table in section 4).
6. Standard versus Advanced: run S-B in Standard, then in Advanced with F17A encumbrance (option `blackbox:f28:option:f17a-encumbrance`, off in Quick Start, Casual and Standard; Advanced and Simulation detail; Custom may select it).
7. Dependencies: each selected option's `dependencies` entries are active; if not, the GM stops and uses the recovery step below.
8. Mid-campaign switch: preview affected records, table agreement, snapshot, apply at a scene boundary, keep all HP, stamina, funds, stock and conditions (F28 §"Changes").

## 4. Preset activation matrix to exercise
| Preset | What the table does | Required records |
|---|---|---|
| quick-start | Run A1.1 and A1.2 with a pregen and the guided steps | pregen sheet |
| casual | Run S-A and S-D with compact records | pregen sheet, encounter tracker |
| standard | All of Tracks A, B and C1 | sheets, survival and supply tracker |
| advanced | C2.3 to C2.5 | F17A sheet fields (capacity, load, band), days-of-supply line |
| simulation | Read-only walk: GM reads the manifest values for Simulation and confirms what extra records it asks for; no session time | manifest read, findings log |
| custom | Choose one independent option (for example F17A encumbrance on a Standard base), check its dependencies and compatibility | dependency list, snapshot |

## 5. Invalid or incomplete configuration
The recovery rule is in the manifest (`moduleLifecycle.recoveryPolicy`): explicit GM review, validate prerequisites, overdue events require review, no automatic catch-up and no duplicate replay; disabling a module suspends pending events and preserves history and consequences. Exercise it once on paper: the GM selects the F17A encumbrance option without recording the sheet fields, notices the missing prerequisite, stops, records the gap, and either completes the fields or disables the option. Disabling stops future effects; it never reverses history. Where the rules give no step for a case, the GM records a missing-procedure finding and does not invent one.
