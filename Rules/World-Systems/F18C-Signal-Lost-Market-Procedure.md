# F18C Signal Lost market procedure and GM worksheet

**Status:** Proposed (P). First written 2026-12-07 (D5); amended the same day under the creator's decisions, which fixed the five-state price progression and the market-state reconciliation, rejected universal weekly purchase limits, and approved the 75% merchant rate as an adjustable baseline. Limits, thresholds and the anti-exploit rules below are proposed defaults for playtesting (F36). Reference arithmetic: `tools/integrity/sl_market.py`.

**Scope.** Signal Lost only. Prices, funds, wages and purchases stay in dollars (cents) as in F18. Signal Lost inherits the Core daily reference wage table in nominal dollars (F22G 9a, 2026-12-09); the GM's recorded wage for a position overrides it, and no market state, scarcity or crisis factor changes a wage automatically. Dead Zone's separate economy (D4/D13), its units and its merchant capacities never apply here. Availability codes and access stay in F17D; seller stock and weekly restock timing stay in F17. This procedure supplies what those documents left open: what a market's supply condition costs, how much a buying group may take, and what a market pays when it buys.

**Separate things.** The access code (C, R, Ra, U), the market state (this document) and actual seller stock (F17) are three different facts. A state never changes a code, and a limit never says an item is on the shelf: a buyer can be within every limit and still find nothing to buy.

## 1. Market state (per market and supply category)

A market is one location's seller. A supply category is one of the groupings in section 3. Answer two questions for the category.

- **Route:** Open (regular deliveries), Strained (deliveries slower or partial but dependable), Disrupted (irregular, mostly failing), Cut (nothing arrives).
- **Local supply:** Abundant (the market holds or makes more than it can sell), Adequate, Partial, or None.

| Route \ Local supply | Abundant | Adequate | Partial | None |
|---|---|---|---|---|
| Open | Surplus | Normal | Normal | Limited |
| Strained | Normal | Normal | Limited | Shortage |
| Disrupted | Normal | Limited | Shortage | Critical |
| Cut | Limited | Shortage | Critical | Unavailable |

The six outcomes are surplus (Surplus), normal supply (Normal), emerging shortage (Limited), shortage (Shortage), severe shortage (Critical) and complete unavailability (Unavailable). The table never improves as the route worsens or as local supply falls.

**What changes a state.** A state changes only when an answer changes because of something that happened: a delivery failure, an infrastructure disruption, a change in local supply or recovery after one. Weekly review (F17) does not change a state, create stock or change a price; it only restocks within F17's own rules. A state belongs to one market and one category and is never an era-wide multiplier, so F17D's rule that Signal Lost has no blanket scarcity multiplier still holds.

## 2. Price

| State | Price factor |
|---|---|
| Surplus | ×0.75 |
| Normal | ×1.00 |
| Limited | ×1.25 |
| Shortage | ×1.50 |
| Critical | ×2.00 |
| Unavailable | no ordinary purchase |

Unit price is the catalogue price in cents times the state's factor, or an explicitly quoted price agreed with the seller (F18), which replaces it. Add up the whole transaction at full precision (a bundle is one transaction), then round once at the end to whole cents, halves up. There is no minimum price.

**Exceptional crisis pricing.** The GM may, for a named crisis event, replace a Critical market's factor with ×3 or ×10 for the affected category. These are exceptional options inside the earlier F18 Signal Lost ranges, not market states: no cell of the table produces them. Record the event and the factor in the worksheet and tell the players when the change is visible to them. It ends when the event ends or when the state improves. Unavailable remains no ordinary purchase; scenario provenance can still introduce an item (F17D).

## 3. Purchase and rationing limits by category

A limit is a ceiling on what one buying group may buy from one market in a rolling seven days of campaign time. It never exceeds actual seller stock and never creates it. Quantities are counted in the seller's sale unit as listed (a case, a box, a tank fill); a sale unit is not split below its listed size unless the seller states a smaller one. A **buying group** is the people who share a household, party or organization and are listed on the sale; buying on behalf of someone outside the group needs that person's documented need and the same limit applies to the whole group.

| Category | Surplus and Normal | Limited | Shortage | Critical |
|---|---|---|---|---|
| Essential household consumption (food, drinking water, hygiene) | no limit beyond stock | 14 days of the group's need | 7 days | 3 days |
| Medical supplies | no limit beyond stock | one course or refill per person with a recorded need | the same, with the seller's allocation priority for urgent need | the minimum course for an urgent recorded need |
| Fuel and power | no limit beyond stock | a fill of the buyer's actual tank, store or generator | half a fill | enough to reach the next known supply |
| Durable equipment | no limit beyond stock | the number the group can document using | the same, one of an item per user | one of an item per documented user, urgent need only |
| Vehicles and major assets | by sale | one per group per sale, documented use | the same | the same, and only through an identified seller |
| Institutional and faction allocations (any R or Ra item sold under an allocation) | the allocating body's own quota | the allocating body's own quota | the allocating body's own quota | the allocating body's own quota |

A day of the group's need for food and water is what F20 sets for the group's members. A "documented use" is a recorded purpose in play (a vehicle to be driven, a tool to be used), not a promise. These are the standard defaults; the GM may override a limit for a specific market as a legitimate override of a standardized default and tells players when the change is visible to them.

## 4. Selling to a market

A market buys at **75%** of the current state price, times the item's condition (New 1.00, Good 0.85, Fair 0.65, Poor 0.40, Damaged but Repairable 0.20), with the single rounding in section 2. The 75% is an adjustable baseline. The offer is also bounded by:

- **Actual demand:** a market buys an item only if it would sell that kind of item. The quantity it takes in a rolling seven days is no more than one buying group could buy there under section 3.
- **Available funds:** the market pays only from the money it actually holds. If it cannot cover the offer it pays what it can, offers goods or credit, or declines. Funds are recorded in play; there is no default fund.
- **No reflux:** goods a market sold to a buyer in the last seven days are not bought back by it.
- **Unavailable:** a market in the Unavailable state buys nothing.
- **Anti-resale:** the buyer's offer from a market is always at most the price the same market would charge, so no sale-and-buy-back at one market gains money. A shipment bought elsewhere and sold into a Shortage or Critical market is limited by the demand and funds bounds above, and by the travel time and risk the journey costs (F19).

## 5. GM worksheet

For each market, list the categories that matter in the campaign and fill one row. The state is read from section 1; the limit is read from section 3.

| Market | Category | Route | Local supply | State | Funds held | Note (event that last changed it) |
|---|---|---|---|---|---|---|
| | | | | | | |

An override of a state, factor or limit is written in the Note column so it persists.

## Validation cases (all in dollars)

1. A 4,999-cent radio pair costs 3,749 cents in Surplus, 4,999 Normal, 6,249 Limited, 7,499 Shortage and 9,998 Critical.
2. A bundle priced at 333 and 334 cents in a Shortage market is 1,001 cents, rounded once.
3. A Cut route with no local supply is Unavailable: no ordinary purchase in either direction.
4. A Fair item with a 4,999-cent base in a Limited market: the market offers 3,046 cents.
5. A group of 4 in a Shortage market that uses 2 units of an essential per person per day may buy up to 56 units in seven days, if the seller actually has them.
6. A crisis event can raise a Critical market's factor to ×3: the same radio pair is 14,997 cents. No table cell produces ×3 or ×10.
7. A merchant that holds no funds pays nothing in cash.

## Decision of 2026-12-09 (DR-20)
**Approved:** the five market states with factors x0.75, x1.00, x1.25, x1.50 and x2.00 plus Unavailable, and the 75% merchant buy rate (adjustable baseline). **Provisional, not mandatory:** the category purchase and rationing limits (section 3), the x3 and x10 crisis factors, state-change thresholds, percentages, restrictions and anti-exploit rules; each stays a proposed default for playtesting and the GM may set another within the approved states. Prices, funds and wages stay in dollars. No threshold or percentage was converted into a mandatory rule.

