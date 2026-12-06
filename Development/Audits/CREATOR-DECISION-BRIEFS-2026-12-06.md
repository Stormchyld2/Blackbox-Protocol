# Creator decision briefs (CICA Block 6, 2026-12-06)

Every item below is a decision only the creator can make. Status for all: **REQUIRES CREATOR DECISION**. The remediation work did not decide any of them, and nothing here is approved canon. "Recommendation" lines are labelled suggestions with the reasoning, so the creator can accept, change or reject them. The software is out of scope; each brief is stated for the paper game.

**Numbering note:** the eleven open items are eight of the nine decisions from the tabletop readiness plan (D1, D2, D4–D9; D3 is now decided, see below) plus three found in the repository during remediation (D10–D12). If the creator's own directive numbers the eleven differently, map by subject.

## Decided during remediation (recorded, not open)
- **D3 Public-safe chronology — DECIDED 2026-12-06 (creator ruling).** Project Looking Glass and the Blackbox Architecture are not public knowledge in 2026; the 1991 Blackbox Initiative's authorization, scope and operations stay classified; fragmentary references and the authorized recovered memo may appear only within H05 boundaries. Applied in Block 3 (05A, 03A, Foundation hook). Files still carrying mentions are listed as `under_review` in `data/visibility/disclosure-exceptions.proposed.json`.
- **Equipment catalogue classification — DECIDED 2026-12-06.** `EQUIPMENT-CATALOGUE.md` is a supporting equipment reference; legend owned by `Rules/World-Systems/F17A-Availability-Codes-and-Era-Access.md`.

## Open decisions

### D1 Signal Lost and Dead Zone starting funds
- **Question:** what funds does a native Signal Lost or Dead Zone character start with? Blackbox Protocol is fixed at $2,500.
- **Why it matters:** blocks Signal Lost and Dead Zone character creation. The rules say "not yet defined, do not invent" (`Rules/Characters/F07.1`, `Mechanics/Characters/F07.2-F07.12`, `F18`).
- **Options:** (a) none: characters start with equipment only; (b) a number in abstract units per era; (c) a number of ration or barter units instead of dollars.
- **Recommendation (suggestion only):** (a) or (c). The $-to-barter conversion is already ruled out as automatic, so a dollar figure invites the conversion the rules forbid.
- **Unblocks:** SL and DZ creation; F18; Survival Handbook starting kits.

### D2 Agriculture and livestock numbers
- **Question:** yield per season, season length, work duration and spoilage for crops and livestock, in all three eras.
- **Why it matters:** the Crop Farmer pregenerated character cannot farm without them; F28 Agriculture row and Survival Handbook depend on them. Source: the production section of `F20`.
- **Options:** (a) one abstract yield per field per season with a spoilage fraction; (b) per-crop table; (c) defer to the GM, with guidance only.
- **Recommendation:** (a) for the first edition. It matches the "abstract ration" design and keeps the paper bookkeeping small.
- **Unblocks:** Survival Handbook, DZ settlements, the Crop Farmer pregenerated character.

### D4 Dead Zone economy
- **Question:** prices, stock, currencies and the years 2046–2050 (the catalogue data is fixed at 2051).
- **Why it matters:** blocks Dead Zone purchasing. `data/dead-zone/DEAD-ZONE-CATALOGUE.json` is one of the two authoritative catalogues, with 631 products and no prices (`price_cents` is null throughout).
- **Options:** (a) barter-value tiers instead of prices; (b) per-settlement price tables; (c) a single reference value with GM-set local factors.
- **Recommendation:** (a) or (c); (c) matches the existing F18A "local factor" model.
- **Unblocks:** DZ equipment book, DZ starting kits.

### D5 Signal Lost market rules
- **Question:** availability and pricing in Signal Lost. SL uses the Core catalogue, but `F18A §4` reduces other eras to one GM-set local factor.
- **Why it matters:** blocks Signal Lost purchasing and shortage handling.
- **Options:** (a) keep the single local factor; (b) add a per-category shortage table; (c) keep availability codes only.
- **Recommendation:** (c) with a one-page shortage procedure, because F17A already defines the codes and the access workflow.
- **Unblocks:** SL purchasing, GM restock procedure.

### D6 Signal Lost and Dead Zone crafting scope
- **Question:** how far should the first edition go? Core has a small proposed recipe set; SL and DZ have none.
- **Why it matters:** the Survival Handbook, Signal Lost and Dead Zone books. Plan: `Mechanics/Crafting-and-Construction/PROGRESSIVE-CRAFTING-PLAN.md`.
- **Options:** (a) Core only in the first edition; (b) a short SL and DZ list; (c) the full plan.
- **Recommendation:** (a) or (b). Fifty Core recipes are still unapproved, so more recipes add unapproved volume.
- **Unblocks:** scope of three books.

### D7 Settlement unit conversions
- **Question:** what a granary, workshop or clinic produces in service units.
- **Why it matters:** F22 open gates; settlement play in Signal Lost and Dead Zone.
- **Options:** (a) one service unit per facility per period with fixed upkeep; (b) per-facility tables.
- **Recommendation:** (a) for the first edition.
- **Unblocks:** F22, settlement play.

### D8 Core crafting numbers
- **Question:** approve the pending conversions and the proposed Core recipes (`CRAFTING-RECIPES-CORE.json`: 50 recipes, 49 proposed and 1 blocked).
- **Why it matters:** the Equipment and Survival books. Test fixtures enforce counts, so any approved change also needs a matching fixture update.
- **Options:** (a) approve all as proposed after a playtest; (b) approve a subset; (c) reject and redraft.
- **Recommendation:** (b), starting with recipes whose lead competency, tools and materials already resolve in the verification tests.
- **Unblocks:** Core crafting chapter.

### D9 Core generic weapon and armor table
- **Question:** is the Core generic weapon and armor table complete? The Players Handbook outline marks rows 12.7 and 15.6 "generic weapon table DESIGN NEEDED".
- **Why it matters:** Players Handbook chapters 12 and 15. Weapon and armor numbers exist in `F12A` and `FIREARM-COMBAT-STATS.json`; the open point is the generic table, not the specific models.
- **Options:** (a) declare F12A sufficient and generate the table from it; (b) author a short generic table.
- **Recommendation:** (a). It adds no new numbers.
- **Unblocks:** chapters 12 and 15.

### D10 CR-BP-045 governing competency
- **Question:** which competency governs recipe CR-BP-045 (candle making)? No governing competency is approved; the recipe is `blocked_owner_ruling`. Workshop safety (G-060) is explicitly not a substitute.
- **Why it matters:** the recipe cannot be used at the table; the dependency test treats it as the one allowed blocked recipe.
- **Options:** (a) assign an existing competency; (b) approve a new one; (c) remove the recipe from the first edition.
- **Recommendation:** (c) or (a). A new competency is a larger canon change for one recipe.
- **Unblocks:** CR-BP-045 and the recipe count in tests.

### D11 Specialist crafting tools
- **Question:** 16 specialist crafting tools (`CT-` identifiers) exist only as proposed candidates in `CRAFTING-PURCHASE-REFERENCES.json`; recipes use 12 of them and they are not in the authoritative inventory catalogue.
- **Why it matters:** a recipe cannot require a tool the player cannot buy. Catalogue edits belong to the inventory-engine workstream, so remediation did not touch them.
- **Options:** (a) add approved tools to the Core catalogue; (b) rewrite recipes to use archetypes already catalogued; (c) keep tools as GM-supplied workshop equipment, outside the catalogue.
- **Recommendation:** decide with the inventory-engine owner so the catalogue gets one change; (b) adds no new items.
- **Unblocks:** recipe tool requirements.

### D12 R11 market defaults
- **Question:** merge, revise or reject the R11 market defaults (proposal on branch `chatgpt/r11-market-defaults`, PR #42, unmerged), which would fill era availability and stock for the Core products that lack them.
- **Why it matters:** the Core catalogue has products without a three-era availability code or stock default; paper play needs either defaults or a GM rule.
- **Options:** (a) merge as proposed after review; (b) revise; (c) reject and use per-category defaults from F17A.
- **Recommendation:** review on its own branch; it is inventory-engine work, so remediation did not touch it.
- **Unblocks:** era availability for the remaining Core products.

## Not decided here (for the record)
- The status of the files listed `under_review` in the disclosure exception register belongs to the creator and the Global History owner.
- Any change to R01–R06, character creation constants or derived-statistic formulas. These are protected by the constants and owner-document tests and need explicit approval.

## Blocking and dependency map (auditor's assessment)
"Blocks" is what stops: **G** = paper gameplay, **P** = publication. Sources are the canonical files that hold the gap; the briefs above give the deficiency, options and recommendation.

| ID | Canonical sources | Blocks | Depends on / consequence |
|---|---|---|---|
| D1 | `Rules/Characters/F07.1`, `Mechanics/Characters/F07.2-F07.12`, `Rules/World-Systems/F18` | G and P (Signal Lost and Dead Zone character creation) | Constrains D4 and D5; changes the funds constant in `tests/fixtures/constants-register.json` |
| D2 | `Rules/World-Systems/F20` production section | G (farming) and P (Survival Handbook, Dead Zone, F28 Agriculture row) | Feeds D7 settlement production; F28 is protected |
| D4 | `data/dead-zone/DEAD-ZONE-CATALOGUE.json`, `F18A` | G and P (Dead Zone purchasing) | Depends on D1; the catalogue is a protected inventory artifact |
| D5 | `F18A §4`, `Rules/World-Systems/F17A-Availability-Codes-and-Era-Access.md`, `CORE-INVENTORY-CATALOGUE.json` | G and P (Signal Lost purchasing) | Depends on D1; related to D12 |
| D6 | `Mechanics/Crafting-and-Construction/PROGRESSIVE-CRAFTING-PLAN.md` | P (book scope); Core play unaffected | Sets the work for D8, D11 |
| D7 | `Rules/World-Systems/F22A-Property-and-Headquarters.md`, `F22` open gates | G (settlement play) and P | Depends on D2 |
| D8 | `CRAFTING-RECIPES-CORE.json`, `CRAFTING-PURCHASE-REFERENCES.json` | G (Core crafting) and P | Depends on D10, D11; recipe counts are pinned by tests |
| D9 | `Publications/Players-Handbook/00-OUTLINE.md` rows 12.7 and 15.6, `Mechanics/Combat-and-Health/F12A` | P (chapters 12 and 15); specific weapons are already playable | The outline is protected |
| D10 | `CRAFTING-RECIPES-CORE.json` (CR-BP-045) | G and P for one recipe | Part of D8 |
| D11 | `CRAFTING-PURCHASE-REFERENCES.json` `specialist_tool_candidates` | G (26 of 50 Core recipes) | Needs the inventory-engine owner; part of D8 |
| D12 | branch `chatgpt/r11-market-defaults` (PR #42) | P (Core catalogue completeness); play can use F17A category defaults | Related to D5; inventory-engine workstream |

Findings that also need a creator or history-owner decision: the ten `under_review` files in `data/visibility/disclosure-exceptions.proposed.json` (EX-06 to EX-15), and a stale `MARKET-TOOLS-PRODUCTS.json` reference in the crafting source references.
