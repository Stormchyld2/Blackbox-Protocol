# GM-13 — Scenario Handouts and Props

**Status: Proposed GM aid; no new mechanics.** Companion to F15 (clue routes), F26 (adventure design), `Development/ZERO-DAY-BRIEF.md` and GM-11. It says how to make and use handouts and props, gives fill-in templates, and supplies the first complete kit: the **Zero Day** handouts the brief calls for. All names and documents are fictional. Nothing here changes a rule.

The Zero Day kit is written to match the approved brief and the Calder County setting (`World/Setting/REGIONS-AND-SETTLEMENTS.md`: Fenwick is the county seat). Dates are in the default year 2026. If the manuscript revises the plot, update the handouts to match.

## 1. Principles

- **A handout is a clue, not a puzzle lock.** Every handout carries information on at least two independent clue routes (F15). A player who loses or misreads one still has another way to the conclusion.
- **Plain truth, imperfectly told.** Documents are written by people with their own purposes. They may be incomplete, biased or wrong in small ways, but they are never false in a way a careful reader cannot detect.
- **Player-facing versus GM-only.** Mark each handout. GM-only material (the real cause, hidden motives) never appears on a player-facing page.
- **Keep it short.** One page, one idea. A long document is a stack of short ones.
- **Make it readable at the table.** Large type, clear headings, no tiny print. Provide a plain-text version for access needs and for screen sharing.
- **Props are optional.** An object on the table (a key tag, a map, a printed email) adds feel. None is required to play.

## 2. A handout record

Each handout has this header, kept in the GM's notes (not on the page):

| Field | Entry |
|---|---|
| ID and title | H-1, Alert log excerpt |
| Audience | Player-facing or GM-only |
| Found where | Location and how |
| Clue routes it supports | E.g. C1 route A |
| Reliability | Accurate, partial, biased or misleading, and how |
| Print notes | Paper, size, aging, redactions |

## 3. Templates

**Document template** (printed or typed)
```
[Source: office, person or system]
[Date and time]
[Title]
[Body: 5 to 12 lines]
[Signature, stamp, or log id]
```
**Evidence tag** (for a physical item)
```
Item: ____   Found: ____   By: ____   Date: ____   Notes: ____
```
**Timeline board** (a blank for players)
```
When | What happened | Source | Sure / Not sure
```

## 4. The Zero Day kit

Seven handouts, matching the brief's list. Clue routes refer to the brief: C1 (the alert was a fault, not an attack), C2 (the technician found real faults and left on purpose), C3 (the contractor falsified inspections and a bigger failure is coming).

### H-1 Alert log excerpt (player-facing) — C1 route A
Found at the county emergency operations center.

> **Calder County Emergency Operations Center — Alert System Log (excerpt)**
> Wed 11 Mar, 21:42 — Message 0098 queued by CONTROLLER-2 (automatic). Source: *scheduled test*. Status: SENT.
> 21:42 — Delivery to all zones: OK.
> 21:46 — Duty officer: "Alert sent in error. No test scheduled tonight." Message CANCELLED.
> 21:51 — Correction issued to all zones.
> 21:53 — CONTROLLER-2 health: **WARN** (queue replay).
> 22:30 — CONTROLLER-2 health: OK.
> Thu 12 Mar, 06:15 — Technician on call: **no response** (page sent 05:50, 06:05).

*Reliability:* accurate. The "scheduled test" source and the queue replay point to an old message re-queued by a fault, not an outside attack.

### H-2 Inspection records (player-facing) — C3 route A
Found at the contractor depot or in the technician's papers (a copy).

> **Hilltop Radio Site — Quarterly Inspection Sheet**
> Site: Hilltop 1. Contractor: (regional infrastructure contractor). Inspector: R. Pruitt (signed).
> Date of inspection: **Tue 3 Mar**. Backup generator: PASS. Antenna mounts: PASS. Controller power: PASS. Remarks: none.
>
> *Attached:* **County site access log** — Hilltop 1 closed to all contractors Fri 27 Feb to Mon 9 Mar for road repair.

*Reliability:* accurate as a copy. The inspection is dated while the site was closed.

### H-3 Technician's notes (player-facing) — C2 route A
Found in the technician's workspace or home.

> *T. Lindqvist, personal notebook*
> – Backup battery bank at Hilltop is **dead**. Told them in January. Told them again in February.
> – Photos of the inspection sheet. Their dates don't match the site closure.
> – Spoke to R.P. on Monday. He said "don't make this a problem." My badge stopped working Tuesday.
> – I'm not taking the files to the county until I know it's safe for me and for the people downstream.
> – If this goes wrong, my sister knows where to look.

*Reliability:* the technician's own view, accurate in facts, personal in tone.

### H-4 Parts invoice sheet (player-facing) — C3 route B
Found at the depot or in the junior employee's possession.

> **Purchase Order summary — Hilltop 1 maintenance**
> Item | Qty | Billed | Delivered
> Battery bank, 48 V | 1 | Yes | **No delivery receipt**
> Generator service kit | 1 | Yes | Yes
> Controller power supply | 2 | Yes | **1 received**
> Total billed: (a sum the GM sets). Approved by: R. Pruitt.

*Reliability:* accurate as a record; the missing receipts are the point.

### H-5 Email printouts, two pages (player-facing) — C1 route C and a pressure thread
Found at the depot or on a recovered computer.

> **To:** Operations list. **From:** C. Varga. **Date:** Thu 12 Mar, 07:10. **Subject:** Overnight alert
> "I looked at the controller this morning. The old test message sat in the queue and got replayed when the service restarted. There is no second controller to take over if it fails. Do we tell the county that?"

> **To:** C. Varga. **From:** R. Pruitt. **Date:** Thu 12 Mar, 08:30. **Subject:** RE: Overnight alert
> "Keep this internal. The contract review is next week. Do not email the county or the site engineer. I'll handle it."

*Reliability:* accurate; the second email shows motive, not a crime.

### H-6 County map (player-facing)
A simple map of Calder County: Fenwick (county seat), the emergency operations center, the Hilltop 1 radio site on the ridge road, the contractor's regional depot on the rail spur, the technician's home on the north side, and a county road marked **closed Feb 27 – Mar 9**. Hand over a sketch or a printed outline; the players mark it themselves.

### H-7 Timeline board (player-facing, blank)
Use the template in section 3. Rows pre-labeled with the three dates (11 Mar evening, 12 Mar morning, 3 Mar) as prompts but empty of facts.

## 5. Clue coverage check

| Conclusion | Handout routes |
|---|---|
| C1 | H-1 (route A), H-5 first email (route C), plus the engineer in play (route B) |
| C2 | H-3 (route A), plus the family or friend (route B) and the gas-station record (route C) |
| C3 | H-2 (route A), H-4 (route B), the junior employee in person (route C) |

Every conclusion has at least two independent routes in play, as the brief requires. If a handout is lost, the interview and location routes remain.

## 6. Using handouts at the table

- **Hand them over when found**, not before. A handout earned is more satisfying than one given.
- **Let players write on them.** Notes, circles and questions are part of the game.
- **Do not explain.** If the table misreads something, let it; the correction comes through another route.
- **Keep a GM copy** with the reliability notes.
- **Digital use.** A plain-text copy works on a shared screen or in GM Command (the player display, F34).

## 7. Judgment-call register

1. The structure of the handout record and the two templates.
2. Zero Day handout text, names (T. Lindqvist, R. Pruitt, C. Varga) and dates are original and can be revised by the manuscript.
3. The decision to give every handout a reliability note.

## 8. Acceptance

`tests/block1-nice-reference.test.mjs` checks that all seven Zero Day handouts are present and that every brief conclusion (C1 to C3) has at least two routes represented. Not playtested.

**Block 3:** The proposed Dead Air GM manuscript and player handout-page extracts are in `docs/manuscripts/zero-day/`. This kit remains the source for handout text and reliability notes.
