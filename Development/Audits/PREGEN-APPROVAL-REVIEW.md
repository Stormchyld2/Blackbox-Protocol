# Six pregenerated characters — editorial approval review 1

> **Historical record (note added 2026-12-06).** This is review 1 of the original six. It is superseded: ten pregenerated characters were approved 2026-12-01 (`World/Characters/PREGENERATED-CHARACTERS.md`, review 2 in this file). The status line below describes 2026-11-25 only.

Date: 2026-11-25. Status: **reviewed, not yet approved**. Source: World/Characters/PREGENERATED-CHARACTERS.md.

## Character roster and baseline
| Character | Occupation | CDR | Personal competency points | Primary strength | Open record |
|---|---|---:|---:|---|---|
| Dana Reyes | Private Investigator O-001 | 4,900 | 10/10 | Search 55, Persuasion 50 | Contact, access, funds/debts, relationships |
| Marcus Oyelaran | Radio Communications Specialist O-110 | 6,000 | 10/10 | Electronics 72, Mechanics 67 | Contact, access, funds/debts, relationships |
| Elena Vasquez | Firefighter O-229 | 5,600 | 8/10 | Search 65, Medicine 57 | Contact, access, funds/debts, relationships |
| Tomas Whitfield | Chef O-291 | 4,900 | 10/10 | Crafting 60, Persuasion 60 | Contact, access, funds/debts, relationships |
| Priya Nair | Automotive Mechanic O-148 | 4,700 | 4/10 | Mechanics 55, Search 55 | Contact, access, funds/debts, relationships |
| Samuel Okafor | Nurse O-057 | 8,800 | 8/10 | Medicine 62, Search 62 | Contact, access, funds/debts, relationships |

## Checks and issues
- The source's prior scripted validation reports all six at 350 attribute points, 100 occupation points, 100 personal general points, with skills at or below 85 and competency budgets at or below 10. This review **does not claim to have independently rerun that script**.
- Unspent personal competency budgets (Elena 2, Priya 6, Samuel 2) are legal; do not automatically allocate them. Confirm intentional design before final approval.
- Samuel starts Nursing practice III and targets IV. Under the **approved** simplified eligibility rule, he does not need 60,000 global CDR, but still needs all level-specific prerequisites (or approved target-specific equivalency), 400 effective hours for Nursing Practice IV, supervision, resources and assessment. Do not grant the level automatically.
- Elena's Fire service operations III → IV is another explicit progression regression case.
- Each sheet explicitly leaves starting funds/debts, contact limits, access records, relationships and goals for player/GM completion. For ready-to-play published pregens, supply a GM-approved default or a clearly labeled fill-in field; do not invent assets or permissions.
- Each character points to a starting inventory kit, but kit prices, carry mass, quantities and any occupation-specific access restrictions must be cross-checked against STARTING-INVENTORIES.md and the equipment catalogue in the next pass.
- Combat, survival and scene utility require human playtest; numeric character-creation validity does not establish encounter balance.

## Proposed approval sequence
1. Approve six character concepts and baseline attributes/skill allocations as written, subject to owner review.
2. Confirm unspent competency points remain intentionally unspent.
3. Validate kit masses, costs and item IDs; decide whether defaults for contacts/funds/access are necessary.
4. Approve the six publication sheets after the simplified-learning decision and complete prerequisite/gear regression.

No character statistics or inventory records changed by this review.

## Approved minimum background standard — user direction 2026-11-25
Every published ready-to-play pregen must include, at minimum:
1. **Identity and occupation:** name, current role, one-sentence history, and one immediate personal motivation.
2. **One relationship:** a named person or organization and the nature of the relationship (ally, dependent, employer, rival, etc.).
3. **One usable contact:** name or role, how to reach them, one specific kind of assistance they can reasonably offer, and one limitation or cost. A contact is not guaranteed to cooperate.
4. **One access record:** the location, service, system or resource the character can legitimately access, why, and its boundaries; record “none” explicitly if no special access is justified. No blanket authority or automatic clearance.
5. **Starting finances:** GM-approved available funds, debts or obligations, or an explicit campaign-dependent field to be completed before play. No invented default wealth.
6. **One actionable goal or complication** that the GM can bring into a session.

**Publication rule:** A character can be presented as a customizable template with blanks, but cannot be labeled **ready to play** until each minimum field is completed or explicitly marked “none/not applicable” where allowed. The GM validates funds, access and contacts against the campaign and era. These fields confer no automatic skill bonuses, equipment or institutional authority. Apply consistently to all six characters; preserve existing character concepts and mechanics. This establishes the minimum only; specific names, amounts and permissions remain to be authored and approved.

# Review 2 — re-check against current canon (2026-12-01)
Status: **checked, still not approved by Jason.** No character statistic, kit or sheet was changed.

Automated: `tests/pregen-canon-reference.test.mjs` parses `World/Characters/PREGENERATED-CHARACTERS.md` and checks, for all six: seven attributes 15–80 totalling 350; every derived value against DESIGN-NOTES 3.x (Health floor((STR+CON)/10), Stamina floor((CON+WIL)/2), Resilience floor((WIL+CON)/2), Initiative floor((DEX+PER)/2), Movement index, Recovery floor((2×CON+WIL)/3), Walk max(1, floor(M/5)), Carry STR×0.5); all 30 skills present with half-governing-attribute base; stated skills equal base + occupational + personal points; occupational 100 (max 30 each) and personal 100 (max 20 each); skills ≤ 85; occupational allocation equal to the profile in `Mechanics/Characters/OCCUPATION-INDEX.json`; baseline grants equal to the profile; competency costs c×[M(L)−M(O)], bonuses +0/+5/+10/+15/+20, personal spend ≤ 10 and CDR 100×c×(2^L−1) summed; kit equal to `World/Equipment-and-Commerce/STARTING-INVENTORIES.json` and every EQ id in the catalogue; all six background fields present.

Result: **no inconsistencies found.** The old five-attribute model does not appear. The earlier script report is now independently reproduced.

Still for Jason's ruling: (1) approve the six concepts and numbers as written; (2) unspent competency points (Elena 2, Priya 6, Samuel 2) stay unspent or get spent; (3) Samuel (Nursing practice III, target IV) and Elena (Fire service III to IV) remain the progression regression cases and receive no free level; (4) whether to supply default funds, contact and access values or leave them GM-set; (5) print test of the six sheets and the human playtest (PT-08) are still open.

## Review 3 (2026-12-01): four pregens added, ten in total

Jason asked for ten pregens (the original six plus four). The four added are **Imani Brooks, Police Officer (O-018, Law Enforcement)**, **Callum Reid, Wilderness Guide (O-180, Outdoorsman)**, **Hannah Lindqvist, Crop Farmer (O-201, Agriculturalist)** and **Rafael Duarte, Smuggler (O-251, Criminal)**. They use families and skill sets the first six do not (combat and law, wilderness, farming, logistics and street trade), the same creation procedure, the profile's occupational allocation, the occupation's baseline grants and the ordinary-tier kit. `tests/pregen-canon-reference.test.mjs` now expects ten sections and passes all assertions for each. Unspent competency points are Callum 2, Hannah 2 and Rafael 4 (upgrades beyond the baseline grants would cost more than remains); with Elena 2, Priya 6 and Samuel 2 the question of leaving them unspent is still open for Jason. The four new ones are not approved by Jason, and funds, contact availability and access stay GM-set.
