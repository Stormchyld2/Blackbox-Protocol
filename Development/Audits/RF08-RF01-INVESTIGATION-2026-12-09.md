# RF-08 and RF-01 investigation: Core and Signal Lost land valuation, and starting assets (2026-12-09)

**Status: noncanonical investigation report. Nothing here is approved. No rule text, value, test expectation or finding status was changed.** Authority: the author's instruction of 2026-12-09 (investigation and decision proposals only). Baseline: main after PRs #144 and #145 (15 blocking findings). Every number below was read from an existing source or reproduced with `python3 -I tools/integrity/property_valuation.py` and the F18B formula; no land price, capitalization rate, tax rate or market multiplier is invented. Proposed wording is marked **NOT APPROVED**.

## 1. The two findings, verbatim from the register
- **RF-01** (authority placeholder, F22A): `F22A placeholder "The GM approves any starting asset" remains`; needs `approve F22B/F22E replacement text`; **Blocking (property chapters)**.
- **RF-08** (completeness, F22G): `Core and Signal Lost land valuation has no procedure`; needs `author decision`; **Blocking (Core and Signal Lost property chapters)**.

## 2. Source inventory and authority class
| Source | What it says | Class |
|---|---|---|
| F18 (Starting funds section) | $2,500 total accessible funds (Core), $1,500 Signal Lost, 100 BVU Dead Zone (D1, 2026-12-06). "Extra savings, vehicles, property, debts and occupational equipment require established background and GM approval." Kits never deducted; a transitional character gets no new allowance. | Approved canon (owner-approved 2026-11-26, D1 2026-12-06). The approval clause has no criteria. |
| F07.1 7.1.13, F07.8 | Starting resources must distinguish owned, borrowed, institutional, shared and consumable; experience confers no equipment; "The GM may override the amount for the campaign"; campaign configuration governs starting-resource restrictions and authorized deviations (F07.1 section 2). | Approved canon |
| F22A 1 | "The GM approves any starting asset under F18." Property may be rented, owned, held in custody; "no new property prices". | Scope approved 2026-11-30; working procedures Proposed. **This sentence is RF-01.** |
| F22B | Five acquisition routes (custody, lease, purchase at replacement cost, construction); Core purchase "with financing" (section 4). | **Proposed (P)** |
| F22E | Five bases of holding (title, lease, custody, possession, recognized claim), title/access/use separate, era procedures. | Bases and era procedures **approved 2026-12-07**; claim ladder details Proposed |
| F22G | Replacement value = mixed-crew labor + materials, times condition; rent from cost; section 2: "Core and Signal Lost land has no procedure here: its value is a recorded quote or comparable sale in the property record." Section 5 and 10: Dead Zone land use value 25% x net rations x 1 BVU = 144 BVU per cultivated acre (96 per held acre). Section 9a wage table approved 2026-12-09. | **Proposed**; DR-11 rent and DR-13 land value provisionally approved, not validated |
| F18A | One lifestyle covers rent or mortgage; income bands; one campaign-wide local factor, "not item by item"; example monthly lines include a $300 car loan and a $1,200 mortgage. | Approved 2026-11-30; numbers need playtest |
| F18B | Financing: 10% minimum down, flat 10% charge, debt payments at most 25% of net income, categories personal 6/12/24, professional 12/24/36, vehicles and commercial or agricultural equipment 24/36/48/60. Era rules: Signal Lost "existing obligations persist, GM controls surviving banking"; Dead Zone financing disabled by default. | Proposed working defaults |
| STARTING-INVENTORIES.md and JSON | Occupation kits, never starting cash; "A vehicle is not a kit item." | Author-approved kit source. Line 11 is stale (below). |
| CORE-INVENTORY-CATALOGUE.json | 130 vehicle assets ($249.99 bicycle to $160,000 brush truck), 62 facility assets, **no land, parcel or building product**. | Authoritative inventory (Core and Signal Lost) |

## 3. Missing authority and contradictions found
1. **Circular gate (RF-01).** F22A defers to "under F18"; F18 defers to "established background and GM approval". Neither states criteria, a cost basis or limits, so the chain ends in an undefined GM decision.
2. **No real property in the financing rules.** F22B section 4 says Core purchase may use financing, but F18B lists no real-property category; real property is not an eligible class (eligibility is "explicit, never inferred").
3. **Stale statement.** STARTING-INVENTORIES.md line 11 says Signal Lost and Dead Zone starting funds "are not yet defined"; F18 D1 (2026-12-06) defines $1,500 and 100 BVU. (Kit file is author-approved: report only, no edit.)
4. **Land without improvements prices at zero.** F22B route 3 sets the purchase price to replacement cost, and F22G replacement value counts labor and materials only. A parcel with no structure therefore has value 0 and rent 0. Reproduced: the formula has no land term, and the tool's only land value is `landDeadZone` (144 BVU per cultivated acre).
5. **Labor-only floor is not a price.** F22G finding 6.1 already calls Core and Signal Lost rents "a floor". The purchase side has no equivalent statement.
6. **Local factor versus market state.** F18A says apply one local factor once, not item by item; F22G applies the F18C market states (0.75 to 2) to cost rent. A recorded land quote is already local; neither source says whether the factor or state applies again.
7. **F22G formula text** ends "plus land use value where land is leased" but the land term exists only for Dead Zone cultivated land (no Core or Signal Lost term).

## 4. RF-08: reproduced calculations and where assumptions enter
Reproduced from the tool and F22G (all labor-only, Proposed, no land):
| Item | Core | Signal Lost | Dead Zone |
|---|---:|---:|---:|
| Family house replacement labor value | $22,024 (820 h) | $37,602 (1,400 h, era factor 0.70) | 1,525 BVU (2,000 h) |
| Reference rent per year | $3,193 | not tabulated | 221 BVU |
| Land term | **none** | **none** | 144 BVU per cultivated acre per year; 96 per held acre (RF-69 to RF-73 open) |
| Starting funds | $2,500 | $1,500 | 100 BVU |
| House labor value as multiple of starting funds | 8.8x | 25.1x | 15.25x |

Where unsupported assumptions enter: (a) every Core and Signal Lost land figure would be an author input (none exists); (b) the Dead Zone 25% landlord share, 1.5 holding factor and 1 BVU per ration are the only land inputs anywhere and are Dead Zone-only; (c) deriving Core land value from yield would need a Core price per ration, which no approved source supplies (DR-04 food prices are Dead Zone BVU), so no income-based Core land value can be computed from approved canon.

**Dead Zone import check.** F22G section 5 and 10, F20B and F20D are Dead Zone-only (BVU). F20A production itself is era-neutral ("Core, Signal Lost and Dead Zone use the same procedure"), but its land is a plot, not a priced asset. No Dead Zone land value is applied to Core or Signal Lost by any rule; the only leak is the stray formula text in item 7 above.

**Ownership, access, occupancy, tenancy, transferable rights.** F22E already separates them: title (owns), access (enters), use (operates); bases of holding: title and lease carry a price, custody, possession and recognized claim carry obligations only. Land valuation therefore attaches only to **title transfer** and **lease**; Core tenancy is a lease, Dead Zone tenancy is F20D (25% in kind). Occupancy and access in Signal Lost disruption are governed by F22E (requisition or evacuation moves access or use only; title persists).

## 5. RF-01: reproduced facts and gaps
- **What a new character receives (approved):** funds $2,500 / $1,500 / 100 BVU (cash and bank split in Core and Signal Lost, one unspent-BVU number in Dead Zone); the occupation kit (ordinary, constrained or well-supported), never deducted, never cash; **no** vehicle, property or cash from occupation.
- **Kits are separate from starting assets.** F07.8, F18 and the kit file all agree: kits are free and are not funds; "ownership confers no competency".
- **Vehicles are priceable** from the catalogue, so a starting vehicle needs no new data. All catalogue vehicles require GM approval and have availability codes. Cheapest motorized: motorcycle $3,600 (more than the $2,500 funds), pickup $12,400, so a purchase at creation can only be financed or declined.
- **Debt and financing.** F18B can be applied to a starting vehicle with existing approved formulas. Worked reproduction (F18B method): pickup $12,400: down $1,240, principal $11,160, charge $1,116, total $12,276, 48 x $255.75. The F18B $24,000 vehicle: down $2,400, 48 x $495 (down payment $2,400 leaves $100 of the $2,500). Affordability: Skilled net $3,750, cap 25% = $937.50, Modest $2,600 plus $495 leaves $655; Entry net $2,200, cap $550, Modest fails (-$895 against income) but Poverty $1,400 plus $495 leaves $305. F18B requires "reliable recurring income" and does not say whether an occupation income band at creation counts.
- **Real property.** House labor value is 8.8x Core funds and not financeable (contradiction 2). Housing in ordinary life is the lifestyle line, not an asset.
- **Era.** Core: all of the above. Signal Lost: financing is "GM controls surviving banking", so new financing at creation has no rule; existing obligations may persist. Dead Zone: no financing by default, 100 BVU, custody or possession only (F22E).
- **Does the placeholder block character generation?** No. Funds and kits execute without it (F07.1 7.1.13, F07.8). It blocks only **assets beyond funds and kit**: vehicle, owned property, starting debt, and the property chapters that quote the sentence.

## 6. Cross-system dependencies
Genuine: F18 (the circular gate), F18B (creation-time financing and a property category), F22B routes, F22E bases of holding, F07.1 7.1.13 and F07.8 (starting resources), F22G (improvement floor, land term). Optional and not needed for these findings: F22C upkeep (structures only; land has no upkeep), F20D tenancy (Dead Zone), F18C market states, F18A local factor (one campaign-wide factor, but see item 6), housing affordability (RF-59/60, separate block). **Referred, not touched:** any history of regional land prices or land tenure belongs to Atlas's History work; STARTING-INVENTORIES.md line 11 belongs to the kit-file author.

## 7. Gameplay executability (current rules)
Legend: **E** executable with approved canon, **G** executable only with a documented GM decision, **B** blocked by missing rule or data.
| Case | Result | Why |
|---|---|---|
| R1 Core character buys a house plot with a house | **G** | Improvements: F22G floor (Proposed). Land: needs a quote; nothing supplies it. |
| R2 Core character leases land | **G** | Rent floor for structures exists; no land term. |
| R3 Signal Lost character seeks land access during disruption | **E** for access, **G** for any price | F22E (approved) grants access and use by agreement or requisition; no valuation needed unless money changes hands. |
| R4 Property with land and improvements | **G** | Improvements from F22G; land by quote. |
| R5 Land without improvements, Core or Signal Lost | **B** | Formula gives 0 (item 4). |
| R6 Dead Zone cultivated land | **E** provisionally | 144 BVU use value, RF-69 to RF-73 still open (separate). |
| S1 New Core character with occupation kit | **E** | F07.8, F18, kit file. |
| S2 Character starts with a vehicle | **G** | Catalogue price exists; needs the GM approval gate and whether creation-time financing is allowed. |
| S3 Character starts with a residence | **E** if housing is lifestyle or custody or lease; **B** if the character wants title | Title price is 8.8x funds and not financeable. |
| S4 Character starts with financing or debt | **G** | F18B formula exists; creation-time use and income eligibility are not stated. |
| S5 Signal Lost creation | **E** for funds and kit; **G** for debt or vehicle | F18B Signal Lost wording is "GM controls". |
| S6 Dead Zone creation | **E** for funds and kit; custody or possession by F22E; no debt by default | |

**Minimum author decisions:** RF-08: whether Core and Signal Lost land has a reference procedure or is quote-only by design (Option A or B below). RF-01: whether starting assets beyond funds and kit exist at all, and whether F18B applies at creation.

## 8. RF-08 decision matrix
| Field | **A: Quote record, no reference price (recommended)** | **B: Author-supplied land reference table** | **C: Income-based land value** |
|---|---|---|---|
| Canonical basis | F22G section 2 already states land is "a recorded quote or comparable sale"; F22G section 1 already ranks agreed price, recorded sale, ruling above any reference | New author input: reference dollars by land class | Dead Zone formula (F22G 5) extended; needs a Core and Signal Lost price per ration and a share, neither approved |
| Procedure | The property record carries a **land quote** (source, date, area, class, holder). Precedence: agreed price, recorded comparable sale in the same campaign, a ruling by the issuing authority. Purchase price = land quote + improvements (F22G replacement x condition). Lease = land rent quote + improvements rent. **No quote means no sale or lease**; use custody, possession or a claim (F22E). The F22G improvement value is stated as a floor on structures. Quote used once, recorded, not re-rolled. | A table of reference land values per class (for example residential lot, commercial lot, agricultural acre, undeveloped), set once per campaign with the F18A local factor; Signal Lost uses the same table with F18C market states | Rent = share x net rations x Core price per ration, agricultural land only |
| Numerical effect | None to existing values. Example: Core house improvements $22,024 plus a land quote $L; every total depends on $L. Illustration of sensitivity only: land equal to 0.5x, 1x, 2x the improvement value gives totals $33,036, $44,048, $66,072 (no price implied). Land with no structure: price = quote (no longer 0). | Depends entirely on the approved table | Cannot be computed from approved canon |
| Era | Core and Signal Lost: dollars only. Signal Lost: quote may reflect F18C state once. Dead Zone unchanged. | Core and Signal Lost only; Dead Zone stays BVU | Core and Signal Lost agricultural land only |
| Dependencies | F22B route 3 wording, F22G sections 2 and 4, F22E (recording) | F22B, F22G, F18A local factor, F18C | F20A, F20D, F18 food prices, DR-04 |
| Risks | Land value still rests on a quote, so it needs an explicit workflow (above) to be more than a GM improvisation; players can still not know a price in advance | Requires inventing or sourcing numbers; classes may be insufficient; possible conflict with "no new property prices" (F22A) | Covers only farmland; unsourced share and price; risks importing Dead Zone assumptions |
| Recommendation | **Least disruptive executable solution.** Closes RF-08 by design only if the author accepts that Core and Signal Lost land has no reference price. | Do only if the author wants a table and supplies the values; can follow A as an extension | Not recommended now |

**Proposed wording (NOT APPROVED), F22G section 2, replacing the Land bullet:** "Land: Core and Signal Lost land is valued by a **land quote** recorded in the property record before any sale or lease: an agreed price, a recorded comparable sale in the same campaign, or a ruling by the authority that issued the title. Purchase price is the land quote plus the improvements' replacement value times condition; a lease is the land rent quote plus the improvements' reference rent. The improvement value is a floor for structures, never a price for land. Where no quote exists the land is not for sale or lease and the parties use custody, possession or a recognized claim (F22E). The quote is already local; the F18A local factor is not applied again, and in Signal Lost the F18C market state is applied once at the time the quote is made. Dead Zone land use value (section 5) is not used in Core or Signal Lost."

**Questions for the author (RF-08):** (1) Accept A, with Core and Signal Lost land quote-only by design? (2) If B, supply the land classes and reference values. (3) May a lease charge land and improvements separately (as in A)? (4) Confirm the local factor and market state are not reapplied to a quote.

## 9. RF-01 decision matrix
| Field | **A: Paid-for assets through existing rules (recommended)** | **B: Funds and kit only** | **C: Background asset allowance** |
|---|---|---|---|
| Canonical basis | F18 lines on funds and approval, F18B formula, F22B and F22E routes, F07.1 campaign configuration and GM amount override | F07.1 7.1.13, F07.8, kit file, which already say kits are not funds and "a vehicle is not a kit item" | None; a new wealth system |
| Procedure | A starting asset is one the character **pays for from starting funds or finances under F18B at creation**, priced from the catalogue (vehicles) or F22B (property). Housing is the lifestyle line. Title-owned property is not a starting asset; the character may start with custody, lease or possession (F22E, F22B routes 1 and 2). Pre-existing debt is a recorded F18B-shaped schedule inside the 25% cap; it is never a source of funds. Any deviation or a larger amount is a **campaign configuration entry** (the existing GM override), not a per-character GM approval. | No starting asset beyond funds and kit; everything else is acquired in play | A fixed allowance (new numbers) per background |
| Numerical effect | $12,400 pickup: down $1,240, 48 x $255.75; $24,000 vehicle: down $2,400, 48 x $495; both pass the 25% cap on net $3,750 and fail or pass depending on the lifestyle tier shown in section 5. No new numbers. | None | Unknown |
| Era | Core all; Signal Lost: financing only if an obligation already exists or the campaign configuration enables it (F18B says "GM controls"); Dead Zone: custody or possession only, no debt | All eras | All eras |
| Dependencies | F18B (apply at creation; income at creation), F22B, F22E, F07.1 | F18 line 10 and F18A debt examples need reconciling | F18, F22A, F22B, F07 |
| Risks | F18B income eligibility at creation must be stated (does the occupation income band count); Signal Lost financing at creation has no basis | Contradicts the F18 clause allowing vehicles, property and debts by background, and the F18A car loan and mortgage examples | Creates a new wealth system (not authorized) |
| Recommendation | **Least disruptive executable solution; preserves kits, funds and approved F22E bases of holding.** | Simplest and safe | Not recommended without approval |

**Proposed wording (NOT APPROVED), replacing F22A section 1 last sentence ("The GM approves any starting asset under F18"):** "A starting asset is one the character acquires at creation by an F22B route, paid from starting funds or financed under F18B on the character's established monthly income, priced from the catalogue or F22G. Occupation kits are separate and are never deducted. Ordinary housing is the lifestyle line. Title-owned property is not a starting asset; custody, lease or possession is. A starting debt is a recorded scheduled payment within the F18B limits and is never a source of funds. Dead Zone starting funds are 100 BVU with no financing. Any exception is an entry in the campaign's starting-resource configuration (F07.1), recorded once for all characters."

**Questions for the author (RF-01):** (1) Choose A or B (or C if a new allowance is intended). (2) If A: may an occupation's income band count as established income at creation, and may Signal Lost campaigns enable creation-time financing? (3) Are title-owned starting properties excluded (as in A), or allowed through campaign configuration only? (4) Amend F18's "established background and GM approval" clause to point to the same procedure so the chain is no longer circular?

## 10. Recommended resolutions (summary)
RF-08: Option A (quote record, with the explicit workflow and floor wording above), with Option B as an optional later extension if the author supplies land values. RF-01: Option A, restating F22A section 1 and F18's approval clause as a campaign-configuration entry plus the existing F18B and F22B routes. Neither closes without the author's answers; findings remain **Blocking** and no value, rule text or status was changed.

## 11. Stop
Investigation and proposals only. No implementation, no finding closure, no other audit started.
