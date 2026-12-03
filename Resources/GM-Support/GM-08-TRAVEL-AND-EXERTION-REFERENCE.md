# GM-08 — Travel and Exertion Reference
**Sources:** `Development/DESIGN-NOTES.md` F11, F19, §§3.4, 4.1, 7.3. **Status:** GM procedure and printable worksheet. F19B travel speed and exertion approved 2026-11-30; playtest required. Fuel and exposure use their governing sources or scenario declarations.

## Travel resolution
| Step | GM decision |
|---|---|
| 1. Route | Origin, destination, distance, known/unknown route, alternative paths |
| 2. Access | Roads, bridges, permissions, terrain, infrastructure and era |
| 3. Conditions | Weather, shelter, exposure, load, transport condition |
| 4. Resources | Time, fuel, food, water, equipment, safe stops |
| 5. Hazard | Roll **only** when outcome is uncertain and consequential, using R01–R03 |
| 6. Consequence | Advance actual time; record spent resources, discovered information and changed access |

| Mode | Tracking |
|---|---|
| Standard | Narrative travel blocks, significant stops, shortages and hazards |
| Advanced | Route and supply plan, delays, condition changes |
| Simulation | Optional weather, load, maintenance and detailed ledger |

**Combat movement is not travel speed.** For a mobile character, movement index M=floor((STR+DEX+CON)/3), and level unobstructed **6-second** movement allowance is max(1,floor(M/5)) metres. Do **not** multiply this into an approved daily overland travel rate.

## Route worksheet
| Leg | Distance / terrain | Travel mode | Access / weather | Time estimate (GM) | Fuel / supplies | Hazard or change |
|---|---|---|---|---|---|---|
| A | ____ | ____ | ____ | ____ | ____ | ____ |
| B | ____ | ____ | ____ | ____ | ____ | ____ |
| C | ____ | ____ | ____ | ____ | ____ | ____ |

**Example (F19):** A closed bridge forces a detour. Record revised route, time and consumption; do not require a roll when the closure is already established. A meaningful uncertain hazard uses the normal check.

**Calibration flag:** Speeds and exertion costs (approved by Jason 2026-11-30, playtest required) are in `F19B-Travel-Speed-and-Exertion-Calibration.md` (foot 4 km/h, terrain and pace tables, 8-hour day). Weather/exposure harm and fuel consumption still come from approved source records or GM scenario declarations.

## Standard foot travel desk table (F19B)
| Terrain/load at steady pace | km/h | km per 8-hour movement day | Stamina/day |
|---|---:|---:|---:|
| Road | 4 | 32 | 16 |
| Trail | 3 | 24 | 16 |
| Open rough | 2 | 16 | 16 |
| Difficult | 1 | 8 | 16 |
| Road, burdened | 3 | 24 | 32 |
| Road, heavily burdened | 2 | 16 | 48 |

Use F19B for other pace and transport values. Blocked terrain is impassable until cleared. Track actual movement hours separately from stops; charge daily rations once. Record stamina per traveler on the existing route record as needed.

## Fractional travel lookup (F19B, owner-approved)
| Movement minutes | Steady | Hard | Forced |
|---:|---:|---:|---:|
| 15 | 1 | 2 | 3 |
| 30 | 1 | 3 | 5 |
| 45 | 2 | 4 | 8 |
| 60 | 2 | 5 | 10 |
Unburdened cumulative costs, not additive per row. Apply existing modifiers before rounding; charge only the increase in rounded cumulative expenditure at each checkpoint of a continuous activity. Four 15-minute Steady segments cost 2 total. Stops do not count as movement. At zero stamina stop strenuous travel; F13 recovery unchanged. See F19B for exact accounting and scope.
