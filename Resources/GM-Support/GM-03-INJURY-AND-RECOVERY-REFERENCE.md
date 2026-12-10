# GM-03 — Injury, Dying and Recovery Reference
**Source:** `Development/DESIGN-NOTES.md` §§3.4, 4.3; F12–F13. **Status:** Working canonical quick reference; numeric calibration remains provisional pending playtest.

## Injury from penetrating harm
| Post-protection harm before HP clamp | Injury severity | Directly affected task penalty |
|---|---|---|
| 0 | No automatic wound | None |
| 1 | Minor | No automatic penalty |
| 2–3 | Moderate | −10 |
| 4–6 | Severe | −20 |
| 7+ | Critical | −30 or infeasible where justified |

Classify by **penetrating harm before the current-HP clamp**, not raw damage or the actual HP decrement. Record both values. For example, 5 penetrating harm against 2 remaining HP causes a severe injury and reduces HP by 2. Use only the **highest applicable injury penalty once** on a task (in the Quick Start, Casual and Standard presets, injury, stress and condition penalties together are capped at −30; feasibility is judged on the raw sum first; see GM-01); do not duplicate it through attribute impairment. HP stays between 0 and maximum.

## At zero HP
| Condition | Procedure |
|---|---|
| Zero HP, no severe/critical harm or ongoing life-threatening cause | Stable incapacitated; no ordinary actions |
| Zero HP following severe/critical harm or established life-threatening cause | Unstable; start with the configured deterioration limit (three boxes by default; F28B: Forgiving four, Unforgiving two) |
| End of each **subsequent** round while unstable | Mark one box; **do not tick in the initial depletion round** |
| Configured box limit reached | Death under Standard mortality; apply selected F07A Gentle or No death alternative where enabled |
| Stabilization attempt, success, failure, critical failure | One procedure: F13 "Saving a fallen teammate" (summary in GM-02); one trauma kit EQ-056 consumed per attempt, success or failure |
| Stable at zero | Still incapacitated until eligible HP recovery; consciousness is separate |
| New harm | May reopen instability; no reset of old boxes until definitive care resolves episode |

Deterioration (Standard example): □ □ □ — Use two, three or four boxes per F28B. Mark at the end of each subsequent unresolved round. No real-world medical timetable is implied.

## Recovery
| Recovery circumstance | Canonical rate / limit |
|---|---|
| Stable, eligible rest, recovery index below 60 | +1 HP per 24 hours |
| Stable, eligible rest, recovery index 60 or above | +2 HP per 24 hours |
| Qualified Medicine care, strong or better, adequate resources | +1 additional HP for that 24-hour interval |
| Medicine standard success | Normal rest recovery only |
| Medicine failure | No care bonus |
| Medicine critical failure | Declared fictional setback; no automatic additional injury |
| Total HP recovery | Maximum **3 HP per day** |
| Unstable or deteriorating | No HP recovery |
| Eligible quiet rest | Restore floor(max stamina / 4), minimum 1, per hour |
| Adequate 8-hour sleep | Restore remaining stamina if no ongoing condition prevents it; **do not double count rest hours** |

Recovery index = floor((2×CON + WIL)/3). One qualified care assessment per 24-hour recovery interval; no repeated bonus farming.

## Injury reassessment
| Injury | Provisional minimum eligible rest before reassessment |
|---|---:|
| Minor | 1 day |
| Moderate | 3 days |
| Severe | 7 days |
| Critical | 14 days |

**Injury penalty ends only when both** current HP is at maximum **and** the minimum eligible rest for the injury's severity has elapsed (A-7). These are **not automatic cures**. Conditions may persist; record function, care, resources and reassessment. Same rates across all eras, but care availability changes.

## Worked case
A character with recovery index **65**, stable and eligible to rest, gains **2 HP** after 24 hours. A qualified Medicine check at **strong** success with supplies adds **1 HP**, totaling **3 HP** that day. A second helper cannot add another recovery bonus.

**GM fields:** Character ____ | HP ____/____ | Injury severity ____ | Stability ____ | Boxes marked ____ / configured limit ____ | Care/resource ____ | Next recovery review ____ | Next injury reassessment ____.

## Illness and exposure record (F20A)
Use the existing D-01–D-12 catalogue; do not copy its disease-specific values here. Record exposure, infection check, incubation end, next resistance interval, intervals remaining, recovery progress and target, active effect, care/supplies and reassessment. For open-ended or settlement-scale entries use their specific end conditions rather than inventing an interval count. Apply the highest injury-type penalty once. Eligible rest restores stress normally under F14; illness can prevent eligibility or affect physical recovery. F20A's remaining proposed values retain their source status.

Character ____ | Illness ID ____ | Exposure/date ____ | Infection result ____ | Incubation ends ____ | Next interval ____ | Progress ____ / ____ | Effect ____ | Care/supplies ____ | End/review ____.
