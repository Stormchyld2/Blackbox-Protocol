# Inventory catalogue authority index

Added 2026-12-06 from the owner directive in `AGENTS.md` ("Standing guardrail — definitive inventory catalogues", 2026-12-05). This file classifies; it changes no data and no rule.

## Authoritative (exactly two)

| File | Use |
|---|---|
| `World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json` | Core and Signal Lost inventory reference data |
| `data/dead-zone/DEAD-ZONE-CATALOGUE.json` | Dead Zone inventory reference data |

Bundled offline copies and filtered projections are derived artifacts, not authorities. Campaign stock, ownership, custody and transactions are GM-authoritative and separate from reference data.

## Legacy and historical provenance only (not runtime or rule sources)

Named by the directive as "legacy catalogues, expansion drafts and R7–R10 overlays":

- `MARKET-CATALOGUE-R6.json`
- `MARKET-RECONCILIATION-R7.json`
- `MARKET-RETAIL-ACCESS-R10.json`
- `MARKET-VEHICLES-R9.json`
- `MARKET-PRODUCTS.json`, `MARKET-TOOLS-PRODUCTS.json`
- `RETAIL-EXPANSION-DRAFT.json`, `RETAIL-EXPANSION-R6.md`, `RETAIL-EXPANSION-R7.md`

These files are unchanged. They are classified here rather than edited in place because several are machine-read data.

## Not classified by the directive (owner confirmation requested)

These are neither named as authoritative nor as legacy. The inventory owner should classify them:

- `World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md`: the 145 equipment archetypes (`EQ-` IDs) that kits and catalogue products reference, plus the **availability code legend** (C, R, Ra, U and the per-era storefront procedure). The legend currently has no authoritative home outside this file.
- `World/Equipment-and-Commerce/MARKETPLACE-OPERATIONS.md`, `MARKETPLACE-TOOLS-EXPANSION.md`, `RETAILER-REGISTRY.json`.
- `data/dead-zone/*.proposed.json`, `supplier-*.json`.
- `World/Equipment-and-Commerce/STARTING-INVENTORIES.json` and `.md`: occupation kits (referenced by character creation; kept as the kit source).
- `MARKET-DEFAULTS-R11.json` (proposal on branch `chatgpt/r11-market-defaults`, not on `main`).
