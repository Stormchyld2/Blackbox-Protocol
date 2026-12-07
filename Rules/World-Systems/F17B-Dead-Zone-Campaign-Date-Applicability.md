# F17B Dead Zone campaign-date applicability

**Status:** Proposed (P), 2026-12-07, under the creator's decision to keep one authoritative Dead Zone catalogue (`data/dead-zone/DEAD-ZONE-CATALOGUE.json`, reference baseline 2051) with campaign-date applicability. Reference figures: `tools/integrity/dz_history.py`. Gaps: `Development/Audits/DZ-CHRONOLOGY-GAPS-2026-12-07.md`.

**Rule.** The Dead Zone begins in 2046. A campaign set in 2046 to 2050 uses the same catalogue as a campaign in 2051, **filtered by the campaign year**. The 2051 reference never makes every product, manufacturer, supplier or settlement retroactively available. Availability codes (F17A) and every other rule are unchanged; this rule only decides what exists yet.

## 1. What is filtered, and by what

| Layer | Meaning | Filter in a campaign year Y |
|---|---|---|
| Surviving pre-collapse equipment | goods that existed before the collapse and still work | not date-filtered; present in the catalogue's product set from 2046, in finite supply and subject to F17A access |
| Salvaged and restored equipment | pre-collapse goods recovered and repaired | needs the repair and recovery infrastructure of a settlement that exists in Y |
| Post-collapse manufactured goods | local items made after the collapse | needs production in a settlement that exists in Y; production start dates are not established (see gaps), so no item is dated here |
| Historically established settlements | a settlement in recognizable form | exists when its approved founding year is at most Y |
| Historically established suppliers | a chain and its branches | a branch is eligible only if its own settlement and the settlement that founded its chain both exist in Y |
| Manufacturing and repair infrastructure | a settlement's documented capability | exists with the settlement; no date beyond the founding year is established |
| Actual local inventory and access | what is on a shelf and who may buy | never derived from this rule: F17 stock, F17A access, local authority |

The settlement founding years are the approved dates in `History/Dead-Zone/08B-DEAD-ZONE-SETTLEMENT-FORMATION.md`. A settlement exists **from its founding year**; within a year this rule does not order events. Dates the canon does not establish are not guessed: they are registered as gaps and treated as unknown, which means a branch or item with an unestablished date is eligible only on the lower bound that is known (its settlement exists), and the GM does not supply the missing date.

## 2. Owned equipment and era transitions

A character keeps what they own. Historical restrictions govern **acquisition and provenance**, never confiscation, and a character who arrives from an earlier campaign year keeps their equipment even where it could not yet be bought. The rule also never lets a campaign year earlier than a settlement's founding use that settlement's supplier as a source.

## 3. Representative dates

The reference figures in `tools/integrity/dz_history.py` are checked at 2046, 2047, 2048, 2049, 2050 and 2051, and at each founding year's exact boundary (absent the year before, present in it).

## 4. Archetypes whose Dead Zone eligibility is unresolved

The catalogue section `referenceArchetypes` holds the nine archetypes the product set omitted. Each record keeps five things apart: catalogue identity, reference valuation (an anchor only), historical eligibility, local stock and acquisition authorization. Where canon shows the archetype existed before the collapse (the 2026 Core catalogue lists it), that provenance is recorded and surviving or restored units are distinguished from new manufacture; where Dead Zone availability or manufacture cannot be established the status stays **unresolved**, and unresolved eligibility **never permits ordinary marketplace acquisition**. A settlement's founding year is only a lower bound for that settlement's operations, not proof that a product was available from that date. Nothing is assigned to a supplier and no stock is generated. A character keeps any unit they own, and a scenario may establish provenance (F17A, section 2 above). The outstanding dependencies are registered as gaps for Global History.
