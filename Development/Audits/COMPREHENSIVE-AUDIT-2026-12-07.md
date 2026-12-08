# Comprehensive audit (block F, 2026-12-07)

> Superseded as the current assessment by [READINESS-ASSESSMENT-2026-12-08.md](READINESS-ASSESSMENT-2026-12-08.md); the figures below are the record as of 2026-12-07.

Verdict: **the paper rules are not complete.** Structural checks pass; many mechanical numbers remain Proposed; no tabletop playtest has been run. This audit declares nothing complete and keeps every unresolved finding open. Evidence: `python3 -I tools/integrity/comprehensive_audit.py` (verified by `tests/canonical-integrity-comprehensive-audit.test.mjs`) plus the full test suite, mutation harness and paper scenarios. Passing CI and mutation tests show that gates catch changes; they do not establish gameplay completeness.

## 1. Authority and approval boundaries
71 Proposed or audit-owned documents are classified exactly once: 9 approved canonical, 6 require reconciliation, 49 require author approval, 3 superseded, 4 reference only, 0 rejected, 0 unclassified. The author-approval boundary holds: this audit never edited approved text. DESIGN-NOTES 8.4 (monthly upkeep) and 7.4 (1,200-hour ladder) are unchanged and still conflict with the Proposed F22C and F22D until approved. PR #42 is unmerged and PR #50 is suspended. **Open:** 49 documents await approval.

## 2. Cross-document consistency
- Verified by the test suite (747 tests, all passing): links, constants, manifest pins, availability legends, kit totals, catalogue records, tool-to-record agreement.
- **Open findings:** two documents are both named F18B; a stale header remains in CRAFTING-RECIPES-CORE.json; F22 lives in Mechanics while F22A to F22E live in Rules or Mechanics under different folders; the approved monthly upkeep (8.4) contradicts the Proposed annual interval (F22C) until approval; the rule index lists F22 for Dead Zone only.

## 3. Era applicability
- Core in dollars, Signal Lost dollars only, Dead Zone BVU never derived from dollars: no violation found in the new work; all Proposed property and agriculture rules keep the separation.
- **Open:** Dead Zone campaign-date filtering (F17B) has 3 class dates registered as gaps; the 2051 catalogue is not established for 2046 to 2050; nine reference archetypes have unresolved eligibility; the 13 specialist crafting tools remain Proposed with eligibility open; Core and Signal Lost lease and purchase cannot be computed (no approved wage, material or land anchor).

## 4. Completeness
Missing, not invented: material BVU valuation; ration BVU anchor; land valuation; building-material records (roofing, insulation, glazing, pipe and wire, sanitary fittings, binder, structural steel sections) and construction units; utilities mapping; service-unit capacity per facility (D7); veterinary and animal-handling equipment archetype (O-080); hunger consequences for F20A; recipe gameplay validation. All remain open.

## 5. End-to-end executability
The 19 paper scenarios give 16 PASS, 3 FLAG, 0 BLOCKED, 0 FAIL. The flags are C5b (recovery time pacing), C9a (single-hit lethality at low maximum HP) and S3c (Dead Zone starting funds of 100 BVU against kit prices, maximum kit 101 BVU). These are balance observations for human playtest, not defects. Structural execution passes; **no human tabletop playtest has been run**. A table can run custody-based property and a farming year from the Proposed rules; it cannot yet price a purchase or lease in any era.

## 6. Inventory and economic integration
The kit, catalogue and labor-wage records reconcile. The Proposed construction model shows a family house at up to 3,000 BVU labor-only against 100 BVU starting funds, so ownership by purchase is out of reach for starting characters. The reconciled materials audit found 7 of 14 construction needs covered, 2 partial, 5 gaps. **Open:** material and land valuation, and the lease formula (not approved).

## 7. Disclosure boundaries
The wider scan covered 440 files and 9 PDFs: 0 path leaks, no unreviewed or grown mentions, the 11 GM-only references still match the pin, and 21 classified files are all GM-only. The lexical script passes. **Open:** EX-06 to EX-15 stay under review with the Global History owner.

## 8. GM-authority placeholders
Standing rule: none allowed. Two remain: (1) F22A, "The GM approves any starting asset" (replacement proposed in F22B and F22E, unapproved); (2) 173 Dead Zone local catalogue candidates record "production and actual availability remain GM-established". The second is a decision for the author: assign each an availability category under the approved R11 rules as Proposed, or keep a distinct local-candidate class. Quoted replacement notes that say a placeholder was replaced are not placeholders.

## 9. Software-facing contracts
Out of scope and frozen. The F28 manifest pins were refreshed earlier (#81) and the manifest test passes. No software, manuscript, handbook or sheet was touched.

## 10. Regression and mutation testing
747 node tests pass. The mutation harness has 122 entries: 120 real mutations all caught and two controls behaving as expected (not caught, not applied). Lessons recorded: tests must compare records to fresh tool output, every new tool needs its test in the harness list, and each mutation needs an assertion that fails on it.

## 11. Unresolved proposals needing the author
F20A parameters (the 0.60 unfavorable multiplier matters most), F22B lease formula (options A to D), F22C annual interval, F22D scales and sizes, F22E bases of holding and abandonment rule, materials proposals, the 173 local-candidate decision, ration BVU anchor, material BVU valuation, specialist tool campaign dates, O-080 equipment, EX-06 to EX-15.

## 12. Conclusion
Not complete. The next evidence needed is author decisions on the items above, then a human tabletop playtest of an agricultural year, a Dead Zone economy session and a property acquisition.
