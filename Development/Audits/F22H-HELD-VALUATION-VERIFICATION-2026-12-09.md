# F22H held valuation verification (2026-12-09)

Status: **noncanonical verification report.** Nothing is approved, activated or changed: no price, rent, value, status or canonical text. Reproduce with `python3 -I tools/integrity/f22h_valuation_verification.py`. Authority: DR-14 (2026-12-09) approved the 17 material forms, their trade units and package definitions and **held every price and valuation**; PR #151 closed RF-57 and RF-98 on the rule that a building without approved unit values is a labor-only floor. RF-07 (Core dollar prices), RF-17, RF-19 and RF-41 remain separate.

## 1. Every held valuation and its source
F22H gives Dead Zone BVU per trade unit for the 17 forms and four existing records. Two sources exist:
- **Catalogue reuse (3 forms):** MAT-092 glass (DZ-LOCAL-064, 15 points "each" = 3.75 BVU), MAT-095 building wire (DZ-LOCAL-031, 4 points per foot = 1.00 BVU), MAT-102 steel angle (DZ-LOCAL-134 per pound × 3.19 lb). The catalogue records are flagged `conditional_reference` with GM review.
- **Labor-content values (the rest):** hours of production or recovery ÷ 8 × the approved wage of the level (2, 3, 5, 8, 12). The **hours are ASSUMPTION**; the wages are approved.
The four existing records (softwood MAT-001, plywood MAT-003, sand MAT-047, gravel MAT-048) also receive labor-content unit values in F22H section 2. No value is approved; all stay Proposed.

## 2. Family-house takeoff: quantities, units, prices (all unit values Proposed; approved lines: 0)
| Id | Material | Quantity | Trade unit | BVU per unit | Extended BVU | Source of the unit value |
|---|---|---:|---|---:|---:|---|
| MAT-001 | softwood stock | 15,000 | board foot | 0.056 | 840.00 | labor content 0.15 h, level 2 |
| MAT-003 | plywood | 40 | sheet | 2.500 | 100.00 | labor content 4 h, level 3 |
| MAT-047 | sand | 8 | cubic yard | 1.000 | 8.00 | labor content 4 h, level 1 |
| MAT-048 | gravel | 12 | cubic yard | 1.500 | 18.00 | labor content 6 h, level 1 |
| MAT-086 | asphalt shingle | 36 | bundle | 2.25 | 81.00 | labor content 6 h, level 2 |
| MAT-088 | fibre batt | 25 | roll | 1.88 | 47.00 | labor content 5 h, level 2 |
| MAT-090 | weather membrane | 7 | roll | 2.25 | 15.75 | labor content 6 h, level 2 |
| MAT-092 | window glass | 80 | square foot | 3.75 | 300.00 | catalogue DZ-LOCAL-064 (pane, size undeclared) |
| MAT-093 | copper pipe 1/2 in | 200 | foot | 0.25 | 50.00 | labor content 0.4 h, level 3 |
| MAT-095 | building wire 12 AWG | 1,500 | foot | 1.00 | 1,500.00 | catalogue DZ-LOCAL-031 (gauge undeclared) |
| MAT-096 | toilet fixture | 1 | each | 7.50 | 7.50 | labor content 12 h, level 3 |
| MAT-097 | lavatory basin | 2 | each | 5.00 | 10.00 | labor content 8 h, level 3 |
| MAT-099 | louvred vent | 4 | each | 0.75 | 3.00 | labor content 2 h, level 2 |
| MAT-100 | portland cement | 20 | bag | 16.00 | 320.00 | labor content 16 h, level 4 |
Total 3,300.25 BVU (F22H rounds to 3,300); without wire 1,800.25 (1,800). Quantities are ASSUMPTION except framing, which F22H tags SOURCE (NAHB, about 15,000 board feet); the external figure was not re-verified here.

## 3. Arithmetic and conversion accuracy
- **Arithmetic:** every unit value recomputes from its recorded hours, level and wage (or catalogue points ÷ 4), and every line and the total re-add. Rounding differences are immaterial (softwood 0.056 held against 0.05625 exact: 840.00 against 843.75; fibre batt 1.88 against 1.875) and total less than 0.2% of the takeoff.
- **Glass conversion is unsupported.** The catalogue values a pane *each*, with no size. The takeoff counts 80 **square feet** at 3.75 BVU, which treats one pane as one square foot. At a 6 sq ft pane the same glass is 13.3 panes and 50.00 BVU; at 12 sq ft, 6.7 panes and 25.00 BVU. The held line (300.00 BVU, 9.1% of the takeoff) is six to twelve times too high under those sizes. F22H already records that a pane size must be declared.
- **Wire conversion is unsupported.** The catalogue values copper wire per foot with no gauge or insulation; the takeoff reads it as insulated 12 AWG building cable. Wire is **1,500 BVU, 45.5% of the takeoff**, so this one assumption sets the total.
- **Labor-content values** depend on hours that no source verifies; the calibration against the approved catalogue (plank 6.7 h, timber piece 8.0 h, glass pane 10.0 h, tarpaulin 18 h at level 2) supports the scale but not each hour figure.

## 4. Missing materials and unsupported assumptions
The takeoff omits materials a finished house needs: nails and fasteners (MAT-016 exists), paint (MAT-035), doors and hardware, interior wall and ceiling finish, flooring, mortar (MAT-049), drain-waste-vent pipe, electrical boxes, devices and fixtures, heating, structural steel (MAT-102) and hydrated lime (MAT-101), and it states footing and slab quantities only through the cement, sand and gravel lines. So the takeoff is **neither complete nor a floor of materials**: it is an incomplete list priced with unapproved values. It must not be treated as a complete replacement value, and no percentage may stand in for the missing quantities.

## 5. Labor-only floor against complete replacement value
| Basis | Replacement value (BVU) | Cost rent a year (BVU, residence, no upkeep term) | Share of a level 1 worker's 319.2 BVU a year |
|---|---:|---:|---:|
| Labor-only floor (in force) | 1,525 | 68.62 | 21.5% |
| Takeoff without wire (held) | 3,325 | 149.64 | 46.9% |
| Takeoff with wire (held) | 4,825 | 217.14 | 68.0% |
The held takeoff would raise the house's value 2.2 to 3.2 times and its reference rent 2.2 to 3.2 times. Purchase price (F22B 3) follows replacement cost, so purchase value moves by the same factor. Other facilities have no takeoff and stay floors. RF-59 and RF-60 figures are reproduced here only for scale and are not modified.

## 6. Exact author approvals required before any valuation is activated
1. **Wire:** the gauge and insulation the catalogue's per-foot value is meant to price, and whether 1 BVU a foot applies to building cable (45.5% of the takeoff).
2. **Glass:** the pane size that maps the catalogue's per-pane value to square feet.
3. **Labor-content hours** for each of the 11 labor-content forms and the four existing records, or the instruction to keep them Proposed.
4. **Quantities:** approve or replace the 14-line family-house takeoff, and decide which of the omitted materials belong in a house's list (the report does not estimate them).
5. **Scope:** whether the takeoff becomes the house's recorded list at all, and how any other facility obtains a list; absent a list the labor-only floor stands.
6. Separate decisions that are not requested here: Core dollar package prices (RF-07), date eligibility (RF-19) and merging the records into the approved materials file (DR-22).
No price, quantity or rent has been activated by this report.
