# Zero Day — player handout pages

**Status: Proposed, playtest required.** Player-facing extracts of the GM-13 kit. All names and documents are fictional. GM keeps the original reliability notes and releases only the relevant handout when found. No new rules. The text below preserves GM-13 names and dates; each heading starts a separate print page in layout. Do not distribute the GM manuscript with these pages.

## H-1 Alert log excerpt

**Calder County Emergency Operations Center — Alert System Log (excerpt)**

Wed 11 Mar, 21:42 — Message 0098 queued by CONTROLLER-2 (automatic). Source: *scheduled test*. Status: SENT.

21:42 — Delivery to all zones: OK.

21:46 — Duty officer: "Alert sent in error. No test scheduled tonight." Message CANCELLED.

21:51 — Correction issued to all zones.

21:53 — CONTROLLER-2 health: **WARN** (queue replay).

22:30 — CONTROLLER-2 health: OK.

Thu 12 Mar, 06:15 — Technician on call: **no response** (page sent 05:50, 06:05).

## H-2 Inspection records

**Hilltop Radio Site — Quarterly Inspection Sheet**

Site: Hilltop 1. Contractor: (regional infrastructure contractor). Inspector: R. Pruitt (signed).

Date of inspection: **Tue 3 Mar**. Backup generator: PASS. Antenna mounts: PASS. Controller power: PASS. Remarks: none.

*Attached:* **County site access log** — Hilltop 1 closed to all contractors Fri 27 Feb to Mon 9 Mar for road repair.

## H-3 Technician's notes

*T. Lindqvist, personal notebook*

– Backup battery bank at Hilltop is **dead**. Told them in January. Told them again in February.

– Photos of the inspection sheet. Their dates don't match the site closure.

– Spoke to R.P. on Monday. He said "don't make this a problem." My badge stopped working Tuesday.

– I'm not taking the files to the county until I know it's safe for me and for the people downstream.

– If this goes wrong, my sister knows where to look.

## H-4 Parts invoice sheet

**Purchase Order summary — Hilltop 1 maintenance**

| Item | Qty | Billed | Delivered |
|---|---:|---|---|
| Battery bank, 48 V | 1 | Yes | **No delivery receipt** |
| Generator service kit | 1 | Yes | Yes |
| Controller power supply | 2 | Yes | **1 received** |

Total billed: __________. Approved by: R. Pruitt.

## H-5 Email printouts

**To:** Operations list. **From:** C. Varga. **Date:** Thu 12 Mar, 07:10. **Subject:** Overnight alert

"I looked at the controller this morning. The old test message sat in the queue and got replayed when the service restarted. There is no second controller to take over if it fails. Do we tell the county that?"

---

**To:** C. Varga. **From:** R. Pruitt. **Date:** Thu 12 Mar, 08:30. **Subject:** RE: Overnight alert

"Keep this internal. The contract review is next week. Do not email the county or the site engineer. I'll handle it."

## H-6 County map

Proposed schematic (P), not to scale. GM-13 locations only. Players may annotate.

```
                NORTH
                  ^
       Lindqvist home
                  |
       Fenwick (county seat) -------- Ridge road -------- Hilltop 1
       Emergency operations center
                  |
       Rail spur ------------------- Contractor depot

       County road: closed Feb 27 – Mar 9
```

## H-7 Timeline board

| When | What happened | Source | Sure / Not sure |
|---|---|---|---|
| 11 Mar evening | | | |
| 12 Mar morning | | | |
| 3 Mar | | | |
| | | | |
| | | | |

---

GM production note (not part of handouts): fill the invoice total only if needed, as GM-13 allows; do not establish a new canonical amount. Remove this note and all production headings when exporting player pages.

## Judgment-call register

1. (P) Schematic map layout and print-page separation only; GM-13 content unchanged in substance.

## Acceptance

`tests/block3-reference.test.mjs` checks all handout IDs and the preserved names and dates. Not playtested; F36 must test clue readability. Physical printing and layout remain unverified.
