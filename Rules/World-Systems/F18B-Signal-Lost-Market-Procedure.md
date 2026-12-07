# F18B Signal Lost market procedure and GM worksheet

**Status:** Proposed (P), 2026-12-07, under the creator's 2026-12-06 work order (D5, recommended option c: availability codes plus a short shortage procedure). All numbers below are proposed defaults inside the existing F18 Signal Lost ranges and need playtesting (F36). Reference arithmetic: `tools/integrity/sl_market.py`.

**Scope.** Signal Lost only. Prices, funds, wages and purchases stay in dollars (cents) as in F18; Dead Zone's BVU economy (D4/D13) is a separate system and never applies here. Availability codes, access and transaction steps stay in F17A; seller stock and weekly restock timing stay in F17. This procedure only supplies what those left to the GM: when a category is short, what it costs, and how much a buyer can take.

## 1. Market state (set once per market and supply category)

A market is one location's seller. A supply category is any grouping the table uses (food and water, medical, fuel and power, tools and general, arms and ammunition, vehicles and parts). Answer two questions for the category, then read the state:

- **Route:** Open (regular deliveries arrive), Disrupted (deliveries are irregular or partial), Cut (nothing arrives).
- **Local supply:** Yes (the market itself makes or holds enough), Partial, or None.

| Route \ Local supply | Yes | Partial | None |
|---|---|---|---|
| Open | Plentiful | Plentiful | Short |
| Disrupted | Short | Short | Scarce |
| Cut | Short | Scarce | Unavailable |

The state changes only when an answer changes because of something that happened in play. It is never rolled and never drifts with the calendar. The state belongs to one market and one category; it is not an era-wide multiplier, so F17A's rule that there is no blanket scarcity multiplier still holds.

## 2. Price

| State | Price factor | Per-item purchase limit per 7-day cycle (per buying group) |
|---|---|---|
| Plentiful | ×1 | none beyond actual stock |
| Short | ×3 | 4 |
| Scarce | ×10 | 1 |
| Unavailable | no sale | none |

Unit price is the catalogue price in cents times the state's factor. Add up the whole transaction at full precision (a bundle is priced as one transaction), then round once at the end to whole cents, halves up. There is no minimum price. The catalogue price is the Core reference price; a quoted price agreed with the seller (F18) replaces it if one exists.

## 3. Selling to a market

A market buys at 75% of the state price, times the item's condition: New 1.00, Good 0.85, Fair 0.65, Poor 0.40, Damaged but Repairable 0.20. Same single rounding. An Unavailable category buys nothing. These carry over the Dead Zone D4 proportions as a proposed default for Signal Lost.

## 4. Availability, access and stock

The item's Signal Lost code (the middle code) and F17A's access steps apply unchanged. The state does not change a code. It only changes price and the per-cycle limit, and Unavailable overrides a C code for that category. Where the catalogue records a stock quantity, it is an additional ceiling. Where it records none, the per-cycle limit in section 2 is the only ceiling for Short and Scarce, and Plentiful has no quantity limit beyond what the story supports. A refused or limited sale is a non-transaction under F17A step 6.

## 5. Restock and the weekly cycle

The cycle is every seven in-game days on the campaign clock (F17). At each cycle the per-item purchase limits reset. Nothing else changes automatically: no random shortages, no price drift, and no refill of stock the GM or play has set. Failed replenishment is a change in the section 1 answers, made when something happens to the route or the local supply.

## 6. GM worksheet

For each market, list the categories that matter in the campaign and fill one row. The result column is read from section 1.

| Market | Category | Route | Local supply | State | Note (event that last changed it) |
|---|---|---|---|---|---|
| | | | | | |

The GM may override a state or a factor for a specific market, as a legitimate override of a standardized default, and tells players when the change is visible to them. The override does not need a worked-out reason, but it should be written in the Note column so it persists.

## Validation cases (all in dollars)

1. A 4,999-cent radio pair: 4,999 cents Plentiful, 14,997 Short, 49,990 Scarce.
2. A bundle priced at 333 and 334 cents in a Short market is 2,001 cents, rounded once.
3. A Cut route with no local supply is Unavailable: no sale in either direction.
4. A Fair item with a 4,999-cent base in a Short market: the market offers 7,311 cents.
5. A fifth unit of one item in a Short market in the same cycle is refused; it can be bought after the next cycle.
