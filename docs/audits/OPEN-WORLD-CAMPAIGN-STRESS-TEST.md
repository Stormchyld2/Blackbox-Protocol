# Open-world campaign workflow stress test
2026-11-30. Stage 4 Block 3. Desk walkthroughs against GM-18, F26, F11, F24, F23, F28B and previously audited OW-1–5 guidance. No human sessions, production engine tests or release approval.

## Scenario matrix
Each row applies Quick Start and Guided Creation to the same premise, agreement, characters, local state, opportunities and session closure. Character legality is a prerequisite, not tested here; all resources and permissions below are conditional scenario facts. Results are desk judgments.

| Campaign | Stress condition | Adjudication and expected outcome | Disposition |
|---|---|---|---|
| Civilian careers | All four players refuse prepared opportunities; two pursue unrelated jobs and study | F10A/GM-17; ask their goals, use actual employer terms, no roll for routine acceptance, no automatic income or advancement | Supported |
| Enterprise | Five $600 jobs delivered but one invoice unpaid, $2,200 paid costs | Actual receipts $2,400, $200 residual cash before other obligations; $600 receivable; proposed $300 distribution needs reserves/authority or revision | Supported; demand remains GM judgment |
| Government/civic | Players disagree on association proposal; official lacks authority | F16/F23: consent and jurisdiction established separately; resolve only feasible concession; no appointment by successful check | Supported |
| Criminal drama | Character accused after an alleged fictional property offence; party rejects an offered job | F15/F16A/GM-07: distinguish evidence and suspicion, use fictional legal response and actual obligations; refusal does not cause automatic escalation | Supported at abstract level; legal source inconsistency already flagged |
| Military service | Two characters assigned incompatible duties; superior issues an order beyond stated authority; player chooses to contest | F11/F16/F23: establish scope, actual schedule, plausible responses and consequences; no free extra labor or control of player decisions; use existing encounter rules if a conflict arises | Partial: rank/command context and larger formation operations need explicit GM guidance; strategic subsystem remains deferred |
| Exploration | Party splits: two-hour travel and eight-hour project; closure at hour two changes feasible route | F11/F19/F24: shared time reaches event at hour two, reconcile actors' positions and commitments before continuing; no summing parallel hours | Partial: unequal-duration scene handling needs more explicit procedure |
| Investigation | Essential source becomes unavailable; characters abandon case | F15/F26: provide independent clue route when still pursuing; preserve actual evidence and unresolved world consequences when abandoning | Supported |
| Emergency response | Two organizations request same scarce supply at same instant | F17/F20/F24: adjudicate conflicting requests together, honor actual authorization/reservations, do not post both if stock insufficient | Supported at procedure level; human workload unverified |
| Dead Zone settlement | Clinic capacity 10/6/4, demand 8; construction finishes but staff/input unavailable | F21/F22: delivered 4, shortfall 4; no automatic casualties or service from construction alone | Supported; facility-specific reference content remains open |
| Long campaign | Group changes focus, retires character and considers era transition | F07A/F10/F24/F28B: preserve earned state, no duplicate budget, apply applicable threshold and GM decision, agreement changes explicit | Supported; successor and transition examples need human trial |

## Cross-cutting pressure
- Refusal: no automatic plot, costs, standing, project completion or replacement violence.
- Unequal parallel activity: stop at earliest meaningful event; record each actor's actual participation, location and unfinished intent; do not retroactively resolve an action after a world event invalidates its prerequisites. Resume only after the affected player has a choice. This is explanatory F11/F24 guidance, not a new clock.
- Information: disclose observable changes, not hidden faction intent; use separate player/GM records.
- Strategic command: distinguish personal/encounter decisions, ordinary delegated projects and faction-level action from formation-scale combat. Do not introduce mass-combat resolution or promise its detailed coverage.
- Long-run workload: test with human GM; no estimate of minutes or claims of usability from desk arithmetic.

## Independently executed local arithmetic reference
Ten Python unittest groups executed successfully in a temporary local harness: 10,000 seeded stock/reservation cases; 14,641 exhaustive installed/staff/input/demand combinations (each 0–10); 126 scoped standing start/change cases with duplicate-event suppression; six paid-invoice counts; 32 refusal bitmask combinations; four parallel duration examples; interruption, stock balance, clock prerequisite and era-duration boundary examples. Some tests are deliberately elementary arithmetic/invariant illustrations (including refusal and parallel duration), not actual game implementation or independent proof of the documented procedure. Era test checks duration cutoffs only, not full indicator logic. No repository CI or source-linked engine executed. Local temporary harness not committed as production tests.

## Disposition
Eight scenario rows supported at desk level; two partial (military institutional guidance and unequal parallel scene procedure). No confirmed need to modify approved generic mechanics. Business demand and specialized production remain open; source consistency flags in OW audit remain open. Need explicitly integrate unequal scene procedure and institutional/command boundaries into GM/player guidance, then run F36 human trials in contrasting campaign styles including native Signal Lost and Dead Zone. Stage 4 Blocks 1/2 runtime remain open. No manuscript or software changes.
