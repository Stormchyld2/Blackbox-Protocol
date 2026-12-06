# Ownership and dependency review — PR #42 (R11) and PR #50 (GE04), 2026-12-06

No action taken on either branch. Findings only.

## PR #42 — R11 marketplace reference defaults (D12 review)

**Owner and age.** Opened 2026-12-04 from `chatgpt/r11-market-defaults` by the creator's account (one commit, "Propose missing market reference stock and era availability defaults"). One new file: `World/Equipment-and-Commerce/MARKET-DEFAULTS-R11.json`. Now 197 commits behind `main`; two checks fail (stale base, built before the definitive catalogue and the integrity tests).

**What it does.** A null-only overlay keyed by retailer and product that fills 1,244 missing era-availability triples and 1,415 missing reference stock quantities, computed against the superseded R6/R10 files.

**Dependency findings.**

| # | Finding | Consequence |
|---|---|---|
| 1 | The gaps it fills now live in the **definitive catalogue** (`CORE-INVENTORY-CATALOGUE.json`: 1,244 null `availability`, 1,329 null `stock_default`, same product population). Standing guardrail: exactly two authoritative catalogues; overlays are historical provenance, not alternate sources. | A separate overlay file cannot be merged as an authority. Any accepted values must be written into the definitive catalogue, marked proposed. |
| 2 | Its stock rule keys quantity to **price in cents** (>= $1,000: 1, >= $250: 2, >= $100: 3, >= $25: 6, else 12) and applies a Dead Zone code from the same table. D4/D13 state dollar prices must not be the basis for Dead Zone market behavior and replace scarcity ranges with BVU market states. | Dead Zone values from R11 conflict with approved decisions; Core/Signal Lost reference stock conflicts with the "do not invent quantities or replenishment" guardrail unless the creator ratifies a policy (D5 Signal Lost weekly restock is pending). |
| 3 | Its availability rule (cold-chain C/R/U, durable food C/R/Ra, specialist C/Ra/U, facility and specialist vehicles R/Ra/U, ordinary vehicles C/Ra/U) is a category heuristic, labelled proposed by its own file. | Plausible as a *candidate* mapping for the Core and Signal Lost positions only; needs creator review per category. The Dead Zone position must come from D13, not this table. |
| 4 | The creator did authorize filling missing values on 2026-12-04 (recorded in the PR). | Authorization is for filling, but the file stays "Proposed"; nothing ratifies the heuristics. |

**Recommended disposition.** Do not merge #42 as written. After the D13 anchor table and D5 procedure are settled, regenerate the availability and stock fills directly in the definitive catalogue from an approved category map, as proposed values, with Dead Zone positions taken from D13 and stock quantities replaced by the approved market-state and restock policy. Keep the PR open as provenance until then; then close it as superseded. Creator decision needed only to ratify the category map and (for Core) whether any reference stock number is wanted at all, since the inventory-automation guardrail forbids inventing quantities.

## PR #50 — GE04 manuscript, global events 2011–2019

**Owner.** Global History workstream (paused for ChatGPT by D15 until disclosure reconciliation and the master timeline are done). 14 commits, two files (`History/Reference/09-HISTORY-INTEGRATION-REGISTER.md`, `History/Website/Core/GLOBAL-EVENTS.md`), CI green (27 checks), 60 commits behind `main`. Both files are protected in the remediation register; GE03 landed on main since the branch point, so a rebase will conflict in `GLOBAL-EVENTS.md`.

**Dependencies.** (a) D15 disclosure reconciliation EX-06 to EX-15 and the GM-only master timeline must be complete before more public events are merged, so that no GM-only fact enters public text. (b) The player-facing timeline must stay consistent with the GE04 decade. (c) Rebase onto GE03 is the Global History owner's task.

**Disposition.** Not mine to modify or merge. Hold until D15 deliverables are complete, then hand back to the owner with the disclosure report. Escalation: none needed.
