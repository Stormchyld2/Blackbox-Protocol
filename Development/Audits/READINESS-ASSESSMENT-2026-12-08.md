# Readiness assessment (2026-12-08)

Verdict: **the paper rules are not complete, and nothing here claims they are.** Six readiness levels are kept separate because passing one says nothing about the next. This replaces the comprehensive audit of 2026-12-07 as the current assessment; that audit remains as the dated record.

| Level | State | Evidence | What is still missing |
|---|---|---|---|
| 1. Canonical mechanical completeness | **Not complete** | 83 Proposed or audit-owned documents classified: 10 approved canonical, 4 require reconciliation, 62 await author approval, 3 superseded, 4 reference only | author decisions DR-01 to DR-26; one GM-authority placeholder remains (F22A, "The GM approves any starting asset") |
| 2. Cross-system consistency | **Consistent, with open findings** | duplicate F18B resolved (F18C); stale recipe header fixed; DESIGN-NOTES 7.4 and 8.4 carry pointers; Core, Signal Lost and Dead Zone currency separation holds | duplicate id F17A (DR-25); 7.4 generic size classes versus F22D (DR-09); catalogue wire and potato prices (DR-04, DR-15) |
| 3. Structural and regression verification | **Passing** | full node suite, mutation harness with 624 real mutations and no unexpected result, 19 original paper scenarios (16 PASS, 3 FLAG), disclosure scan (448 files, no path leaks) | none open; this level proves structure, not play |
| 4. Human playtest readiness | **Partly ready** | ten paper-play scenarios across the three eras: 8 PASS, 2 FLAG, 0 FAIL; every area (agricultural year, property acquisition, construction, crafting, settlement operations, economic transactions) exercised | Core dollar prices for new material forms; Core and Signal Lost land procedure; recipe gameplay validation |
| 5. Human playtest validation | **Not started** | no human playtest has been conducted; the register lists 8 entries (C5b, C9a, S3c, P-01 to P-05) | human sessions |
| 6. Publication readiness | **Not ready, out of scope** | manuscripts, handbooks, sheets and layout are frozen and were not touched | creator publication decisions |

## Paper-play verification across eras (`tools/integrity/paper_play_eras.py`)
| Id | Era | Area | Case | Result |
|---|---|---|---|---|
| E1 | Dead Zone | agricultural year | Household of four, two workers, NNPP | PASS |
| E2 | Dead Zone | construction | Family house with a mixed crew | PASS |
| E3 | Dead Zone | property acquisition | Negotiated lease of a family house | PASS |
| E4 | Dead Zone | settlement operations | Annual maintenance with a half-done year and a catch-up year | PASS |
| E5 | Dead Zone | economic transactions | Local candidate availability by campaign year | PASS |
| E6 | Signal Lost | economic transactions | A $10.00 item bought and sold on a strained route with partial local supply | PASS |
| E7 | Signal Lost | construction | Family house with partial mechanization | PASS |
| E8 | Core | property acquisition | Core family house labor value and rent reference | FLAG |
| E9 | All eras | settlement operations | Clinic with ten installed units, staff for six, supplies for four | PASS |
| E10 | Dead Zone | crafting | Materials for a family house are obtainable as records | FLAG |

The two FLAGs are reported gaps, not passes: E8 (Core labor-only rent is a floor, land and materials missing) and E10 (material take-off exceeds labor and depends on the open wire valuation and Core prices). Paper arithmetic is not a playtest.
