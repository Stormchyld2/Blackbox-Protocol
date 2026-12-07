---
name: S4 dependency resolution
description: Why S4 is blocked and the proposed D10/D11 resolution
---
# S4 dependency analysis and proposed resolution (2026-12-07)

Status: **Superseded 2026-12-07 by the creator's D10 and D11 approvals** (applied by `tools/integrity/crafting_d10_d11.py`, see D10-D11-CRAFTING-RECONCILIATION-2026-12-07.md). Kept as the dated analysis that preceded them; the substitution findings below were refined by the full catalogue comparison. Both dependencies need creator approval (D10 and D11 of the decision briefs), so this record resolves them as far as the audit may and states the rest as one consolidated decision.

## The two dependencies
1. **D11, specialist tools (26 recipes).** 12 `CT-` tools used by Core recipes exist only as proposed candidates in `CRAFTING-PURCHASE-REFERENCES.json` and are not in the Core catalogue, so 26 recipes need an item the player cannot buy. All 12 carry the availability "GM-established", a GM-authority placeholder that the standing rules forbid.
2. **D10, candle making (1 recipe).** CR-BP-045 has no governing competency. No existing competency fits: DZ-G-096 covers soap only and G-060 (workshop safety) is explicitly not a qualification.

## Substitution test (option b of D11)
Against the current catalogue only one tool has an adequate equivalent: CT-009 food preparation scale and the catalogued 25 lb shipping scale (EXP-1052), whose scope (mass measurement, no automatic food safety) matches. CT-013 has a partial match (manual grain scoop TL-0064, no measuring pail). The other ten have no catalogued equivalent (leatherwork, textile, weaving, pottery, basketry, fermentation, seedling, sieve, masonry, mold set, anvil). Rewriting recipes cannot clear S4; the recipes themselves need those tools.

## Proposed resolution (needs approval)
- **D11: add the 12 tools to the Core catalogue as Proposed records**, with the priced, weighed and packaged data already in the candidate file, in a separate section so the existing product counts and H05 audits stay untouched, and with availability from the approved R11 category rules instead of "GM-established": ten durable general tools C/C, the sewing machine (power) C/Ra, the anvil (facility and specialist) R/Ra. Stock stays unknown. CT-009 may instead map to EXP-1052.
- **D10: recommended (c), remove CR-BP-045 from the first edition**, or (a) assign a competency the creator names. Creating a new competency for one recipe is a larger canon change and is not proposed.

## Effect if approved
S4 would show 49 of 49 runnable recipes with option (c), or 50 of 50 with option (a). Until then the scenario reports 23 runnable, 26 tool-blocked, 1 competency-blocked.

## Related open crafting items (next steps in this block)
MAT reference values and component records, the stale `MARKET-TOOLS-PRODUCTS.json`, and CT-001..016 availability will be reconciled after the D10 and D11 decisions; no recipe was edited here.
