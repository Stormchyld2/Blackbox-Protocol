# Property audit (2026-12-07)

Scope: rules, mechanics, equipment, construction, ownership, acquisition, valuation, maintenance and era applicability for property, independent of agriculture. Status: audit findings only. No rule text is changed, no economic anchor is introduced, and no BVU valuation decision is resolved here. Evidence is reproducible with `python3 -I tools/integrity/property_audit.py`. Builds on the Proposed F22B and `property_model.py` (PR #90), which this audit checks rather than repeats. Not declared complete.

## Sources reviewed
F22 (Mechanics/Crafting-and-Construction/F22-Construction-and-Settlements.md), F22A, F22B (Proposed), DESIGN-NOTES 7.4 and 8.4, F21, F18 and F18A, F16A, F20, F23, F24, the market catalogues, the crafting materials file and recipes.

## What works (verified, unchanged)
- Capacity = min(installed, staffing, input), shortfall, service units, 0 to 6 rating, 40 hour labor week, review intervals, decay, demand table: consistent across F22, F22A and DESIGN-NOTES 8.4; the reference model reproduces them.
- Ordinary housing is inside lifestyle (F18A), so there is no double charge. Business receipts are not personal pay.
- No property prices exist in any approved rule, so no unapproved anchor is present to remove.

## Findings
| ID | Type | Finding | Severity | Needs |
|---|---|---|---|---|
| P1 | Gap | F22A: "The GM approves any starting asset" is a GM-authority placeholder with no procedure. F22B (Proposed) offers custody, lease, purchase and construction routes but is not approved, so the canonical rules still have no acquisition procedure. | High | Creator approval of F22B routes |
| P2 | Gap | The construction ladder (DESIGN-NOTES 7.4) tops out at scale 7, 1,200 labor hours, with a maximum of 6 workers. A dwelling, barn, clinic or granary is not mapped to a scale, and no scale exists for projects above 1,200 hours. F22B needs facility hours "before any price can be computed" (confirmed). | High | D7 decision: facility to scale mapping |
| P3 | Contradiction risk | Upkeep of 10% of construction labor hours per month means upkeep equals the full construction labor every 10 months and 120% of it per year. Under F22B the monthly lease is then about 92% upkeep and 8% price share at every scale. This is an approved number (8.4); it may be intended per quarter or per year. Not changed. | High | Creator to confirm the interval (month, season, year). Update 2026-12-07: author decision proposes an annual interval; see Rules/World-Systems/F22C (Proposed). The author approved the annual interval and DESIGN-NOTES 8.4 was reconciled (2026-12-07); backlog procedure in F22C still awaits approval. |
| P4 | Gap | No building-material products exist in the market catalogues: zero hits for lumber, plywood, nail, concrete, shingle, insulation, brick, mortar, cement and timber across MARKET-PRODUCTS, CORE-INVENTORY-CATALOGUE and MARKET-TOOLS-PRODUCTS (see tool output). F22B "materials (F18 quotes or recorded lots)" has nothing to quote. Crafting materials (nail, prepared mortar material, brick and tile making) exist only as recipe inputs. DZ BVU for materials remains an open valuation decision. | High | Material BVU valuation and a Core materials list (not resolved here) |
| P5 | Gap | F22 states that its capacity abstraction is provisional and its open gates list facility-specific unit conversions, inspections, shared workers, partial capacity and recovery timelines. D7 option (a) (one service unit per facility per period) is recommended but not approved. | Medium | D7 approval |
| P6 | Gap | Ownership: no rule covers title, deeds, taxes, insurance, inheritance, abandoned or contested property, disputed claims or loss of access. F23 lists "disputed ownership" and asset-transfer atomicity as open gates. F16A covers trespass only as a Minor consequence. F22A says there is no automatic confiscation or transfer on era transition but gives no procedure for a contested claim. | Medium | Creator decision whether a minimal claim procedure is wanted; otherwise GM adjudication stays |
| P7 | Gap | Era applicability: Core financing (F18B) is not tied to property purchase; there is no mortgage rule. Dead Zone has no land market, so F22B allows purchase only from "a seller with an actual recorded asset", which still lacks a price anchor in BVU for land or buildings. Signal Lost leases in dollars have no market-state adjustment (F18B states apply to goods). | Medium | Creator decisions; not resolved here |
| P8 | Unsupported assumption | F22B lease divisor 120 months and replacement cost times condition factors are proposed, with no external basis recorded. Real-world rent-to-value ratios and depreciation are not cited. | Medium | Creator approval or an evidence pass |
| P9 | Gameplay | Execution gaps: a property record has no minimum fields for a simple home, shared use between characters has no priority rule beyond consent, and a facility's staffing hours compete with F21 projects (F22 gate: shared workers across projects). A GM can run these today only by ruling. | Medium | Playtest (F36) |
| P10 | Consistency | F22 states "Existing F22" in F22A and F22B, but the file lives in Mechanics/Crafting-and-Construction, not Rules/World-Systems, which can mislead a reader looking in Rules. Also the rule index lists F22 for Dead Zone only, while F22A and F22B apply to all three eras. | Low | Editorial note only |
| P11 | Boundary | No property rule references classified history. No change. | None | None |

## Equipment and construction
Tools for construction exist as general hardware (hammer and saw entries) but construction crews, scaffolding, heavy equipment and site utilities are not catalogued as property inputs. The 13 specialist crafting tools remain Proposed. Campaign-date eligibility for them stays open.

## Era applicability summary
| Era | Acquire | Price basis | Gap |
|---|---|---|---|
| Core | purchase, lease, custody | dollars; F18B financing not tied to property | no land or building price anchor, no mortgage rule |
| Signal Lost | custody, lease | dollars only | no market-state rule for leases |
| Dead Zone | custody, labor-paid agreement | BVU or labor, never from dollars | no BVU anchor for land, buildings or materials |

## Decisions needed (none resolved here)
1. Approve F22B routes and the lease formula or amend them (P1, P8).
2. Confirm the upkeep interval (P3). This is the most consequential number issue.
3. Map facility types to construction scales and extend or cap the ladder (P2, D7).
4. Material BVU valuation and a Core building-materials list (P4), already open.
5. Whether to add a minimal ownership-claim procedure (P6).

## Remaining deficiencies
All of P1 to P9 stay open. Nothing here is playtested.
