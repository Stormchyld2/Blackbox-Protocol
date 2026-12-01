# GM-18 — Campaign creation and continuity
Status: Owner-approved GM guidance (2026-12-01); reference scenarios passed; production and human playtest gates remain; F11, F16, F23, F24 and F26 remain authoritative. Reconstructed because the previously reported GM-18 was not found on main. No new dice, skill or mandatory objective.

## Quick start
Choose era, date, location, premise, boundaries and characters; record accessible opportunities, relevant NPCs and any due world events. Start play even when no mission is selected.

## Guided creation
1. Choose era and starting date. 2. Define premise and scope. 3. Agree boundaries and optional rules. 4. Establish starting location and access. 5. Link characters and personal goals. 6. Establish organizations, relationships and authority if applicable. 7. Record resources and obligations. 8. Prepare optional opportunities and independent clue routes if applicable. 9. Set the shared clock and due events. 10. Review readiness and begin; no required combat, mission or predetermined outcome.

## Organizational authority (F16/F23)
Record issuer, holder, organization, appointment/rank, scope, jurisdiction, validity, restrictions and delegation source. A routine feasible authorized instruction needs no roll. Uncertain cooperation uses the applicable existing F16 skill and R01–R03; impossible or unauthorized concessions are not unlocked by a roll. Players retain control of their characters; refusal is a choice, with only evidenced and GM-adjudicated consequences. No automatic standing penalty, bonus or resource transfer. NPCs have independent capabilities and motivations. Conflicting instructions pause the affected task pending GM adjudication of scope, issuer and validity. Delegation cannot exceed the delegator's scope or validity; succession, revocation and temporary authority are dated records. F17 owns assets and access; F18 obligations; F23 organization membership; F16 standing. Rank alone is not authority outside scope. Applies equally to civilian, military, corporate and other organizations.

## Concurrent activities (F11 §§1–3,5–8)
Use one authoritative clock. Record each actor, intent, start, expected end, exclusive/passive classification, prerequisites, reservations, status, actual end and credited progress. Advance only with GM authorization to the earliest meaningful boundary (completion, interruption, scheduled event or chosen pause); resolve simultaneous events together, without automatic priority. Events at the current instant resolve before further advance. An earlier-finishing actor may declare new work immediately. Reject incompatible overlapping commitments and over-capacity reservations. Passive processes may overlap only with feasible resources/supervision; no active learning credit for passive time. Interrupt affected actors only; preserve eligible actual progress, release reservations, resume with a new interval after checking prerequisites. No retroactive action based on future information. Domain owners determine credit, consumption, recovery and outcomes; do not round each fraction to an hour. F24 event and outcome IDs prevent replay. Encounter intervals are elapsed once, not per participant; unrelated activities continue if feasible.

Example: 08:00 research (2h), employment (6h), shopping (1h), training (4h). Boundaries 09:00, 10:00, 12:00, 14:00. At 09:00 shopper can declare another activity. 13 actor-hours are not 13 campaign hours. At 10:00 an event interrupts only the affected characters. No automatic training award.

## Session continuity
Review current clock, unresolved commitments, character state, world events, assets and visibility. Record outcomes with source IDs; review F10 eligibility and F24 consequences, then save. Do not require closure of optional threads.

## Worksheets (printable layout sources)
Campaign setup: era/date | premise | location | boundaries/options | characters | opportunities | obligations | due events.
Authority: ID | organization | issuer | holder | role | scope | jurisdiction | valid from/to | restrictions | delegation source | revoked | visibility.
Activity: ID | actor | intent | exclusive/passive | start | expected end | actual end | prerequisites | reservation | progress | status | outcome ID.
Boundary: instant | due event IDs | affected actors | GM ruling | resource/credit references | next instant.
Session close: session ID | clock | unresolved activities | evidence/outcomes | advancement review | world changes | next opportunities.

## Reconstructed acceptance suite
Ten representative cases (not recovered original tests): civilian everyday life without mission; commercial work with real resource limits; investigation with independent clue routes; social agreement with consent; travel with actual elapsed time; crafting with prerequisite/resource checks; survival with domain consumption; independent faction events with visibility and replay prevention; organizational authority and PC refusal; unequal-duration split party with interruptions and reservations. Human pacing and domain integration remain F36 gates.

## Verification — 2026-12-01
All ten reconstructed scenarios in `tests/gm18-campaign-stress.test.mjs` passed when fetched from this branch and executed using a JavaScript harness with equivalent assertion functions. This is not a native Node test-runner or full repository CI result. Original historical eight-of-ten report not recovered. Owner approved both rulings and authorized merging eligible work. F36 human playtesting and GM Command production integration remain open. Test source commit: 0233663116bce55310300cc7e4f4e7fe039d083f.
