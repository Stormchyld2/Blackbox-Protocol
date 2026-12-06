# Equipment catalogue — initial list and research ledger

> **Classification (owner ruling 2026-12-06):** authoritative supporting equipment reference for the 145 archetypes, EQ identifiers and availability-code definitions. Not an inventory catalogue; pricing, stock and inventory records live only in `CORE-INVENTORY-CATALOGUE.json` and `data/dead-zone/DEAD-ZONE-CATALOGUE.json`. The rule owner for the availability legend and the per-era access procedure is `Rules/World-Systems/F17A-Availability-Codes-and-Era-Access.md`; the copies below are retained for provenance and are checked for drift by `tests/canonical-integrity-availability.test.mjs`.

**Dice conversion (2026-11-26):** Harm entries use Low/Moderate/High/Extreme profiles, not separate damage dice. Roll D20 for base harm 1–4 (each group of five faces), add profile 0/1/2/3, then success degree and subtract armor. Profile assignments are provisional equipment abstractions, not real-world performance.

Status: **Initial catalogue approved 2026-11-25; all 145 game-reference entries populated using approved representative estimates and retained verified data.** Publication and cross-system validation remain pending.

## Two layers, kept separate
1. **Researched real-world layer** (contemporary price range in USD, weight in pounds and ounces, capacities and relevant specifications). Each value needs a credible source (manufacturer or major retailer listing, government or industry statistics), a research date and, for prices, a range rather than a single figure. Not filled yet.
2. **Fictional gameplay layer** (notes, harm profile, armor, range, required skill, era availability). These are design statistics under DESIGN-NOTES 7.1, not researched facts. Era availability is a gameplay abstraction: Signal Lost and Dead Zone availability and barter values are not researched future prices (7.2, A3).

## Availability codes
C Common, R Restricted (needs a licence, credential, contact or seller), Ra Rare, U Unavailable. Order is Blackbox Protocol era / Signal Lost / Dead Zone. Defaults are per category; overrides are per item. All provisional until playtested.

## Historical research ledger (superseded by estimation policy)
Searched 2026-11-25 with the web search tool for these categories: handheld radios, portable power stations, water filters, first aid kits, tents, inverter generators, used vehicle prices and hand tools. The search returned retailer and review links but **not page text**, so **only the five entries marked with a source and 2026-11-25 date below have been verified; all other masses and prices are still TBR**. Candidate sources found, to be opened and read in the next research pass:
- Radios: REI Midland GMRS pages, manufacturer pages for Midland and Baofeng.
- Power: Honda EU2200i specification page (powerequipment.honda.com); Gear Patrol, OutdoorGearLab and Outdoor Life power station reviews.
- Water: REI and Sixmoon Designs Sawyer Squeeze pages.
- Medical: REI and Backcountry Adventure Medical Kits pages.
- Shelter: REI tent category pages.
- Vehicles: Cox Automotive, Edmunds and Kelley Blue Book used-vehicle reports.
- Tools: Home Depot product pages (hammers, drills).
Rule for the research pass: record URL, retrieval date, observed price range across at least two sellers where practical, and mass from the manufacturer's specification. If a value cannot be sourced, leave TBR.


## Historical verification note
Five entries (inverter generator, squeeze water filter, claw hammer, two-person tent, GMRS radio pair) were read from manufacturer or retailer pages on 2026-11-25. Each rests on **one source**, so the price is a single listing, not yet a researched range. Two REI pages did not match the URLs found earlier (a tent and a radio page redirected to different products), so values are for the products named in the row. Two pages were partly summary-extracted and should be rechecked. Weights are recorded in pounds and ounces; metric source values may be retained in research notes.

## Estimation policy (approved 2026-11-25)
Representative fictional equipment weights, contemporary USD price bands and descriptive specifications may be estimated rather than individually sourced. Estimates are explicitly labelled and are not verified retail observations. This supersedes the earlier mandatory sourcing rule for game-reference values; verified research may be retained separately. Gameplay statistics and availability remain unchanged.

## Items (145 in this first list)

### Communications
Required skill (typical): Communications. Default availability C/R/Ra.

| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
| EQ-001 | GMRS handheld radio pair | short range voice; licence in BP | C/R/Ra | 12 oz | $40–$120 | Game-reference estimate, 2026-11-25; Two handheld units with batteries |
| EQ-002 | Amateur handheld radio | licence in BP; programmable | C/R/Ra | 10 oz | $40–$150 | Game-reference estimate, 2026-11-25; Handheld with battery |
| EQ-003 | HF base radio and antenna | long range; needs power and antenna work | R/R/Ra | 15 lb | $700–$1,800 | Game-reference estimate, 2026-11-25; Base radio, antenna and power supply |
| EQ-004 | CB radio (vehicle) | short range; no licence | C/R/Ra | 2 lb | $60–$150 | Game-reference estimate, 2026-11-25; Vehicle radio unit |
| EQ-005 | Smartphone | needs network; useless without service | C/Ra/U | 7 oz | $150–$900 | Game-reference estimate, 2026-11-25; General-purpose smartphone |
| EQ-006 | Satellite messenger | text only; subscription | R/Ra/U | 3.5 oz | $250–$400 | Game-reference estimate, 2026-11-25; Rechargeable satellite text messenger; service separate |
| EQ-007 | Hand-crank emergency radio | receive only; self-powered | C/C/R | 1 lb 8 oz | $40–$90 | Game-reference estimate, 2026-11-25; Broadcast receiver with crank and rechargeable battery |
| EQ-008 | Antenna and cable kit | improves range of a radio | C/R/Ra | 1 lb | $30–$100 | Game-reference estimate, 2026-11-25; General radio antenna and cable |
| EQ-009 | Signal mirror | line-of-sight signalling | C/C/C | 2 oz | $8–$20 | Game-reference estimate, 2026-11-25; Pocket signalling mirror |
| EQ-010 | Whistle | simple alert | C/C/C | 1 oz | $5–$15 | Game-reference estimate, 2026-11-25; Emergency whistle |
| EQ-011 | Signal flare kit | one-use visible signal | R/R/Ra | 1 lb | $20–$50 | Game-reference estimate, 2026-11-25; Packaged emergency signalling kit |
| EQ-012 | Field intercom set | wired site communications | R/R/Ra | 5 lb | $80–$250 | Game-reference estimate, 2026-11-25; Two-station wired intercom set |

### Power
Required skill (typical): Electronics. Default availability C/R/Ra.

| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
| EQ-013 | Portable power station | battery pack with inverter | C/R/Ra | 13 lb | $250–$600 | Game-reference estimate, 2026-11-25; Portable battery station, approximately 500 Wh |
| EQ-014 | Solar panel 100 W | recharges power station in daylight | C/R/Ra | 9 lb | $100–$250 | Game-reference estimate, 2026-11-25; Foldable 100 W panel |
| EQ-015 | Inverter generator | fuel-powered electricity; noisy | C/R/Ra | 47 lb 6 oz | $500–$1,200 | Game-reference estimate, 2026-11-25; Portable inverter generator, dry weight; price band spans budget/new and used units through higher-tier models, not a verified premium-model price range |
| EQ-016 | Fuel can 20 L | fuel storage; stock tracked in F20 uses | C/R/Ra | 8 lb | $35–$80 | Game-reference estimate, 2026-11-25; Empty five-gallon fuel container |
| EQ-017 | Deep-cycle battery | heavy; needs charger | C/R/Ra | 55 lb | $120–$250 | Game-reference estimate, 2026-11-25; 12 V deep-cycle battery, approximately 100 Ah |
| EQ-018 | Rechargeable battery set (AA) | small devices | C/R/Ra | 4 oz | $10–$25 | Game-reference estimate, 2026-11-25; Four rechargeable AA cells |
| EQ-019 | Hand-crank charger | slow, self-powered | C/C/R | 8 oz | $15–$40 | Game-reference estimate, 2026-11-25; Manual emergency charger |
| EQ-020 | Extension cord and power strip | distribution | C/R/Ra | 5 lb | $30–$70 | Game-reference estimate, 2026-11-25; 50 ft extension cord and power strip |
| EQ-021 | Battery charger (mains) | needs mains or generator | C/R/Ra | 1 lb | $15–$40 | Game-reference estimate, 2026-11-25; Four-slot household battery charger |
| EQ-022 | Wind or micro-hydro kit | small renewable source; needs setup (Construction) | R/R/R | 35 lb | $300–$1,000 | Game-reference estimate, 2026-11-25; Small renewable generation kit; installation materials separate |

### Lighting
Required skill (typical): none. Default availability C/C/R.

| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
| EQ-023 | LED flashlight | needs batteries | C/C/R | 6 oz | $15–$50 | Game-reference estimate, 2026-11-25; Handheld LED light with batteries |
| EQ-024 | Headlamp | hands-free light | C/C/R | 3.2 oz | $15–$35 | Game-reference estimate, 2026-11-25; Headlamp with batteries |
| EQ-025 | Battery lantern | area light | C/C/R | 1 lb | $20–$50 | Game-reference estimate, 2026-11-25; Portable battery lantern |
| EQ-026 | Oil lamp | fuel-burning light | C/C/C | 1 lb 8 oz | $15–$40 | Game-reference estimate, 2026-11-25; Empty household oil lamp |
| EQ-027 | Candles (pack) | simple light, fire risk | C/C/C | 1 lb | $5–$15 | Game-reference estimate, 2026-11-25; Pack of household candles |
| EQ-028 | Chemical light sticks | one-use, safe | C/C/R | 6 oz | $8–$20 | Game-reference estimate, 2026-11-25; Pack of six chemical lights |

### Tools
Required skill (typical): Mechanics. Default availability C/C/R.

| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
| EQ-029 | Claw hammer | Section 4.2: improvised harm Moderate profile if used as weapon | C/C/R | 1 lb 8 oz | $15–$35 | Game-reference estimate, 2026-11-25; General-purpose claw hammer; total weight |
| EQ-030 | Hand saw | — | C/C/R | 1 lb 4 oz | $15–$35 | Game-reference estimate, 2026-11-25; General-purpose hand saw |
| EQ-031 | Hatchet | harm Moderate profile | C/C/R | 2 lb | $20–$60 | Game-reference estimate, 2026-11-25; General camp hatchet |
| EQ-032 | Felling axe | harm High profile, two-handed | C/C/R | 5 lb | $35–$100 | Game-reference estimate, 2026-11-25; Full-size axe |
| EQ-033 | Shovel | — | C/C/R | 4 lb | $20–$50 | Game-reference estimate, 2026-11-25; Full-size shovel |
| EQ-034 | Crowbar | harm Moderate profile | C/C/R | 3 lb | $15–$40 | Game-reference estimate, 2026-11-25; General pry bar |
| EQ-035 | Pliers set | — | C/C/R | 2 lb | $20–$60 | Game-reference estimate, 2026-11-25; Three-piece pliers set |
| EQ-036 | Wrench and socket set | — | C/C/R | 8 lb | $40–$150 | Game-reference estimate, 2026-11-25; General mechanic socket and wrench set |
| EQ-037 | Screwdriver set | — | C/C/R | 2 lb | $15–$50 | Game-reference estimate, 2026-11-25; Assorted screwdrivers |
| EQ-038 | Multimeter | Electronics checks | C/C/R | 12 oz | $20–$100 | Game-reference estimate, 2026-11-25; Digital multimeter |
| EQ-039 | Soldering iron | needs power | C/R/Ra | 8 oz | $15–$50 | Game-reference estimate, 2026-11-25; Electric soldering iron |
| EQ-040 | Cordless drill | needs battery power | C/R/Ra | 4 lb | $80–$200 | Game-reference estimate, 2026-11-25; Drill with battery and charger |
| EQ-041 | Hand drill and bits | no power needed | C/C/R | 3 lb | $30–$80 | Game-reference estimate, 2026-11-25; Manual drill and assorted bits |
| EQ-042 | Chainsaw | harm High profile if misused; needs fuel | C/R/Ra | 12 lb | $150–$350 | Game-reference estimate, 2026-11-25; General chainsaw, dry |
| EQ-043 | Bolt cutters | — | C/C/R | 5 lb | $25–$70 | Game-reference estimate, 2026-11-25; General bolt cutters |
| EQ-044 | Tape measure and level | — | C/C/R | 2 lb | $20–$50 | Game-reference estimate, 2026-11-25; Tape measure and spirit level |
| EQ-045 | Rope 15 m | — | C/C/R | 2 lb | $15–$40 | Game-reference estimate, 2026-11-25; Approximately 50 ft utility rope |
| EQ-046 | Duct tape and zip ties | repair supplies | C/C/R | 1 lb | $10–$25 | Game-reference estimate, 2026-11-25; One tape roll and assorted ties |
| EQ-047 | Tarpaulin | shelter or cover | C/C/R | 3 lb | $15–$40 | Game-reference estimate, 2026-11-25; General utility tarp |
| EQ-048 | Work gloves | — | C/C/R | 5 oz | $10–$30 | Game-reference estimate, 2026-11-25; Pair of work gloves |
| EQ-049 | Machete | harm High profile | C/C/R | 1 lb 8 oz | $20–$50 | Game-reference estimate, 2026-11-25; General brush-clearing tool |
| EQ-050 | Utility knife | harm Moderate profile | C/C/R | 5 oz | $8–$25 | Game-reference estimate, 2026-11-25; Utility knife |
| EQ-051 | Multitool | — | C/C/R | 8 oz | $25–$100 | Game-reference estimate, 2026-11-25; General multitool |
| EQ-052 | Lock pick set | restricted in BP; Streetwise or Mechanics | R/C/C | 4 oz | $20–$60 | Game-reference estimate, 2026-11-25; Compact specialist tool set |
| EQ-053 | Toolbox (full set) | removes improvised-tools penalty for most Mechanics work | C/C/R | 35 lb | $150–$500 | Game-reference estimate, 2026-11-25; Loaded general mechanic toolbox |
| EQ-054 | Welding kit | needs power and fuel; scale 4+ projects | R/R/Ra | 55 lb | $250–$800 | Game-reference estimate, 2026-11-25; Portable welding equipment; consumables separate |

### Medical
Required skill (typical): Medicine. Default availability C/R/Ra.

| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
| EQ-055 | First aid kit | supports routine care; 1 care-use per daily assessment | C/R/Ra | 1 lb 8 oz | $25–$75 | Game-reference estimate, 2026-11-25; General household or field first aid kit |
| EQ-056 | Trauma kit | supports stabilization attempts (one use each) | R/R/Ra | 2 lb | $60–$180 | Game-reference estimate, 2026-11-25; Packaged trauma supplies |
| EQ-057 | Bandage and dressing set | — | C/R/Ra | 8 oz | $10–$30 | Game-reference estimate, 2026-11-25; Assorted dressings |
| EQ-058 | Antiseptic and wound-care set | — | C/R/Ra | 12 oz | $10–$30 | Game-reference estimate, 2026-11-25; Packaged wound-care supplies |
| EQ-059 | Splint set | — | C/R/Ra | 8 oz | $15–$40 | Game-reference estimate, 2026-11-25; Portable splint set |
| EQ-060 | Stethoscope and thermometer | assessment aids | R/R/Ra | 8 oz | $25–$100 | Game-reference estimate, 2026-11-25; Basic assessment instruments |
| EQ-061 | Pulse oximeter | assessment aid; needs battery | C/R/Ra | 2 oz | $20–$50 | Game-reference estimate, 2026-11-25; Battery-powered fingertip instrument |
| EQ-062 | Blood pressure cuff | assessment aid | C/R/Ra | 1 lb | $25–$60 | Game-reference estimate, 2026-11-25; Manual blood pressure instrument |
| EQ-063 | Field surgical kit | qualified use; restricted | R/R/Ra | 2 lb | $100–$300 | Game-reference estimate, 2026-11-25; Specialist medical instrument kit |
| EQ-064 | Common medications (assorted) | supports care; expiry tracked | C/R/Ra | 8 oz | $15–$50 | Game-reference estimate, 2026-11-25; Assorted nonprescription supplies |
| EQ-065 | Hygiene and sanitation kit | sanitation supplies | C/R/Ra | 2 lb | $20–$50 | Game-reference estimate, 2026-11-25; Personal hygiene kit |
| EQ-066 | Water purification tablets | safer water supplies | C/C/R | 1 oz | $10–$20 | Game-reference estimate, 2026-11-25; Packaged water treatment tablets |

### Survival and shelter
Required skill (typical): Survival. Default availability C/C/R.

| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
| EQ-067 | Backpack 40 L | carries load | C/C/R | 3 lb | $60–$180 | Game-reference estimate, 2026-11-25; Approximately 40 L backpack |
| EQ-068 | Tent, two person | shelter | C/C/R | 3 lb 4 oz | $100–$550 | Game-reference estimate, 2026-11-25; Two-person three-season tent, packaged |
| EQ-069 | Sleeping bag | cold weather protection | C/C/R | 3 lb | $50–$180 | Game-reference estimate, 2026-11-25; General three-season sleeping bag |
| EQ-070 | Sleeping pad | — | C/C/R | 1 lb 4 oz | $25–$100 | Game-reference estimate, 2026-11-25; Single-person sleeping pad |
| EQ-071 | Water filter (pump or squeeze) | safe water source; replacement elements are a supply | C/C/R | 8.2 oz complete reference kit; 3 oz filter only | $45.95–$45.99 | 2026-11-25: https://www.sawyer.com/product/squeeze-water-filter-system ; https://www.rei.com/product/103050/sawyer-squeeze-water-filter-system ; 0.1 micron hollow fiber, two pouches and cleaning accessories; squeeze reference variant |
| EQ-072 | Water bottle or bladder | — | C/C/R | 6 oz | $10–$35 | Game-reference estimate, 2026-11-25; Empty one-quart container |
| EQ-073 | Collapsible water jug | storage | C/C/R | 1 lb | $15–$35 | Game-reference estimate, 2026-11-25; Empty collapsible five-gallon jug |
| EQ-074 | Camp stove | needs fuel canisters | C/R/Ra | 12 oz | $25–$80 | Game-reference estimate, 2026-11-25; Portable camp stove without fuel |
| EQ-075 | Fuel canisters | consumable | C/R/Ra | 13 oz | $6–$12 | Game-reference estimate, 2026-11-25; Single full camp fuel canister |
| EQ-076 | Cookset | — | C/C/R | 2 lb | $25–$80 | Game-reference estimate, 2026-11-25; Compact camp cookware |
| EQ-077 | Emergency food rations (pack) | food units per F20 | C/R/Ra | 2 lb | $15–$35 | Game-reference estimate, 2026-11-25; Packaged emergency ration assortment |
| EQ-078 | Canned food (case) | food units; long shelf life | C/R/Ra | 12 lb | $15–$35 | Game-reference estimate, 2026-11-25; Case of twelve standard cans |
| EQ-079 | Compass | Navigation | C/C/R | 2 oz | $15–$50 | Game-reference estimate, 2026-11-25; Baseplate compass |
| EQ-080 | Paper map set (regional) | Navigation | C/C/R | 8 oz | $10–$30 | Game-reference estimate, 2026-11-25; Regional printed map set |
| EQ-081 | Handheld GPS | needs batteries and signal | C/Ra/U | 8 oz | $100–$350 | Game-reference estimate, 2026-11-25; Battery-powered handheld navigation device |
| EQ-082 | Binoculars | Surveillance, Search | C/C/R | 1 lb 8 oz | $50–$200 | Game-reference estimate, 2026-11-25; General outdoor binoculars |
| EQ-083 | Fire starter kit and lighter | — | C/C/R | 4 oz | $10–$25 | Game-reference estimate, 2026-11-25; Packaged fire-starting supplies |
| EQ-084 | Rain jacket | weather protection | C/C/R | 12 oz | $40–$150 | Game-reference estimate, 2026-11-25; Packable rain shell |
| EQ-085 | Hiking boots | — | C/C/R | 3 lb | $80–$200 | Game-reference estimate, 2026-11-25; Pair of hiking boots |
| EQ-086 | Winter coat | cold protection | C/C/R | 3 lb | $80–$250 | Game-reference estimate, 2026-11-25; Insulated winter coat |
| EQ-087 | Wool blanket | — | C/C/R | 4 lb | $40–$100 | Game-reference estimate, 2026-11-25; Full-size wool blanket |
| EQ-088 | Fishing kit | food source; needs time and skill | C/C/C | 1 lb | $20–$60 | Game-reference estimate, 2026-11-25; Compact fishing tackle kit |
| EQ-089 | Seed packet set | Agriculture; seasonal | C/R/R | 4 oz | $10–$30 | Game-reference estimate, 2026-11-25; Assorted vegetable seed packets |

### Protection
Required skill (typical): none. Default availability C/C/R.

| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
| EQ-090 | Heavy work clothing | armor 1 against abrasion and minor impacts | C/C/R | 4 lb | $50–$120 | Game-reference estimate, 2026-11-25; Work shirt and trousers |
| EQ-091 | Hi-visibility vest | — | C/C/R | 4 oz | $8–$25 | Game-reference estimate, 2026-11-25; High visibility work vest |
| EQ-092 | Hard hat | armor 1 against falling debris | C/C/R | 14 oz | $15–$50 | Game-reference estimate, 2026-11-25; Industrial hard hat |
| EQ-093 | Safety glasses | — | C/C/R | 2 oz | $8–$25 | Game-reference estimate, 2026-11-25; Safety eyewear |
| EQ-094 | Respirator | protects against covered airborne hazards; filters are supplies | C/R/Ra | 1 lb | $30–$100 | Game-reference estimate, 2026-11-25; Reusable respirator with filters |
| EQ-095 | Protective vest | armor 2 against the harm types it covers | R/R/Ra | 8 lb | $200–$600 | Game-reference estimate, 2026-11-25; Fictional protective vest |
| EQ-096 | Rigid helmet | armor 1–2 head protection | R/R/Ra | 3 lb | $80–$250 | Game-reference estimate, 2026-11-25; Fictional rigid protective helmet |
| EQ-097 | Protective suit (chemical) | specialist hazard protection | R/R/Ra | 3 lb | $50–$200 | Game-reference estimate, 2026-11-25; Specialist protective garment |

### Weapons (generic categories)
Required skill (typical): Close Combat / Firearms / Archery. Default availability R/C/C.

| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
| EQ-098 | Improvised weapon | harm Low–Moderate profile | C/C/C | 2 lb | $0–$20 | Game-reference estimate, 2026-11-25; Abstract improvised item |
| EQ-099 | Baton or club | harm Moderate profile, engaged | C/C/C | 2 lb | $10–$40 | Game-reference estimate, 2026-11-25; Generic fictional club |
| EQ-100 | Heavy hand weapon | harm High profile, engaged | R/C/C | 5 lb | $30–$100 | Game-reference estimate, 2026-11-25; Generic fictional heavy hand weapon |
| EQ-101 | Bow | harm High profile, near and far at −20 | C/C/C | 3 lb | $100–$300 | Game-reference estimate, 2026-11-25; Generic fictional bow |
| EQ-102 | Crossbow | harm High profile, near and far at −20 | C/C/C | 7 lb | $150–$400 | Game-reference estimate, 2026-11-25; Generic fictional crossbow |
| EQ-103 | Handgun | harm High profile, near; far −20 | R/R/Ra | 2 lb | $300–$700 | Game-reference estimate, 2026-11-25; Fictional generic game category |
| EQ-104 | Long gun (hunting) | harm Extreme profile, near and far | R/R/Ra | 8 lb | $400–$900 | Game-reference estimate, 2026-11-25; Fictional generic game category |
| EQ-105 | Ammunition box | counted as uses (7.3) | R/R/Ra | 1 lb | $15–$50 | Game-reference estimate, 2026-11-25; Abstract game supply unit; no real cartridge specification |
| EQ-106 | Weapon maintenance kit | removes wear penalty | R/R/Ra | 1 lb | $15–$40 | Game-reference estimate, 2026-11-25; Abstract maintenance supply kit |
| EQ-107 | Holster or sling | carrying aid | R/C/C | 8 oz | $20–$60 | Game-reference estimate, 2026-11-25; Generic fictional carrying accessory |

### Vehicles and transport
Required skill (typical): Vehicle Operation. Default availability C/R/Ra.

| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
| EQ-108 | Bicycle | — | C/C/C | 30 lb | $200–$600 | Game-reference estimate, 2026-11-25; General adult bicycle |
| EQ-109 | Electric bicycle | needs charging | C/R/Ra | 55 lb | $700–$2,000 | Game-reference estimate, 2026-11-25; Adult electric bicycle |
| EQ-110 | Motorcycle | — | C/R/Ra | 450 lb | $3,000–$8,000 | Game-reference estimate, 2026-11-25; General used road motorcycle |
| EQ-111 | Passenger car | — | C/R/Ra | 3,200 lb | $6,000–$20,000 | Game-reference estimate, 2026-11-25; Used passenger car, curb weight |
| EQ-112 | Pickup truck | cargo and towing | C/R/Ra | 5,000 lb | $10,000–$30,000 | Game-reference estimate, 2026-11-25; Used pickup, curb weight |
| EQ-113 | Cargo van | — | C/R/Ra | 5,500 lb | $10,000–$30,000 | Game-reference estimate, 2026-11-25; Used cargo van, curb weight |
| EQ-114 | Farm tractor | needs fuel; Agriculture work | C/R/Ra | 3,500 lb | $8,000–$25,000 | Game-reference estimate, 2026-11-25; Used compact farm tractor |
| EQ-115 | All-terrain vehicle | — | C/R/Ra | 650 lb | $3,000–$8,000 | Game-reference estimate, 2026-11-25; General utility ATV |
| EQ-116 | Rowboat or canoe | — | C/C/C | 75 lb | $400–$1,200 | Game-reference estimate, 2026-11-25; Two-person canoe |
| EQ-117 | Utility trailer | — | C/R/R | 750 lb | $1,000–$3,000 | Game-reference estimate, 2026-11-25; Empty utility trailer |
| EQ-118 | Hand cart or wheelbarrow | — | C/C/C | 35 lb | $60–$150 | Game-reference estimate, 2026-11-25; Empty wheelbarrow |
| EQ-119 | Riding horse and tack | animal care required (Animal Husbandry) | R/C/C | 1,100 lb | $1,500–$6,000 | Game-reference estimate, 2026-11-25; Horse and tack combined; animal mass not carried inventory |

### Agriculture and livestock
Required skill (typical): Agriculture. Default availability C/C/C.

| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
| EQ-120 | Hand tool set (garden) | — | C/C/C | 8 lb | $40–$100 | Game-reference estimate, 2026-11-25; Assorted manual garden tools |
| EQ-121 | Irrigation hose and fittings | — | C/C/C | 12 lb | $30–$80 | Game-reference estimate, 2026-11-25; 50 ft hose and fittings |
| EQ-122 | Fencing kit | — | C/C/C | 60 lb | $100–$250 | Game-reference estimate, 2026-11-25; Small fencing supply bundle |
| EQ-123 | Poultry coop kit | — | C/C/C | 100 lb | $200–$500 | Game-reference estimate, 2026-11-25; Small poultry shelter kit |
| EQ-124 | Livestock feed (bag) | food unit for animals | C/C/C | 50 lb | $15–$35 | Game-reference estimate, 2026-11-25; One bag of livestock feed |
| EQ-125 | Beehive kit | Animal Husbandry; seasonal | C/C/C | 35 lb | $100–$250 | Game-reference estimate, 2026-11-25; Empty starter hive equipment |
| EQ-126 | Food dehydrator | needs power or sun | C/R/Ra | 8 lb | $50–$150 | Game-reference estimate, 2026-11-25; Household electric dehydrator |
| EQ-127 | Canning and preserving kit | Food preservation; supplies consumed | C/C/C | 20 lb | $100–$250 | Game-reference estimate, 2026-11-25; Canner and starter jar set |
| EQ-128 | Hand grain mill | — | C/C/C | 12 lb | $70–$200 | Game-reference estimate, 2026-11-25; Manual grain mill |
| EQ-129 | Fertilizer or compost supply | — | C/C/C | 40 lb | $8–$30 | Game-reference estimate, 2026-11-25; Bag of soil amendment |

### Digital and investigation
Required skill (typical): Computing / Search. Default availability C/R/Ra.

| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
| EQ-130 | Laptop | needs power | C/R/Ra | 4 lb | $300–$1,000 | Game-reference estimate, 2026-11-25; General laptop with charger |
| EQ-131 | Tablet | needs power | C/R/Ra | 1 lb 4 oz | $150–$600 | Game-reference estimate, 2026-11-25; General tablet with charger |
| EQ-132 | External storage drive | — | C/R/Ra | 8 oz | $50–$120 | Game-reference estimate, 2026-11-25; Portable external storage drive |
| EQ-133 | Digital camera | evidence capture | C/R/Ra | 1 lb 8 oz | $200–$700 | Game-reference estimate, 2026-11-25; General digital camera with battery |
| EQ-134 | Voice recorder | — | C/R/Ra | 4 oz | $30–$100 | Game-reference estimate, 2026-11-25; Portable digital voice recorder |
| EQ-135 | Evidence collection kit | Forensics procedures | R/R/Ra | 4 lb | $60–$200 | Game-reference estimate, 2026-11-25; Packaged evidence collection supplies |
| EQ-136 | Fingerprint kit | Forensics | R/R/Ra | 2 lb | $50–$150 | Game-reference estimate, 2026-11-25; Fictional forensic supply kit |
| EQ-137 | Magnifier and UV light | Search | C/R/Ra | 8 oz | $20–$60 | Game-reference estimate, 2026-11-25; Hand magnifier and UV inspection light |
| EQ-138 | Notebook and printed forms | — | C/C/C | 1 lb | $5–$20 | Game-reference estimate, 2026-11-25; Notebook and assorted forms |
| EQ-139 | Drone (small) | Surveillance; battery limited | R/Ra/U | 2 lb | $200–$700 | Game-reference estimate, 2026-11-25; Generic small camera drone kit |
| EQ-140 | Printed map and evidence board kit | case management | C/C/C | 5 lb | $25–$80 | Game-reference estimate, 2026-11-25; Portable case organization supplies |

### Trade goods
Required skill (typical): Resource Management. Default availability C/C/C.

| ID | Item | Gameplay notes | Avail. BP/SL/DZ | Weight (lb/oz) | Price range (USD) | Source / date |
|---|---|---|---|---|---|---|
| EQ-141 | Salt or spice supply | trade good | C/C/C | 2 lb | $5–$20 | Game-reference estimate, 2026-11-25; Packaged salt and spices |
| EQ-142 | Tobacco or alcohol (small lot) | trade good | C/C/C | 2 lb | $15–$50 | Game-reference estimate, 2026-11-25; Abstract small trade lot |
| EQ-143 | Spare parts bundle (generic) | repair supplies | C/C/C | 5 lb | $20–$100 | Game-reference estimate, 2026-11-25; Assorted general repair supplies |
| EQ-144 | Medicine bundle (assorted) | trade good | C/R/Ra | 1 lb | $30–$100 | Game-reference estimate, 2026-11-25; Abstract assorted medical trade supplies |
| EQ-145 | Fuel (small lot) | trade good | C/R/Ra | 6 lb 8 oz | $3–$6 | Game-reference estimate, 2026-11-25; One gallon of fuel with lightweight container allowance |


### Ammunition package and reload economy — proposed catalogue extension (2026-11-25)

**Status: PROPOSED FOR PLAYTEST; not approved canon.** Fictional, generic game categories; USD price and mass are **design estimates**, not live retail quotes. Existing EQ-105 remains the approved abstract supply reference (1 lb, $15–$50); do not silently replace its price or mass with the figures below. This extension separates Standard uses, Advanced individual loads, and weapon capacity. Prices are per **package**, not per shot or weapon.

| Proposed ID | Fictional supply category | Advanced package contents | Proposed package mass | Proposed 2026 game price | Standard accounting |
|---|---|---:|---:|---:|---|
| AM-P01 | Sidearm cartridges, common | 50 loads | 1.5 lb | $15–$30 | 1 supply use per encounter; package-to-use equivalence not fixed |
| AM-P02 | Carbine cartridges, common | 20 loads | 0.8 lb | $12–$25 | As above |
| AM-P03 | Hunting rifle cartridges | 20 loads | 1.2 lb | $25–$55 | As above |
| AM-P04 | Heavy hunting cartridges | 20 loads | 1.7 lb | $40–$90 | As above |
| AM-P05 | Shot cartridges | 25 loads | 2.5 lb | $12–$30 | As above |
| AM-P06 | Arrows, standard | 6 reusable projectiles | 0.6 lb | $25–$60 | Track recoverable projectiles separately in Advanced |
| AM-P07 | Crossbow bolts, standard | 6 reusable projectiles | 0.8 lb | $20–$50 | Track recoverable projectiles separately in Advanced |

**Proposed weapon profiles** (not universal rules): generic sidearm magazine 15 loads, prepared reload using movement allowance; generic hunting rifle 5 loads, prepared reload if a ready magazine exists, otherwise loose reload using main action; generic carbine 20 loads, prepared reload using movement allowance; generic shot arm 5 loads, loose reload using main action; bow 1 projectile per attack, draw as part of attack; crossbow 1 bolt, main action to reload. These are fictional game profiles, not performance claims. Specific variants override them in their own equipment entries. A ready magazine does not create ammunition; its contents must be drawn from tracked inventory. Reloading cannot exceed magazine or weapon capacity.

**Standard/Advanced boundary:** Standard spends one abstract ammunition use per firing encounter, regardless of shots. A rapid-fire Press/Suppress option may spend one additional use if that separate rule is approved. Advanced spends the specified individual loads per attack or action; do not convert one abstract Standard use to a universal number of cartridges. Choose one tracking mode for the encounter. If switching modes between sessions, reconcile actual remaining inventory with the GM; no automatic round-trip conversion or duplication. Reusable arrows/bolts are not converted into firearm ammunition uses.

**Price/weight reconciliation:** AM-P01 through AM-P07 are separate optional packages. EQ-105's existing 1 lb/$15–$50 abstract box should not be interpreted as containing all package types, nor should the new packages inherit its mass. Prices exclude scarcity, taxes, delivery, and setting-specific availability changes; Signal Lost/Dead Zone scarcity uses existing economy and availability rules rather than a new fixed multiplier. Fictional naming applies to all equipment.

**Validation scenarios:** One-shot versus many-shot Standard encounter; 15-load sidearm after 16 attacks and a prepared reload; 5-load hunting rifle with/without spare magazine; Press spending 3 Advanced loads; Suppress spending 6 Advanced loads (both provisional); crossbow reload action; projectile recovery; zero inventory; changing modes without inventory duplication. The package values and profiles require playtest and owner approval before promotion into authoritative entries.


### Core firearms expansion — 24 fictional models (proposed, 2026-11-25)

**Status: proposed equipment roster, not approved combat statistics.** All manufacturer/model names below are fictional. AR-15, common cartridge names, and shotgun gauges are descriptive classifications, not manufacturer endorsements. These entries expand the existing generic EQ-103/EQ-104 references; they do not overwrite them. Prices are estimated in-world 2026 USD game values, not verified market quotes. Magazine capacity is **included equipment**, not a claim of universal interchangeability. Availability R=restricted/rare as defined elsewhere; support weapons require scenario/GM access. Specific magazine compatibility and accessory slots will be authored next.

| ID | Fictional model | Family / chambering or type | Included feed / capacity | Est. unloaded weight | Proposed USD price |
|---|---|---|---|---|---|
| FW-001 | Alder V9 | Full-size 9mm striker pistol | Detachable 17-round | 1.6 lb | $450–$700 |
| FW-002 | Alder C9 | Compact 9mm striker pistol | Detachable 12-round | 1.3 lb | $400–$650 |
| FW-003 | Hartwell M38 | .38 Special revolver | 6-round cylinder | 1.8 lb | $400–$700 |
| FW-004 | Hartwell M357 | .357 Magnum revolver | 6-round cylinder | 2.4 lb | $550–$900 |
| FW-005 | Vesper H45 | Heavy .45 ACP semiautomatic pistol | Detachable 8-round | 2.3 lb | $550–$950 |
| FW-006 | Rook AR-15 | AR-15-pattern 5.56mm sporting rifle | Detachable 20-round **included** | 6.8 lb | $650–$1,200 |
| FW-007 | Rook Patrol | 5.56mm patrol carbine | Detachable 30-round | 7.1 lb | $800–$1,400 |
| FW-008 | Northfield P308 | .308 precision semiautomatic rifle | Detachable 10-round | 9.8 lb | $1,300–$2,500 |
| FW-009 | Northfield Trail | .308 bolt-action hunting rifle | Internal 5-round | 7.2 lb | $450–$950 |
| FW-010 | Hartwell Timber | .30-30 lever-action rifle | Tubular 6-round | 7.0 lb | $650–$1,150 |
| FW-011 | Alder Field .22 | .22 LR rimfire rifle | Detachable 10-round | 5.2 lb | $250–$550 |
| FW-012 | Vesper DMR | 6.5 Creedmoor designated marksman rifle | Detachable 10-round | 10.2 lb | $1,400–$2,800 |
| FW-013 | Marshland Twelve | 12-gauge pump shotgun | Tubular 5-round | 7.3 lb | $350–$700 |
| FW-014 | Marshland Sixteen | 16-gauge break-action shotgun | Two chambers | 6.5 lb | $450–$950 |
| FW-015 | Marshland Twenty | 20-gauge semiautomatic shotgun | Tubular 4-round | 6.8 lb | $550–$1,100 |
| FW-016 | Rook Breacher | 12-gauge tactical pump shotgun | Tubular 6-round | 7.8 lb | $650–$1,250 |
| FW-017 | Vesper K9 | Compact 9mm submachine gun | Detachable 20-round | 5.5 lb | $1,600–$3,000 restricted |
| FW-018 | Vesper S9 | Standard 9mm submachine gun | Detachable 30-round | 6.7 lb | $1,900–$3,600 restricted |
| FW-019 | Alder PDW | Compact 5.7×28mm personal-defense weapon | Detachable 20-round | 4.5 lb | $1,800–$3,400 restricted |
| FW-020 | Northfield Summit | .338 Northfield Magnum heavy bolt-action precision rifle | Detachable 5-round | 13.5 lb | $2,500–$5,000 |
| FW-021 | Hartwell Wayfarer | .22 LR single-shot survival rifle | Single chamber | 3.8 lb | $180–$400 |
| FW-022 | Hartwell Ember | .50-caliber black-powder muzzleloader | Single charge | 7.5 lb | $300–$750 |
| FW-023 | Rook SAW | 5.56mm squad automatic support weapon | Belt-fed; 100-load box | 17 lb | $6,000–$12,000 restricted |
| FW-024 | Rook GPMG | 7.62mm general-purpose machine gun | Belt-fed; 100-load box | 24 lb | $9,000–$18,000 restricted |

**Combat numbers (approved by Jason 2026-11-30, playtest required):** harm profile, range-band modifiers, reload cost and rapid-fire tags for FW-001 to FW-024 are now in `Mechanics/Combat-and-Health/F12A-Weapons-Ranges-and-Armor.md` (machine-readable copy `Mechanics/Combat-and-Health/FIREARM-COMBAT-STATS.json`). They are owner-approved and still need playtesting; price, mass and availability remain the values in this table.

**Scope checks:** five handguns, seven rifles/carbines, four shotguns, three SMG/PDWs, three specialized arms, two support weapons = 24. The 20-round included magazine on FW-006 is an explicit owner requirement. A 16-gauge model is included despite its narrower modern market; availability can reflect that. These entries are fictional game models; no firearm performance, harm dice, range modifiers, rapid-fire tags, magazine interchangeability, or reload timing is approved by this roster alone. Automatic support arms and SMGs are not ordinary civilian store inventory; access and legal restrictions are setting/GM-controlled. Prices and masses need balancing against the approved economy and ammunition entries. Bow and crossbow six-packs and reusable projectile durability remain to be reconciled with equipment wear rules.


### Owner approval and accessory research register (2026-11-25)

**Approved by owner:** the **seven rifle/carbine model concepts FW-006–FW-012** from the Core firearms expansion, including the fictional Rook AR-15 AR-15-pattern rifle and its included 20-round magazine. This approval covers the model roster/type and expressly requested included capacity, **not** the provisional USD prices, weights, combat damage, accuracy, reload timing, or magazine interchangeability. Other firearm families remain proposed.

**Accessory taxonomy for catalogue drafting** (real-world descriptive types, fictional product names required; no real commercial manufacturer/model branding). Compatibility must be stated per fictional firearm, not inferred solely from caliber or appearance. Prices/weights/effects remain research required.

| Group | Real-world type / common descriptor | Catalogue considerations |
|---|---|---|
| Magazines | Detachable box magazine, 10-round | Rifle-specific compatibility, empty weight, price, capacity |
| Magazines | Detachable box magazine, 20-round | Rook AR-15 included magazine; optional spare |
| Magazines | Detachable box magazine, 30-round | Compatible variants only; legal/access restrictions by setting |
| Magazines | Detachable pistol magazine, standard/extended | Distinguish pistol pattern, caliber and fit |
| Magazines | Precision-rifle detachable box magazine, 5/10-round | Distinguish .308 vs 6.5 models and pattern |
| Loading | Fixed internal box magazine, tubular magazine, revolver cylinder | Integral to weapon; not a detachable-magazine purchase |
| Loading | Speedloader, speed strip, spare belt box | Specific revolver/support-weapon compatibility |
| Optics | Red-dot reflex sight | Non-magnified aiming optic; mounting interface |
| Optics | Holographic sight | Non-magnified aiming optic; power requirement |
| Optics | Prism optic / ACOG-style fixed-magnification sight | ACOG is a commercial product family name, **not** a generic scope type; use fictional name and 'fixed-magnification prism' descriptor |
| Optics | Low-power variable optic (LPVO) | Variable magnification and mounting interface |
| Optics | Hunting scope | Conventional magnified sporting optic |
| Optics | Precision scope | High-magnification optic, mounting and weight |
| Sights | Iron sights, backup folding sights | Included versus optional; sight compatibility |
| Aiming | Visible laser aiming device | Mounting and power requirements; avoid automatic accuracy bonus |
| Illumination | Weapon-mounted light | Mounting and power requirements |
| Support | Bipod, sling, cheek rest | Carrying or supported-position effects |
| Ergonomics | Stock, grip, handguard | Weapon-specific compatibility and ergonomic effects |
| Maintenance | Cleaning kit, protective case, optic batteries | Consumables and equipment wear interaction |

**Design safeguard:** The real-world term *ACOG* may appear in research discussions for clarity, but the published equipment entry should be a fictional fixed-magnification prism optic. No stacking unrestricted accuracy bonuses from multiple aiming attachments. Do not conflate detachable magazines with clips; a clip, where applicable, is a distinct loading accessory. Accessories do not modify D100 combat mechanics until explicitly approved and tested.


### Modular firearm accessories — complete first-pass catalogue (proposed 2026-11-25)

**Status: proposed, not approved game effects or prices.** All product names are fictional. Real-world accessory categories are retained as descriptors. Prices are **2026 USD game-design estimates** (not live retail quotes), and weights are approximate **empty accessory weights**, excluding ammunition. Accessory compatibility is governed by a **fictional interface/profile tag** rather than manufacturer interchangeability. No real-world mounting or modification instructions. Restricted equipment and regional legal constraints remain subject to the setting/GM. Use existing equipment-wear and D100 resolution; no unconditional additive aim bonuses.

**Compatibility tags:** `AR-pattern` = FW-006/FW-007 only where model explicitly permits; `pistol-V9` = FW-001, `pistol-C9` = FW-002, `pistol-H45` = FW-005; `P308` = FW-008; `DMR` = FW-012; `K9`, `S9`, `PDW` = FW-017/018/019 respectively; `optic-rail` and `front-rail` = present only when stated on weapon entry; `sling-point` = normal long-gun attachment; `revolver-M38/M357` = FW-003/FW-004. No universal cross-fit, even when caliber matches.

| ID | Fictional product | Type / capacity | Compatibility | Weight | Est. USD |
|---|---|---|---|---|---|
| AX-001 | Rook Shortbox | Detachable rifle magazine, 10 rounds | AR-pattern | 0.25 lb | $12–$25 |
| AX-002 | Rook Fieldbox | Detachable rifle magazine, 20 rounds | AR-pattern; included with FW-006 | 0.30 lb | $13–$28 |
| AX-003 | Rook Longbox | Detachable rifle magazine, 30 rounds | AR-pattern | 0.35 lb | $15–$35 |
| AX-004 | Northfield Ten | Detachable precision magazine, 10 rounds | P308 only | 0.45 lb | $35–$75 |
| AX-005 | Vesper D-Ten | Detachable precision magazine, 10 rounds | DMR only | 0.45 lb | $35–$80 |
| AX-006 | Alder V-Seventeen | Detachable pistol magazine, 17 rounds | pistol-V9 only | 0.20 lb | $20–$45 |
| AX-007 | Alder C-Twelve | Detachable pistol magazine, 12 rounds | pistol-C9 only | 0.17 lb | $20–$45 |
| AX-008 | Vesper H-Eight | Detachable pistol magazine, 8 rounds | pistol-H45 only | 0.22 lb | $25–$55 |
| AX-009 | Vesper K-Twenty | Detachable magazine, 20 rounds | K9 only | 0.28 lb | $30–$65 |
| AX-010 | Vesper S-Thirty | Detachable magazine, 30 rounds | S9 only | 0.40 lb | $35–$80 |
| AX-011 | Alder PD-Twenty | Detachable magazine, 20 rounds | PDW only | 0.25 lb | $30–$70 |
| AX-012 | Hartwell QuickSix | Revolver speedloader, 6 rounds | revolver-M38/M357, if cylinder profile matches | 0.10 lb | $10–$25 |
| AX-013 | Hartwell FlexSix | Revolver speed strip, 6 rounds | revolver-M38/M357 | 0.05 lb | $8–$20 |
| AX-014 | Rook Beltcase | Support-weapon ammunition box, 100 loads | FW-023 or FW-024 **with matching feed type** | 1.2 lb empty | $40–$110 empty |
| AX-015 | Northfield Summit Five | Detachable heavy precision magazine, 5 rounds | FW-020 only | 0.5 lb | $50–$110 |
| AX-016 | Alder Rim Ten | Detachable rimfire magazine, 10 rounds | FW-011 only | 0.15 lb | $18–$40 |
| AX-017 | Vesper EmberDot | Nonmagnified red-dot reflex sight | optic-rail | 0.4 lb | $90–$300 |
| AX-018 | Vesper Halo | Holographic-style sight | optic-rail | 0.7 lb | $250–$650 |
| AX-019 | Northfield Prism Four | Fixed 4× prism optic (ACOG-style) | optic-rail | 0.9 lb | $250–$750 |
| AX-020 | Northfield Range Six | 1–6× low-power variable optic (LPVO) | optic-rail | 1.2 lb | $250–$800 |
| AX-021 | Hartwell Hunt Nine | 3–9× hunting scope | compatible scope mounting profile | 0.9 lb | $120–$450 |
| AX-022 | Northfield Summit Glass | 5–25× precision scope | compatible scope mounting profile | 2.0 lb | $500–$1,800 |
| AX-023 | Alder Foldback | Backup folding iron sights, pair | compatible sight mounting profile | 0.25 lb | $40–$120 |
| AX-024 | Hartwell Openpost | Fixed iron sight set | compatible sight mounting profile | 0.20 lb | $25–$85 |
| AX-025 | Rook Straightgrip | Vertical foregrip | front-rail, compatible handguard | 0.25 lb | $15–$55 |
| AX-026 | Rook Anglegrip | Angled foregrip | front-rail, compatible handguard | 0.20 lb | $15–$50 |
| AX-027 | Rook Handstop | Compact hand stop | front-rail, compatible handguard | 0.12 lb | $12–$35 |
| AX-028 | Vesper Beam | Visible laser aiming module | compatible accessory rail | 0.25 lb | $80–$300 |
| AX-029 | Vesper Nightbeam | Low-light aiming module, fictional | compatible accessory rail; restricted | 0.55 lb | $350–$1,200 |
| AX-030 | Alder Lantern | Weapon-mounted white light | compatible accessory rail | 0.35 lb | $60–$220 |
| AX-031 | Alder Combo | Combined light/visible laser | compatible accessory rail | 0.55 lb | $130–$450 |
| AX-032 | Northfield Rest | Folding bipod | compatible support mount | 0.8 lb | $55–$180 |
| AX-033 | Hartwell Carryline | Two-point sling | sling-point | 0.35 lb | $20–$70 |
| AX-034 | Rook Swiftline | Adjustable tactical sling | sling-point | 0.4 lb | $30–$100 |
| AX-035 | Northfield Cheekpad | Adjustable cheek riser | compatible stock profile | 0.25 lb | $25–$90 |
| AX-036 | Rook Fieldstock | Adjustable rifle stock | AR-pattern with supported stock interface | 0.7 lb | $60–$220 |
| AX-037 | Rook Guardrail | Modular handguard | AR-pattern with supported interface | 0.8 lb | $90–$300 |
| AX-038 | Alder Softgrip | Replacement pistol grip | supported rifle/pistol profile only | 0.2 lb | $20–$65 |
| AX-039 | Vesper Quietcase | Protective hard case | length class compatible | 4.5 lb | $65–$230 |
| AX-040 | Hartwell Carepack | Cleaning and maintenance set | weapon-family appropriate | 1.0 lb | $25–$90 |
| AX-041 | Vesper Cellpack | Optic/light batteries, supply pack | matching powered accessory | 0.15 lb | $8–$30 |
| AX-042 | Northfield Glassguard | Optic lens covers/protector | matching optic size | 0.1 lb | $12–$45 |
| AX-043 | Rook Railadapter | Abstract accessory mounting interface | only weapon entries permitting an adapter | 0.2 lb | $15–$65 |
| AX-044 | Hartwell Shellkeeper | Shotgun cartridge carrier | compatible shotgun stock/receiver profile | 0.25 lb empty | $15–$55 |

**Inventory and gameplay constraints:** A purchased detachable magazine is **empty** unless explicitly sold as loaded; filling it transfers loads from ammunition inventory. A 20-round magazine is already included in FW-006's rifle purchase, not charged twice. Fixed/tubular magazines and cylinders are integral to their firearms, not sold as interchangeable boxes. Scopes and nonmagnified sights are alternative primary aiming solutions; backup sights do not stack attack bonuses. Grip, light, sling, bipod and stock benefits should be **conditional fiction/skill-task effects**, not free cumulative +10s. Powered accessories require batteries. Exact mechanical benefits, magazine feed compatibility, mounting interfaces, equipment condition, legality and all prices/weights remain subject to review. This table is not an instruction for assembling or modifying real firearms.


### Marketplace storefront — Blackgate Armory (draft, 2026-11-25)

**Status:** Owner approved creating a gun-store storefront within the shared marketplace alongside Cindrix Market and other merchants. **Blackgate Armory** is the owner-approved fictional storefront name. This is a **game-world retail interface**, not a real merchant or a firearms purchasing service. Existing equipment catalogue entries remain the source of truth for stock, price bands, mass, compatibility and era availability; no duplicate item statistics. Real-world sale and ownership rules are not modeled as instructions.

**Storefront placement:** Marketplace → Blackgate Armory. The marketplace index should show the storefront alongside Cindrix Market, not as a replacement. Suggested category navigation:

| Aisle | Inventory source | Shopper-facing filters |
|---|---|---|
| Firearms: handguns | FW-001–FW-005 (proposed) | type, chambering, price, availability |
| Firearms: rifles & carbines | FW-006–FW-012 (model concepts approved) | chambering, capacity, price, availability |
| Firearms: shotguns | FW-013–FW-016 (proposed) | gauge, action, capacity |
| Firearms: specialty & support | FW-017–FW-024 (proposed, restricted where applicable) | category, authorization/access, era |
| Magazines & loading | AX-001–AX-016, AX-044 (proposed) | compatible weapon, capacity, empty/loaded |
| Sights & optics | AX-017–AX-024, AX-042 (proposed) | optic type, mounting profile, power |
| Grips, stocks & support | AX-025–AX-027, AX-032–AX-038, AX-043 (proposed) | weapon fit, role, weight |
| Lights & aiming | AX-028–AX-031, AX-041 (proposed) | accessory fit, battery requirements |
| Ammunition & projectiles | EQ-105 and AM-P01–AM-P07 (packages proposed) | ammunition family, package quantity, Standard/Advanced |
| Care & transport | EQ-106–EQ-107, AX-039–AX-040 (proposed) | maintenance, carrying, case size |

**Store item card fields:** fictional product name, catalogue ID, family/chambering or gauge, proposed/approved status, price range in USD, unloaded weight, capacity (if relevant), included accessories, compatible items, availability BP/SL/DZ, and current stock state determined by scenario. Display an explicit **'draft statistics'** label for unapproved entries. Do not show invented quantities or an 'in stock' claim without a GM-defined inventory. Purchase cart should deduct in-game currency and update character inventory only when the game economy and character sheet integration exist; until then it is a **catalogue browsing design**, not an implemented shop.

**Era handling:** Core/BP: conventional licensed/commercial storefront as appropriate to the setting; Signal Lost: irregular hours, stock shortages and variable access; Dead Zone: repurposed armory/trading post, barter and salvage. Use the approved economy/availability systems for price and supply changes; do not invent scarcity multipliers or real-world purchasing instructions. Restricted support weapons and automatic firearms are not normal civilian retail inventory; hide, mark restricted or route to scenario-specific contacts as the GM determines.

**Default included items:** FW-006 Rook AR-15 includes one AX-002 20-round detachable magazine (empty unless the specific bundle states otherwise); do not charge twice. All other weapon bundles and included magazines must be explicit in their equipment entries. A purchased empty magazine adds capacity but no ammunition. Storefront compatibility warnings should block an incompatible magazine/accessory from being represented as fitting the selected weapon.

**Editorial backlog:** Confirm store name and marketplace index placement against any existing Cindrix Market architecture; reconcile cross-branch marketplace docs before implementation; decide stock generation, currency/barter checkout, permits/access abstraction, storekeeper NPC, repair/consignment and restock clocks using existing game rules. Do not invent a live storefront or claim UI implementation from this design note.


### Blackgate Armory — economy and access balancing pass (2026-11-25)

**Editorial status:** provisional prices/weights in FW-001–FW-024 and AX-001–AX-044 have been checked for internal relationships, not independently verified against contemporary retailer listings. Keep all displayed price ranges as *game estimates* pending research; do not represent them as current market quotes. **Owner instruction:** proceed with balancing and era-access rules without requesting further individual approvals. This authoring pass does not imply owner approval of individual numerical combat effects.

**Consistency checks and corrections:**

1. The AR20 bundle includes one empty 20-round AX-002 magazine; a spare is separately priced. FW-007's 30-round magazine is included in its bundle. FW-008, FW-011 and FW-012 include one matching detachable magazine; their listed capacities are not separate add-on purchases.
2. The 16-gauge break-action is two chambers, not a detachable two-round magazine. Shotguns with tubular magazines, the lever-action rifle and revolvers use integral feed systems. Belt boxes are *empty containers* unless sold with linked ammunition; 100-load capacity is not an included 100-load supply.
3. AX-014 currently conflates two different belt-fed support-weapon feed types. Treat it as a **container family**, with separate 5.56mm and 7.62mm variants that are not cross-compatible. The $40–$110 range is for the empty container, not a loaded ammunition belt.
4. AX-012 speedloader fit must be checked against the **specific cylinder profile** of FW-003 or FW-004; shared six-round capacity does not establish compatibility. Different chambering does not automatically imply the same cartridge or loader fit.
5. Scope, optic and mounting tags require a positive compatibility statement on each weapon entry. No assumption that every rifle supports every sight, bipod, handguard or stock. Pistol and long-gun accessory interfaces remain distinct.
6. **Mass accounting:** unloaded weapon mass excludes ammunition and detachable accessory mass unless explicitly stated. For carried load, add the weight of spare magazines, accessories and ammunition once; do not add the included empty magazine twice if already counted in weapon mass. Existing weapon weights are estimates and must specify inclusion convention before final layout.
7. **Price tiers:** common rifle/shotgun base models should generally cost less than premium precision rifles; fixed iron sights and simple grips less than powered optics; precision optics more than basic red dots; support weapons are scenario equipment rather than civilian catalogue retail. These are consistency heuristics, not a new pricing formula.

**Three-era availability interpretation (no invented scarcity multipliers):**

| Era | Storefront identity | Ordinary firearms/accessories | Restricted automatic/support weapons | Pricing/stock resolution |
|---|---|---|---|---|
| Blackbox Protocol (2026 Core) | Blackgate Armory commercial storefront | Use each item’s existing availability and setting access requirements | Not routine retail; only explicitly authorized scenario access | Catalogue USD ranges, GM-defined stock and existing economy rules |
| Signal Lost | Intermittent Blackgate branch, surviving dealer or cache | Existing availability adjusted by disrupted supply, transport and power | Scenario-controlled, often inaccessible | Existing scarcity/barter/economy rules; no flat percentage markup |
| Dead Zone | Former Blackgate site, armory cache or successor trading post | Salvage, repair, trade and condition matter; no assumption of factory supply | Rare controlled assets, not normal shop shelves | Existing barter, salvage, wear and availability systems |

**Gameplay-facing access procedure:** (a) Determine era and settlement/store state; (b) check item's existing era availability; (c) check fictionally required access or restriction status; (d) check actual GM-established stock, condition and compatible ammunition; (e) resolve purchase/trade using existing economy rules; (f) transfer item and included accessories to character inventory without double-counting. If no GM stock record exists, mark **availability unconfirmed**, never fabricate stock quantities. A restricted listing is a reference entry, not an automatic purchase option. Do not turn this game abstraction into advice for obtaining regulated real-world weapons.

**Next data dependencies:** The weapon catalogue needs individual chambering/ammunition compatibility for all 24 models, per-weapon accessory mounting tags, unambiguous included-magazine weights, and wear/durability values for six-packs of arrows and bolts. Before assigning new mechanical bonuses, reconcile the existing equipment wear and D100 combat rules and test balance. The draft prices can be revised only after source-backed research or explicit economy calibration.


### Core ammunition compatibility and accessory fit matrix (draft 2026-11-25)

**Scope:** Editorial compatibility and inventory rules, not physical installation instructions. This matrix supersedes any inference that broad AM-P ammunition package families are universally interchangeable. Game calibers/chamberings are explicit; only the listed fictional weapon profile accepts each listed magazine. No new attack or damage bonuses are introduced.

| Firearm | Chambering / feed | Magazine or loader profile | Included feed / caveat |
|---|---|---|---|
| FW-001 Alder V9 | 9×19mm, detachable | AX-006 | One 17-round magazine |
| FW-002 Alder C9 | 9×19mm, detachable | AX-007 | One 12-round magazine; not automatically AX-006-compatible |
| FW-003 Hartwell M38 | .38 Special, six-round cylinder | AX-012 or AX-013 only if M38 fit confirmed | Cylinder integral |
| FW-004 Hartwell M357 | .357 Magnum, six-round cylinder | AX-012 or AX-013 only if M357 fit confirmed | Cylinder integral; .38 Special use requires explicit weapon entry ruling |
| FW-005 Vesper H45 | .45 ACP, detachable | AX-008 | One 8-round magazine |
| FW-006 Rook AR-15 | 5.56×45mm, detachable | AX-001/002/003 | One AX-002 20-round magazine included |
| FW-007 Rook Patrol | 5.56×45mm, detachable | AX-001/002/003 | One AX-003 30-round magazine included |
| FW-008 Northfield P308 | .308 Winchester, detachable | AX-004 | One 10-round magazine included |
| FW-009 Northfield Trail | .308 Winchester, internal box | None detachable | Five-round integral feed |
| FW-010 Hartwell Timber | .30-30 Winchester, tubular | None detachable | Six-round integral feed |
| FW-011 Alder Field .22 | .22 LR, detachable | AX-016 | One 10-round magazine included |
| FW-012 Vesper DMR | 6.5 Creedmoor, detachable | AX-005 | One 10-round magazine included |
| FW-013 Marshland Twelve | 12 gauge, tubular | AX-044 carrier only (not a magazine) | Five-round integral feed |
| FW-014 Marshland Sixteen | 16 gauge, break action | None | Two chambers |
| FW-015 Marshland Twenty | 20 gauge, tubular | AX-044 carrier only if fitted | Four-round integral feed |
| FW-016 Rook Breacher | 12 gauge, tubular | AX-044 carrier only if fitted | Six-round integral feed |
| FW-017 Vesper K9 | 9×19mm, detachable | AX-009 | One 20-round magazine included in provisional bundle |
| FW-018 Vesper S9 | 9×19mm, detachable | AX-010 | One 30-round magazine included in provisional bundle |
| FW-019 Alder PDW | 5.7×28mm, detachable | AX-011 | One 20-round magazine included in provisional bundle |
| FW-020 Northfield Summit | .338 Northfield Magnum fictional precision cartridge | AX-015 | One 5-round magazine; AM-C14 .338 Northfield Magnum only |
| FW-021 Hartwell Wayfarer | .22 LR, single shot | None | Single chamber |
| FW-022 Hartwell Ember | .50-caliber black powder, muzzleloader | None | Single charge; not .50 BMG ammunition |
| FW-023 Rook SAW | 5.56×45mm linked ammunition | AX-014 **5.56 variant** | 100-load belt box is a container; loads tracked separately |
| FW-024 Rook GPMG | 7.62×51mm linked ammunition | AX-014 **7.62 variant** | 100-load belt box is a container; loads tracked separately |

**Ammunition inventory families to split into distinct SKUs before publication:** 9×19mm, .38 Special, .357 Magnum, .45 ACP, 5.56×45mm, .308 Winchester/7.62×51mm (distinct commercial/military specifications; do not assume automatic interchangeability), .30-30 Winchester, .22 LR, 6.5 Creedmoor, 12/16/20 gauge shells, 5.7×28mm, specified .338-class precision load, .50-caliber black-powder components, and separate linked 5.56/7.62 loads. Existing AM-P01–AM-P05 are **package archetypes**, not literal universal ammo types. Do not imply 1 Standard ammo use = any fixed number of Advanced rounds. Ammo prices and weights require per-SKU review. AM-P06/07 are six-packs of reusable projectiles, not firearm cartridges.

**Mounting/fit editorial matrix:**

| Weapon family | Sights/optics | Foregrips/handstops | Lights/lasers | Bipod | Stock/handguard | Sling |
|---|---|---|---|---|---|---|
| FW-006/007 Rook AR-pattern | AX-017–024 where compatible interface exists | AX-025–027 where front interface exists | AX-028–031 with matching interface | AX-032 with supported mount | AX-036/037 only for matching model; AX-038 where supported | AX-033/034 with sling points |
| FW-008/012/020 precision rifles | Magnified optics with model-specific mounts; backup sights only if supported | Not assumed | Only if supported | AX-032 where support mount exists | AX-035 where stock fits; no default Rook stock fit | AX-033/034 where points exist |
| FW-009/010/011/021 sporting/survival rifles | Hunting optics or irons only when model supports them | Not assumed | Not assumed | Optional only if model has mount | Model-specific | AX-033 where points exist |
| FW-013–016 shotguns | Sight options depend on specific receiver profile | Only if specifically supported | Only if specifically supported | Not assumed | Model-specific | AX-033/034 where points exist |
| FW-001–005 handguns/revolvers | Sights or optics only on explicitly supported models | Not applicable | Only if accessory interface exists | Not applicable | Not applicable | Not applicable |
| FW-017–019 compact automatics | Compatible compact sights | Only if supported | Only if supported | Not assumed | Model-specific | Sling where supported |
| FW-023/024 support weapons | Only explicitly supported sights | Not assumed | Only if supported | Integrated/support-specific, not generic AX-032 by default | Model-specific | Model-specific |

**Unconfirmed fit publication guardrail:** A missing, provisional or unverified weapon/accessory pairing must be displayed as **fit unconfirmed** in every player-facing equipment list, storefront, character inventory import and future manual. Do not advertise, auto-equip or resolve it as guaranteed compatible until the specific fictional weapon profile and interface have been positively validated. This is a documentation and data-status rule, not a new equipment bonus or real-world fitting instruction.

**Compatibility validation:** For every accessory purchase, require both a weapon-specific compatible-profile tag and an available mounting/interface tag; the presence of a rail alone is not universal fit. Optics are mutually exclusive as the active primary sight; backup sights offer fallback, not a cumulative D100 bonus. Foregrips, angled grips, lasers, lights, bipods, and slings confer **no automatic attack modifier** until the combat rules specify a circumstance, cost, and trade-off. Powered accessories consume their own battery inventory. Any previously implied universal fit is superseded by this matrix.

**Projectile wear dependency:** EQ-101 bow uses AM-P06 six-arrow packs and EQ-102 crossbow uses AM-P07 six-bolt packs; individual arrows/bolts are recoverable subject to the existing equipment condition/wear resolution. Each fired projectile is tracked separately in Advanced mode; Standard mode follows the already-established abstract ammunition procedure without converting an ammo use to six projectiles. Do **not** invent a new durability threshold or fixed breakage chance before reconciling the canonical wear section. Missing or destroyed projectiles are removed from the recoverable six-pack inventory.


### Caliber-specific ammunition packages and reusable projectile condition (2026-11-25)

**Balance status:** Draft Core 2026 USD **game economy estimates**, not verified real-world retail quotes. Package mass includes typical packaging and is rounded for character inventory. All ammunition names below are generic caliber descriptors, not fictional manufacturer brands. Fictional storefront labels may be added later. These entries replace generic AM-P01–AM-P05 for item-level transactions; retain AM-P01–AM-P05 only as historical package archetypes. Prices/weights should be rechecked during economy playtesting. No universal Standard-to-Advanced ammunition conversion.

| SKU | Ammunition | Pack (Advanced loads) | Approx. packaged weight | Proposed USD | Weapons / notes |
|---|---|---:|---:|---:|---|
| AM-C01 | 9×19mm | 50 | 1.7 lb | $14–$28 | FW-001/002/017/018 |
| AM-C02 | .38 Special | 50 | 2.0 lb | $23–$43 | FW-003 |
| AM-C03 | .357 Magnum | 50 | 2.4 lb | $28–$55 | FW-004 |
| AM-C04 | .45 ACP | 50 | 2.5 lb | $24–$48 | FW-005 |
| AM-C05 | 5.56×45mm | 20 | 0.7 lb | $10–$19 | FW-006/007; FW-023 uses separately supplied compatible linked ammunition |
| AM-C06 | .308 Winchester | 20 | 1.3 lb | $19–$39 | FW-008/009; no automatic 7.62×51 compatibility |
| AM-C07 | .30-30 Winchester | 20 | 1.2 lb | $20–$42 | FW-010 |
| AM-C08 | .22 LR | 50 | 0.5 lb | $5–$13 | FW-011/021 |
| AM-C09 | 6.5 Creedmoor | 20 | 1.3 lb | $24–$52 | FW-012 |
| AM-C10 | 12-gauge shells | 25 | 2.6 lb | $12–$32 | FW-013/016; shell type is scenario-specific |
| AM-C11 | 16-gauge shells | 25 | 2.4 lb | $17–$38 | FW-014 |
| AM-C12 | 20-gauge shells | 25 | 2.1 lb | $12–$30 | FW-015 |
| AM-C13 | 5.7×28mm | 50 | 1.2 lb | $32–$65 | FW-019 |
| AM-C14 | .338 Northfield Magnum | 20 | 2.2 lb | $85–$170 | FW-020 only; fictional cartridge inspired by .338 Lapua Magnum, no assumed real-world interchange |
| AM-C15 | .50-caliber black-powder muzzleloader charges/projectiles | 20 shot-equivalent supply units | 2.0 lb | $20–$55 | FW-022; game supply abstraction, not a real loading recipe |
| AM-C16 | 5.56mm linked ammunition | 100 | 3.3 lb | $55–$115 | FW-023 only, matching fictional feed |
| AM-C17 | 7.62×51mm linked ammunition | 100 | 6.3 lb | $100–$220 | FW-024 only, matching fictional feed |

**Inventory arithmetic:** An Advanced pack contains the stated individual game loads. Purchasing a magazine never adds those loads. Transferring loads from a pack into a magazine changes their location, not the character's total ammunition. For belt-fed weapons, the linked-ammunition pack and empty AX-014 beltcase are separate line items unless a bundle explicitly combines them. Standard ammunition uses remain abstract encounter resources under the existing Standard procedure; these physical package quantities **do not** define a conversion rate. Different 12-gauge shell types, if modeled later, require separate ammunition variants and compatibility.

**AM-P06 arrows / AM-P07 bolts: condition and recovery resolution**

- **Pack contents:** Six distinct reusable arrows (AM-P06) or six distinct reusable bolts (AM-P07). Record `quantity: 6` and each projectile's `condition` only in Advanced/Simulation tracking; Standard may use a single six-pack supply record.
- **On firing:** Move the projectile from `carried` to `in field`; it is not automatically destroyed or automatically recovered. A hit/miss alone does not mandate breakage.
- **On recovery:** The GM determines whether retrieval is possible based on the scene. If recovered, apply the **existing equipment condition/wear procedure** where a meaningful impact or hazard warrants it. Usable recovered projectiles return to inventory; unusable ones are marked damaged pending repair or discarded, as the canonical equipment rules allow.
- **Standard:** Resolve ammunition use by the existing abstract Standard rules; the six-pack is the shopping and inventory unit, **not** a rule that six shots equal one Standard use. Do not require six separate condition checks in Standard.
- **Advanced:** Track `carried / in field / recovered / damaged / lost` and condition per projectile. No additional automatic damage roll, flat recovery percentage, new durability hit points or breakage-on-every-shot rule.
- **Simulation:** May add component/material repair accounting **only if** a canonical procedure is published. Do not improvise a projectile-specific crafting formula.

**Canonical-rule gap:** Design notes F17 establish Advanced durability/maintenance tracking but do **not** specify a numerical universal wear threshold, per-impact breakage chance, or fixed repair DC. Therefore **no numeric projectile durability value is canonically supportable yet**. This is an intentional nonnumeric completion of the recovery/condition integration; the future Equipment Manual must define a shared wear resolution before a numeric arrow/bolt threshold can be assigned. Avoid falsely labeling invented numbers approved.


### Blackgate Armory — knives and edged tools (first-pass Core catalogue, 2026-11-25)

**Existing inventory retained:** EQ-049 Machete (High profile harm, 1 lb 8 oz, $20–$50) and EQ-050 Utility knife (Moderate profile harm, 5 oz, $8–$25) already exist. Do not duplicate their IDs or treat these proposals as overriding their approved/working harm values. Blackgate Armory adds a dedicated **Knives & Edged Tools** aisle; mundane outdoor and kitchen variants may also appear in other merchants. **All new model names are fictional.** Weights/prices are game-design estimates, not live retailer quotations. **Knife harm ratings are approved** in the Close Combat balance profile below (2026-11-25): ordinary knives Moderate profile, heavy chopping/clearing blades High profile.

| ID | Fictional item | Type / role | Approx. weight | Proposed USD | Era availability BP/SL/DZ |
|---|---|---|---|---|---|
| KN-001 | Hartwell Trailpoint | Fixed-blade hunting knife; field dressing and camp use | 8 oz | $35–$110 | C/R/R |
| KN-002 | Hartwell Skinner | Curved hunting/skinning knife; game processing | 6 oz | $25–$95 | C/R/R |
| KN-003 | Alder Ridgefold | Folding outdoor knife; general utility | 4 oz | $25–$85 | C/R/R |
| KN-004 | Alder Lockfold | Locking folding knife; everyday utility | 5 oz | $30–$105 | C/R/R |
| KN-005 | Rook Sentinel | Fixed-blade tactical field knife; rugged multipurpose tool | 11 oz | $70–$210 | C/R/Ra |
| KN-006 | Rook Covert | Compact tactical fixed blade; specialized field gear | 5 oz | $45–$145 | R/R/Ra |
| KN-007 | Northfield Bushcraft | Robust camp/bushcraft knife; carving and shelter tasks | 10 oz | $50–$165 | C/R/R |
| KN-008 | Northfield Campcleaver | Heavy camp knife; vegetation and light chopping | 1 lb 2 oz | $45–$145 | C/R/R |
| KN-009 | Marshland Fillet | Flexible fishing/fillet knife; food preparation | 4 oz | $18–$70 | C/R/R |
| KN-010 | Marshland Rescue | Blunt-tip rescue knife with strap-cutting utility | 5 oz | $25–$105 | C/R/R |
| KN-011 | Vesper Rescuefold | Folding rescue knife with glass-breaking tool | 6 oz | $30–$115 | C/R/R |
| KN-012 | Hartwell Boning | Food-processing boning knife | 5 oz | $18–$80 | C/R/R |
| KN-013 | Hartwell Chef | General kitchen chef knife; food preparation | 8 oz | $30–$150 | C/R/R |
| KN-014 | Alder Pockettool | Small slipjoint pocketknife; light everyday tasks | 3 oz | $12–$55 | C/R/R |
| KN-015 | Rook Fieldbayonet | Bayonet-style field knife; compatible mounting is model-specific | 13 oz | $65–$190 | R/R/Ra |
| KN-016 | Northfield Brushblade | Long brush-clearing blade; distinct from EQ-049 only if scenario warrants | 1 lb 12 oz | $35–$120 | C/R/R |

**Category presentation:** Hunting & Processing; Folding & Everyday; Tactical & Field; Bushcraft & Camp; Rescue; Kitchen & Food; Brush-Clearing. All knife entries are tools first; Close Combat harm, reach, concealability, armor interaction, handling and any skill-specific bonuses must be reconciled with the established D100 rules before publication. No universal tactical-knife damage advantage. A kitchen knife may be effective for food work without becoming a superior combat weapon. Where EQ-049/EQ-050 suffice, use those generic items instead of forcing a named-model purchase. Tool wear/repair uses the same equipment condition system as other durable goods. Availability abbreviations follow existing catalogue conventions and require cross-era review.


### Knives & edged tools — Close Combat balance profile (2026-11-25)

**Status: OWNER APPROVED 2026-11-25, following cross-check against the existing EQ-050 Moderate profile utility knife, EQ-049 High profile machete, EQ-099 Moderate profile club, and EQ-100 High profile heavy hand weapon benchmarks.** This approves the listed knife base-harm tiers and existing Close Combat resolution; it does not approve new special mechanics. This pass uses the catalogue's existing Moderate profile utility knife, High profile machete, Moderate profile club and High profile heavy hand weapon benchmarks. All knife attacks use **Close Combat with the existing D100 roll-under resolution**. D20 base harm and the assigned profile determine harm; use established armor, critical, defense and wound procedures. No additional proficiency bonus, reach bonus, free attack, bleeding status, automatic armor penetration or stacking tool bonus is introduced. Weapon quality/price does not increase harm.

| ID | Item | Proposed base harm | Handling / tactical limitation | Distinct noncombat use |
|---|---|---|---|---|
| EQ-050 | Utility knife (existing) | **Moderate profile retained** | Engaged; short blade | General cutting |
| EQ-049 | Machete (existing) | **High profile retained** | Engaged; cumbersome in tight spaces, as fiction warrants | Brush clearing |
| KN-001 | Hartwell Trailpoint | Moderate profile | Engaged, one-handed | Field dressing, camp chores |
| KN-002 | Hartwell Skinner | Moderate profile | Engaged, one-handed | Skinning and game processing |
| KN-003 | Alder Ridgefold | Moderate profile | Engaged, one-handed | Folding outdoor utility |
| KN-004 | Alder Lockfold | Moderate profile | Engaged, one-handed | Locking folding utility |
| KN-005 | Rook Sentinel | Moderate profile | Engaged, one-handed | Rugged field work; **no tactical damage bonus** |
| KN-006 | Rook Covert | Moderate profile | Engaged, one-handed | Compact carrying profile; **no stealth bonus** |
| KN-007 | Northfield Bushcraft | Moderate profile | Engaged, one-handed | Carving and shelter tasks |
| KN-008 | Northfield Campcleaver | High profile | Engaged; larger/heavier than ordinary knife | Light chopping and camp work |
| KN-009 | Marshland Fillet | Moderate profile | Engaged; flexible tool not suited to heavy prying | Fish processing |
| KN-010 | Marshland Rescue | Moderate profile | Engaged; blunt tip is not a combat upgrade | Strap cutting and rescue |
| KN-011 | Vesper Rescuefold | Moderate profile | Engaged, one-handed | Rescue utility, glass-breaking tool |
| KN-012 | Hartwell Boning | Moderate profile | Engaged; food-processing implement | Boning meat |
| KN-013 | Hartwell Chef | Moderate profile | Engaged; kitchen tool, not superior weapon | Food preparation |
| KN-014 | Alder Pockettool | Moderate profile | Engaged; small/light, not an automatic concealment advantage | Small everyday cutting |
| KN-015 | Rook Fieldbayonet | Moderate profile used as knife | Engaged; any mounted-bayonet treatment requires separate canonical rule | Field knife; model-specific fit |
| KN-016 | Northfield Brushblade | High profile | Engaged; bulky long blade | Brush clearing |

**Balance audit:** 15 of the 18 entries (EQ-050 plus 14 new KN models) are Moderate profile; 3 (EQ-049, KN-008, KN-016) are High profile. Moderate profile averages **3.5** raw harm and High profile averages **4.5**, a difference of **1** point per hit before existing defenses. Tactical, hunting, kitchen and rescue knives therefore remain on the same combat tier as the already-listed utility knife; only clearly heavier chopping/clearing tools match the machete tier. All remain engaged-range tools; none inherits the ranged or firearm rules. Prices represent materials, features and utility, not combat power. No new weapon grants a flat skill modifier. Conditional advantages in skinning, food preparation or rescue require a relevant existing skill check and GM-assessed task suitability, not a free numerical bonus.

**Equipment wear:** Apply the existing shared condition and maintenance rules when a knife suffers a meaningful damaging event. No invented numeric durability pool or breakage-on-use chance. Advanced mode tracks condition; Standard uses ordinary equipment availability/usability. Do not conflate blade sharpness with permanent structural destruction. Availability and legal access follow the existing three-era catalogue rather than imposing blanket knife restrictions.

**Playtest acceptance checks:** Compare ordinary knife versus club (both Moderate profile), machete versus heavy hand weapon (both High profile), tactical versus hunting knife (both Moderate profile), and knife versus firearm under existing engaged-range and defense rules. Verify no double-counting of skill bonuses, no arbitrary High profile upgrade for premium pricing, and that food/rescue utility remains meaningful. The owner approved the matched base-harm ratings on 2026-11-25. The item table above is the authoritative knife-specific harm mapping until its harm column is integrated into the main equipment layout; special combat mechanics remain out of scope.


**Approval validation record (2026-11-25):** 18 unique IDs checked (EQ-049, EQ-050, KN-001–KN-016). Moderate profile = 15 (EQ-050 and 14 KN entries); High profile = 3 (EQ-049, KN-008, KN-016). Existing catalogue benchmark values match: utility knife Moderate profile, machete High profile, baton/club Moderate profile, heavy hand weapon High profile. No conflict in the damage dice or Close Combat skill assignment identified. Owner approval applies to these values. Further combat simulation and other damage interactions were **not** performed by this verification.


### Recoverable projectile durability — integrated rules draft (2026-11-25)

**Status: complete playable proposal, pending owner approval.** This resolves the prior numerical gap using the existing F17 distinction between Standard, Advanced and Simulation. The core D100 skill check remains the attack resolution; **no extra attack roll** and no mandatory independent R04 D20 circumstance roll. The condition scale below is a **proposed shared equipment-wear vocabulary**, not previously approved canon; its use for arrows and bolts is playtest-ready. Keep the equipment-condition rule consistent when later adopted for other tools.

**Projectile inventory:** EQ-101 bow uses AM-P06 arrows, six per purchased pack; EQ-102 crossbow uses AM-P07 bolts, six per purchased pack. Each projectile has a location and condition. The initial six are **serviceable**. There is no 'six shots per ammo use' conversion: Standard ammunition abstraction remains independent of the Advanced physical count.

**Proposed condition tiers (Advanced/Simulation):**

| Tier | State | Can be fired? | Handling |
|---|---|---|---|
| 0 | Serviceable | Yes | No penalty |
| 1 | Worn | Yes | No penalty; maintenance indicated |
| 2 | Damaged | No | Repair or replacement required |
| 3 | Destroyed | No | Remove from usable stock; salvage only if fiction permits |

**Recovery sequence (Advanced):**

1. Mark the fired arrow/bolt **in field** after the normal Archery attack; do not resolve another attack or an automatic wear check.
2. After the encounter, determine whether the projectile's location is accessible. If not, mark **unrecovered** (not necessarily destroyed). A retrieval attempt, if genuinely uncertain, uses an appropriate existing D100 skill/task check and the GM's established difficulty; a visible, reachable projectile requires no roll.
3. For an accessible projectile, classify the impact: **soft** (soft ground, loose vegetation, ordinary recoverable hit), **hard** (stone, masonry, metal, severe impact) or **extreme** (fire, crushing, catastrophic environmental event). These are narrative classes, not instructions for real-world use.
4. **Proposed condition change:** soft = no change; hard = worsen one tier; extreme = worsen two tiers (maximum tier 3). A projectile recovered from an ordinary soft impact can therefore be reused indefinitely until a meaningful damaging event or loss. This avoids an arbitrary per-shot breakage lottery.
5. A Worn projectile remains usable. A Damaged projectile requires repair; a Destroyed projectile is unusable. A successful repair under the **existing F21 crafting/repair procedure** may restore one tier if materials and access permit; until a universal repair difficulty and material cost are canonized, the GM uses existing task difficulty, not a new fixed DC. Do not automatically repair a destroyed projectile.
6. Return only **recovered and usable** projectiles to the character's carried ammunition inventory. Do not count damaged, destroyed, in-field or lost items as available shots.

**Standard mode:** Keep one abstract ammunition-use accounting procedure for an encounter involving firing. A six-pack is a marketplace purchase unit, not a Standard-use conversion. Only narratively significant projectile loss or recovery needs recording; do not roll six recovery checks after every encounter.

**Simulation mode:** Record projectile-specific tier, last known location, retrieval, repair resources and salvage separately. The condition scale is the same; do not add an independent hit-point track or hidden breakage probability.

**Worked example (Advanced):** A character carries six serviceable arrows and fires three. One lands in soft ground and is accessible (tier 0, recovered); one hits stone (tier 1, recovered); the third cannot be located (unrecovered). After recovery, **five arrows are carried and usable** (three never fired + two recovered), and one is unavailable. Of the five, four are serviceable and one worn. No ammunition is created by retrieval and no extra attack roll occurs.

**Balance and scope checks:** Bow and crossbow use the **same condition rules**; bolts are not automatically sturdier or more fragile. Condition never alters the approved High profile bow/crossbow harm or the existing far-range −20. Do not grant extra Archery attacks or accuracy bonuses. Worn has no numerical penalty to avoid a double penalty from both condition and finite ammunition. 'Damaged' prevents use rather than imposing an invented −10. This proposal is compatible with F17's Advanced durability and F21's repair structure but requires explicit sign-off before its four tiers and impact changes become canonical universal equipment rules.


### Blackgate Armory ammunition storefront — complete firearm coverage (2026-11-25)

**Retail implementation decision:** Ammunition is a separately purchasable **Ammunition & Reloading Supplies** department, linked directly from every firearm listing and compatible magazine listing. Use the AM-C01–AM-C17 package records above as the authoritative proposed SKU, price, weight and quantity definitions. Magazines and firearms do **not** include loose ammunition unless an explicit bundle says so. Fictional store-facing product line: **Blackgate Standard Loads** (a fictional house label); generic cartridge designations remain unchanged for clarity. Do not treat this name as a real manufacturer.

| Firearm | Ammunition SKU | Purchase flow |
|---|---|---|
| FW-001 Alder V9 | AM-C01 | 9×19mm 50-pack |
| FW-002 Alder C9 | AM-C01 | 9×19mm 50-pack |
| FW-003 Hartwell M38 | AM-C02 | .38 Special 50-pack |
| FW-004 Hartwell M357 | AM-C03 | .357 Magnum 50-pack |
| FW-005 Vesper H45 | AM-C04 | .45 ACP 50-pack |
| FW-006 Rook AR-15 | AM-C05 | 5.56×45mm 20-pack |
| FW-007 Rook Patrol | AM-C05 | 5.56×45mm 20-pack |
| FW-008 Northfield P308 | AM-C06 | .308 Winchester 20-pack |
| FW-009 Northfield Trail | AM-C06 | .308 Winchester 20-pack |
| FW-010 Hartwell Timber | AM-C07 | .30-30 20-pack |
| FW-011 Alder Field .22 | AM-C08 | .22 LR 50-pack |
| FW-012 Vesper DMR | AM-C09 | 6.5 Creedmoor 20-pack |
| FW-013 Marshland Twelve | AM-C10 | 12-gauge 25-pack |
| FW-014 Marshland Sixteen | AM-C11 | 16-gauge 25-pack |
| FW-015 Marshland Twenty | AM-C12 | 20-gauge 25-pack |
| FW-016 Rook Breacher | AM-C10 | 12-gauge 25-pack |
| FW-017 Vesper K9 | AM-C01 | 9×19mm 50-pack |
| FW-018 Vesper S9 | AM-C01 | 9×19mm 50-pack |
| FW-019 Alder PDW | AM-C13 | 5.7×28mm 50-pack |
| FW-020 Northfield Summit | AM-C14 | .338 Northfield Magnum 20-pack; fictional dedicated chambering |
| FW-021 Hartwell Wayfarer | AM-C08 | .22 LR 50-pack |
| FW-022 Hartwell Ember | AM-C15 | .50 muzzleloader 20-shot-equivalent game pack |
| FW-023 Rook SAW | AM-C16 | 5.56 linked 100-pack; restricted supply |
| FW-024 Rook GPMG | AM-C17 | 7.62×51 linked 100-pack; restricted supply |

**Catalogue completeness check:** 24 distinct firearm IDs mapped, 17 ammunition SKU definitions, no firearm without a proposed supply item. Generic .308 Winchester and 7.62×51 linked ammunition are **not** automatically interchangeable. Shotgun gauge and shell-type compatibility must both match the weapon's listed restrictions; the current 12/16/20-gauge packages are generic starting points, not approval for every possible shell type. Restricted support-weapon ammunition is not assumed stocked at ordinary civilian counters. Each product card should expose compatible firearms, package quantity, unit price range, total package weight, stock/era availability and a separate Add Ammunition action. A magazine card should link to compatible ammunition but never silently include rounds.


### Blackgate Standard Loads — projectile-type variants (2026-11-25)

**Design scope:** Add **FMJ (full metal jacket)** and **JHP (jacketed hollow point)** as separately purchasable variants **where a conventional compatible cartridge and commercial load actually supports both**. They share the parent AM-C package count, weight estimate and base price range provisionally until market-economy balancing; these are **not** free interchangeable modes of the same purchased ammunition. Use variant IDs `AM-Cxx-FMJ` and `AM-Cxx-JHP`; maintain quantity, cost and inventory independently. These are fictional Blackgate Standard Loads storefront labels, not real branded ammunition.

| Parent SKU | Cartridge | FMJ variant | JHP variant | Applicability / caveat |
|---|---|---|---|---|
| AM-C01 | 9×19mm | AM-C01-FMJ | AM-C01-JHP | FW-001/002/017/018 |
| AM-C02 | .38 Special | AM-C02-FMJ | AM-C02-JHP | FW-003; check individual firearm ammunition compatibility |
| AM-C03 | .357 Magnum | AM-C03-FMJ | AM-C03-JHP | FW-004 |
| AM-C04 | .45 ACP | AM-C04-FMJ | AM-C04-JHP | FW-005 |
| AM-C05 | 5.56×45mm | AM-C05-FMJ | AM-C05-JHP | FW-006/007; JHP availability less common, era stock dependent |
| AM-C06 | .308 Winchester | AM-C06-FMJ | AM-C06-JHP | FW-008/009; expanding hunting soft-point is a separate future variant, not synonymous with JHP |
| AM-C07 | .30-30 Winchester | AM-C07-FMJ (special-order) | AM-C07-JHP (special-order) | FW-010; both are niche relative to typical flat/round-nose hunting loads; **not default stock**; lever-action feed compatibility must be confirmed |
| AM-C08 | .22 LR | AM-C08-FMJ **not offered** | AM-C08-JHP **not offered** | FW-011/021; offer `AM-C08-SOLID` and `AM-C08-HP` (un-jacketed lead solid / hollow point) instead |
| AM-C09 | 6.5 Creedmoor | AM-C09-FMJ | AM-C09-JHP (special-order) | FW-012; JHP niche; match actual load and rifle specifications |
| AM-C10 | 12-gauge | Not applicable | Not applicable | FW-013/016; use shell payload classes (birdshot, buckshot, slug) in a separate balancing pass |
| AM-C11 | 16-gauge | Not applicable | Not applicable | FW-014; shell payload classes instead |
| AM-C12 | 20-gauge | Not applicable | Not applicable | FW-015; shell payload classes instead |
| AM-C13 | 5.7×28mm | AM-C13-FMJ | AM-C13-JHP | FW-019; variant stock and feed compatibility must be checked |
| AM-C14 | .338 Northfield Magnum | FW-020 only | Fictional dedicated cartridge; compatibility specified | Specialty variant stocking remains conditional |
| AM-C15 | .50 black-powder muzzleloader | Not applicable | Not applicable | FW-022; muzzleloader projectile/supply types are separate |
| AM-C16 | 5.56 linked | AM-C16-FMJ | AM-C16-JHP **not standard stock** | FW-023; linked-feed specialty loads need explicit approval |
| AM-C17 | 7.62×51 linked | AM-C17-FMJ | AM-C17-JHP **not standard stock** | FW-024; linked-feed specialty loads need explicit approval |

**Gameplay balancing boundary:** Both variants use the **parent firearm's existing harm profile and D20 base roll and D100 Firearms check** until the combat chapter explicitly approves differentiated terminal effects. **No automatic JHP damage bonus, armor bypass, guaranteed expansion, or FMJ penetration bonus.** Variant choice is currently a procurement/availability and roleplaying distinction, not an invented armor/damage mechanic. Firearm and magazine listings link only to compatible variant SKUs; each round occupies one ammunition unit. Standard mode may abstract ammo but must not treat both variants as free inventory when only one was purchased. Advanced tracks separate load counts.

**Realism audit:** FMJ and JHP describe bullet construction, not universal calibers or guaranteed terminal outcomes. Rimfire .22 LR is normally unjacketed and should use solid/HP naming; shotgun shells use payload rather than FMJ/JHP categories. A rare or theoretical load is **not** automatically a regular Blackgate shelf item. Era availability inherits the parent cartridge restrictions and may narrow for specialty variants. Prices for niche variants are pending review rather than fabricated fixed markups.


### Blackgate Standard Loads — expanded ammunition variants (owner-requested complete scope, 2026-11-25)

**Owner direction:** Include every previously proposed category, with caliber-specific compatibility and separate inventory. This section is an **approved catalogue scope**, not approval of new combat damage/penetration effects or unsupported commercial stock. Parent SKU `AM-Cxx` defines pack count, approximate package mass and baseline game price. A variant has its own stock and quantity; a firearm/magazine purchase does not include ammunition. No blanket markups until the economy pass. `SP` = soft point, `OTM` = open-tip match, `BT` = polymer/ballistic-tip, `FR` = frangible, `SUB` = subsonic, `LRN` = lead round nose, `LHP` = unjacketed lead hollow point, `TR` = tracer, `AP` = armor-piercing. All labels are generic construction/velocity terms; **Blackgate Standard Loads** is fictional branding.

| Parent SKU / compatible weapons | Additional variants to catalogue | Stock / compatibility constraint |
|---|---|---|
| AM-C01 9×19mm; FW-001/002/017/018 | `-FR`, `-SUB`, `-LRN` | Specialty frangible/subsonic and lead-load availability varies; subsonic is a velocity tag that may coexist with FMJ/JHP, not an automatic damage type |
| AM-C02 .38 Special; FW-003 | `-LRN`, `-LHP`, `-SP`, `-FR` | Frangible and SP specialty; verify specific revolver and load |
| AM-C03 .357 Magnum; FW-004 | `-SP`, `-LRN`, `-LHP`, `-FR` | Specialty stock varies; no automatic .38 Special interchange without explicit weapon approval |
| AM-C04 .45 ACP; FW-005 | `-FR`, `-SUB`, `-LRN` | Some conventional loads are subsonic; avoid treating SUB as a separate mutually exclusive bullet construction |
| AM-C05 5.56×45mm; FW-006/007 | `-SP`, `-OTM`, `-BT`, `-FR`, `-TR`, `-AP` | TR/AP restricted, not civilian default; match rifle chamber and feeding; specialized loads not guaranteed available |
| AM-C06 .308 Winchester; FW-008/009 | `-SP`, `-OTM`, `-BT`, `-FR`, `-SUB`, `-TR`, `-AP` | TR/AP restricted/specialty and require explicit matching chamber/load; no generic interchange with 7.62 linked |
| AM-C07 .30-30 Winchester; FW-010 | `-SP`, `-BT` (compatible design only) | SP conventional; polymer tip only where specifically safe for the fictional lever-action magazine; no universal pointed-bullet assumption |
| AM-C08 .22 LR; FW-011/021 | `-SOLID`, `-HP`, `-SUB` | Unjacketed solid/hollow point; no conventional FMJ/JHP; SUB is a velocity property |
| AM-C09 6.5 Creedmoor; FW-012 | `-SP`, `-OTM`, `-BT`, `-SUB` (specialty) | Subsonic niche, not routine stock; avoid invented normal availability |
| AM-C10 12-gauge; FW-013/016 | `-BIRD`, `-BUCK`, `-SLUG` | Shell length, chamber and feed compatibility must be separately validated; not interchangeable payloads |
| AM-C11 16-gauge; FW-014 | `-BIRD`, `-BUCK`, `-SLUG` | Buckshot/slug supply may be limited; check chamber and shell length |
| AM-C12 20-gauge; FW-015 | `-BIRD`, `-BUCK`, `-SLUG` | Check chamber, shell length and firearm feed |
| AM-C13 5.7×28mm; FW-019 | `-FR`, `-SUB` (specialty) | Specialty loads limited; only compatible product-specific rounds |
| AM-C14 .338 Northfield Magnum; FW-020 | `-SP`, `-OTM`, `-BT` **special order; compatible loads only** | Fictional chambering set; variant stock remains subject to specialty availability |
| AM-C15 .50 black-powder muzzleloader; FW-022 | `-ROUND`, `-CONICAL`, `-SABOT` | Game supply bundles only; separate projectile families; no real loading specifications |
| AM-C16 5.56 linked; FW-023 | `-TR`, `-AP` | Restricted institutional supply only, matched linked-feed compatibility; no civilian default stock |
| AM-C17 7.62×51 linked; FW-024 | `-TR`, `-AP` | Restricted institutional supply only, matched linked-feed compatibility; no civilian default stock |

**Variant schema:** `parent_sku`, `variant_suffix`, `projectile_construction`, optional `velocity_class`, `compatible_weapon_ids`, `package_quantity`, `package_weight_estimate`, `game_price_range_pending_variant_balance`, `access_class`, `era_stock_state`, `combat_effect_status`. For combinations (for example, subsonic JHP), store construction and velocity as **independent attributes**; do not create every theoretical combination as a purchasable SKU. Variant identifiers in the table are cataloguing candidates, not claims of verified market availability. Where a load is commercially unusual, use special-order, restricted or inactive status instead of presenting it as ordinary shelf stock.

**Combat integrity:** No variant automatically changes the base D100 Firearms attack, parent weapon D20 base roll, range penalty, armor interaction or wound outcome. Birdshot/buckshot/slug differentiation, AP, tracer, expanding bullets and frangible behavior require a later documented combat balance decision. Never imply FMJ is universally armor-piercing or hollow point guarantees extra harm. Legal/restricted access varies by setting and campaign jurisdiction; the three-era supply rules still govern. Standard mode may abstract rounds; Advanced mode records each actual variant count and magazine load without double counting. This is a **fictional game equipment catalogue**, not ammunition manufacture, loading or modification instructions.


### Ammunition variants — cross-category combat balance pass (2026-11-25)

**Status: balanced playtest proposal; owner approval of the ammunition *selection* does not automatically approve these new mechanical effects.** Baseline attack = existing D100 Firearms roll-under (Archery for arrows/bolts); baseline damage = parent firearm's harm profile and D20 base roll. The design notes do not yet provide a finalized armor penetration ladder, cover penetration table, blast geometry or terminal-ballistics subsystem. Therefore this pass **does not invent armor-bypass numbers, universal percentage modifiers, additional damage dice or guaranteed wound effects**. Those require a later combat chapter decision. This pass finalizes a consistent **zero-power-creep default** for Core play and identifies any conditional differentiators as optional playtest-only.

| Load class | Balanced Core effect | Advanced/Simulation differentiation | Limitation / audit |
|---|---|---|---|
| FMJ / conventional ball | Parent weapon harm; normal attack | General-purpose baseline | No armor-piercing keyword by default |
| JHP / conventional HP | Parent weapon harm; normal attack | Record projectile construction for narrative wound/forensic evidence | No automatic +damage, bleed, armor bypass or expansion |
| SP / hunting expanding | Parent weapon harm; normal attack | Hunting/processing context and evidence only | No blanket hunting damage multiplier |
| OTM / match | Parent weapon harm; normal attack | Precision-market availability, expense and firearm-specific compatibility | Match label does **not** grant automatic +accuracy |
| BT / polymer-tipped | Parent weapon harm; normal attack | Hunting/precision availability and compatibility | No automatic range extension or armor benefit |
| FR / frangible | Parent weapon harm; normal attack | GM may distinguish recovered fragments and evidence | No automatic ricochet immunity or extra injury |
| SUB / subsonic | Parent weapon harm; normal attack | Velocity attribute recorded separately from construction; scenario sound can matter if established by GM | No automatic silent shot, stealth bonus or reduced harm without a defined cartridge-specific rule |
| LRN / lead solid / LHP / rimfire HP | Parent weapon harm; normal attack | Record lead/unjacketed construction | Do not force FMJ/JHP terminology onto .22 LR |
| Shotgun BIRD | Parent weapon harm **temporarily** | Payload is distinct inventory; range/spread behavior requires dedicated shotgun combat review | Do not infer pellet-count bonus or harmlessness |
| Shotgun BUCK | Parent weapon harm **temporarily** | Payload is distinct inventory | No automatic multi-target hits |
| Shotgun SLUG | Parent weapon harm **temporarily** | Payload is distinct inventory | No automatic armor penetration or extra die |
| Muzzleloader ROUND / CONICAL / SABOT | Parent weapon harm | Separate projectile/supply and compatible firearm requirements | No load instructions or damage boost |
| TR / tracer (restricted) | Parent weapon harm | Tracer visibility may expose firing location when fiction supports it; no automatic aim bonus | Restricted supply; no incendiary effect by default |
| AP / armor-piercing (restricted) | Parent weapon harm **pending armor subsystem** | Tagged for future armor interaction, without bypass value | Not an instant defense defeat; no civilian-default availability |

**Quantitative balance invariants:** A High profile weapon remains High profile for all compatible variants (mean **4.5** raw harm); a Extreme profile weapon remains Extreme profile (mean **5.5** raw harm). Thus ammo selection produces **0 average raw-harm increase** and **0 unconditional attack-percentage increase** under Core, with no changes to ammo expenditure or magazine capacity. This protects the established D100 attack math and avoids creating an optimal cartridge variant solely by a free numerical bonus. The existing weapon-specific harm profile and D20 base roll always takes precedence over these examples.

**Acquisition / economy pass:** Each SKU keeps the parent's package quantity; loading a magazine transfers rounds, never creates rounds. FMJ/ordinary ball or the relevant common hunting/shotgun load is the default reference price **only where that type is actually standard for the cartridge**. Other load classes may have different prices and stock but **no numeric surcharge is canonized** without sourcing or an approved economy formula. Specialist OTM, FR, SUB, niche JHP, TR and AP may be rare, special-order, restricted or unavailable by era and faction; a label never grants supply access. Linked-ammunition feed compatibility remains mandatory. AM-C14 (.338 Northfield Magnum) uses a fictional dedicated chambering; specialty stock remains conditional. Shotgun shell length and lever-action projectile compatibility remain firearm-specific checks.

**Deferred decisions explicitly flagged for combat integration:** (1) armor material/coverage and penetration; (2) shotgun pellet/slug range behavior; (3) sound/detection and suppressor interactions; (4) optional ammunition-specific injury/evidence rules; (5) any tracer observation or suppression interaction. Do not add independent modifiers before these systems are defined, because doing so would create contradictory math. This pass is **complete as a safe Core balance baseline**, but those advanced distinctions are not yet mechanically balanced and should not be described as finalized.


### Ammunition / armor / shotgun combat reconciliation (2026-11-25)

**Status:** integrated Core rules resolution and Advanced options drafted for playtesting; no claim of owner approval for new mechanics. Cross-checked against combat-subsystems draft on `claude/project-thread-0u1ha7` (4.2 harm profile and D20 base roll, attack degree bonus, armor applied **once**, 4.3 injury severity; 7.3 Standard one ammunition use per encounter involving firing; Advanced individual loads; rapid-fire Press/Suppress rules). That draft is on a **different branch**, so its proposed rapid-fire changes must not be silently treated as merged canonical rules.

**Core attack and protection sequence (all ammunition):**

1. Confirm weapon, chambering, ammunition variant, feed compatibility, available rounds and target range. Declare the ammunition type **before** the attack.
2. Resolve the existing D100 Firearms attack, defender reaction and attack-degree bonus without additional ammunition rolls. A shotgun fires **one attack** with **one harm profile and D20 base roll**, regardless of pellet count. A slug is not a second attack.
3. On a damaging hit, roll the parent weapon's existing harm profile and D20 base roll, apply any already-established attack-degree bonus, and apply the defender's **existing armor protection exactly once**. Do not apply armor separately to pellets, bullet fragments or each point of harm. Resolve injuries using the existing severity bands (1; 2–3; 4–6; 7+) and existing instability triggers. Ammunition variants do not override injury status.
4. Spend the ammunition under the selected tracking mode. **Standard:** the existing encounter-use procedure; **Advanced:** one compatible load per ordinary shot, or the approved rapid-fire cost if rapid fire is available and actually selected. Record distinct FMJ/HP/shot/slug variants separately; never generate rounds when transferring them to a magazine.

**Shotgun payload integration:** Birdshot, buckshot and slugs are distinct purchasable shell variants. For the Core rules, **all use the shotgun's existing harm profile and D20 base roll, range bands, attack count and armor resolution**. Birdshot is not a free area attack; buckshot does not multiply damage dice; slug does not automatically penetrate armor or extend range. The different payloads can affect GM narration, physical evidence, hunting tasks and scenario-specific target suitability, but provide **no unconditional mechanical bonus**. If a scenario demands an explicit spread, multi-target, pellet-count, range or armor distinction, mark that as an **Advanced shotgun module pending separate numerical playtest**, rather than improvising contradictory modifiers.

**Armor/ammunition interaction matrix (Core):**

| Ammunition | Unarmored target | Armored target | Cover | Additional status |
|---|---|---|---|---|
| FMJ, HP/JHP, SP, OTM, BT, FR, SUB, lead solid/HP | Existing harm/injury rules | Existing armor once | Existing cover rules | None automatic |
| Birdshot, buckshot, slug | Existing shotgun harm/injury rules | Existing armor once | Existing cover rules | No pellet multiplication or automatic penetration |
| Tracer (restricted) | Existing harm/injury rules | Existing armor once | Existing cover rules | No automatic ignition, aiming or suppression bonus |
| Armor-piercing (restricted) | Existing harm/injury rules | Existing armor once | Existing cover rules | **No automatic bypass** until an approved armor penetration model exists |
| Muzzleloader projectile families | Existing muzzleloader harm/injury rules | Existing armor once | Existing cover rules | No automatic piercing bonus |

**Rapid-fire / suppression compatibility:** A different ammunition variant does not confer the `rapid` weapon tag. If the combat-subsystems rapid-fire proposal is adopted, Press remains one attack roll and one harm profile and D20 base roll with its specified expenditure, while Suppress uses that subsystem's existing resolution; neither gains extra dice, attack rolls, suppression strength or armor bypass from FMJ, tracer or AP labels. Keep the proposed Standard extra-use expenditure distinct from the normal Standard encounter-use cost.

**Advanced optional differentiation — strictly nonnumeric until tested:** Record shell payload, bullet construction, velocity class, armor material/coverage, obstruction and forensic evidence as scene facts. A GM may rule that a projectile is unsuitable for a declared **noncombat** task (e.g., particular hunting/game-processing objectives), but may not impose universal ballistic penalties or armor bypass without a published testable module. Avoid claiming that soft-point guarantees a kill, tracer is always visible, subsonic is silent, or AP defeats every armor type.

**Cross-system acceptance checks:** (a) No attack grants more than one harm profile and D20 base roll merely due to pellet count or fragmenting construction. (b) Armor is applied once per hit, never per pellet. (c) One load is spent per normal Advanced attack; the Standard encounter-use count is not converted from six-round packages. (d) Magazine and chambering compatibility remain mandatory. (e) Existing firearm range bands and D100 modifiers remain unchanged. (f) No ammo variant can duplicate a rapid-fire tag, cover penalty, critical effect, or injury penalty. (g) All 17 parent ammunition families remain accounted for, with AM-C14 fictional chambering now defined.

**Deferred design requirement, not silently 'finished':** Quantified shotgun spread, armor material-specific penetration and suppressor/sound detection would require armor statistics, range definitions and probability playtests not present in the current approved rules. Core play is reconciled and playable without them; Advanced numerical differentiation remains open.


### Restricted-equipment access across all three eras — marketplace rules (2026-11-25)

**Status: integrated catalogue access policy, editorially completed for Core/Signal Lost/Dead Zone; specific numeric acquisition difficulties and legal codes remain setting/jurisdiction-dependent.** This section implements F17 ownership/accessibility/availability and F18 local market/trade principles without introducing a new universal scarcity multiplier, automatic credential or criminality mechanic. Access applies to firearms, linked support weapons, magazines, specialty ammunition, protective gear, communications and other controlled equipment—not merely weapons. **Availability is not ownership and ownership is not permission or usability.**

**Access classes and storefront behavior:**

| Code | Meaning | Storefront display and transaction |
|---|---|---|
| C | Common | Display in ordinary inventory when local stock exists; purchase follows current local economy |
| R | Restricted | Show product and prerequisites; sale is conditional on campaign-appropriate authorization, institutional allocation, or approved contact; no automatic purchase |
| Ra | Rare | Show as scarce/special-order/known-source only; availability requires a specific seller, faction, salvage source or event; rare does **not** mean illegal |
| U | Unavailable | No ordinary marketplace purchase; keep the item visible for catalogue/reference and existing-owned inventories; GM may introduce through scenario provenance |

**Three-era interpretation:**

| Era | Market authority and supply | Restricted stock | Currency and acquisition |
|---|---|---|---|
| **Blackbox Protocol (2026)** | Functioning commercial stores, institutional suppliers and location-specific legal controls | R requires a relevant in-world credential, approval, institutional issue or other lawful route as established by campaign location; Ra is special-order or exceptional | Use listed 2026 USD game price ranges, local stock and ordinary payment; no automatic bypass from having funds |
| **Signal Lost** | Uneven commerce, disrupted transport, surviving authorities and faction-controlled distribution | Existing authorizations may remain meaningful where institutions function; elsewhere access follows actual controlling organization and stock | Currency may still circulate; shortages, barter and allocation vary by location, with no blanket scarcity multiplier |
| **Dead Zone** | Settlement/faction stores, salvage, trade networks and limited production | No universal 2026 credential requirement; permission is controlled by settlement rules, faction relationships and custody; R and Ra remain meaningful as controlled/rare supply | Barter, obligations, local scrip or currency according to settlement; listed USD is reference value, **not** an automatic barter exchange rate |

**Blackgate Armory access workflow:**

1. Identify exact SKU, variant and era; show the **item-specific** BP/SL/DZ availability code, not merely category default. If the code is missing, use the documented category default and mark it provisional.
2. Check the **local market's actual stock** separately. A C item can be sold out; an R item may be stocked but unavailable to this character; a Ra item may have a named source but no local shelf stock; U is not a routine purchase.
3. Check the seller/controller's access condition. For R, require a campaign-defined credential, legitimate allocation, institutional authority, faction approval or documented special contact as appropriate. A character's background, occupation or Firearms skill **never automatically grants authorization**. A military/police affiliation does not transfer universal authority across eras.
4. Check affordability and transaction method using the local economy. For special-order or barter, record the **actual agreed** price, goods, debt or favor; do not invent a fixed post-collapse multiplier.
5. On completed acquisition, transfer the item from seller stock to buyer inventory **once**, preserving stable SKU, count, condition, ammunition contents, provenance, location and access status. A magazine is empty unless an explicit bundle includes compatible ammunition; an owned weapon may be inaccessible, broken or out of ammunition.
6. Record refusal, unavailable stock, or conditional approval as a **non-transaction**. Do not deduct funds, generate goods, or treat a failed access check as automatic confiscation. GM handles scenario consequences through established rules.

**Category-specific guardrails:** Conventional civilian firearms and compatible ordinary ammunition may be R depending on setting; do not claim a single universal real-world legal rule. Automatic/support weapons FW-023/FW-024, their linked ammunition AM-C16/AM-C17, and restricted TR/AP variants are **never default civilian shelf inventory**. They require specific institutional/faction/GM provenance even if a general firearm has a compatible cartridge. Specialist optics, lights, magazines, knives and ordinary protective equipment do **not** inherit firearm restrictions merely because they are sold in Blackgate Armory; apply each item's own code. Rare specialty ammunition is not automatically prohibited. A buyer may browse an item without qualifying to buy it.

**Era-transition continuity:** At BP→SL→DZ transitions preserve the character's **owned** equipment, ammunition counts, physical condition, location, and acquisition history. Recompute only current **local access, available sellers, repairability and supply** under the new era and location. No magical confiscation, automatic restock, retroactive license, or conversion of a 2026 USD price to barter. Settlement/party shared stores retain a single authoritative stock count; withdrawals and transfers cannot duplicate inventory.

**Validation cases:** (1) R firearm in BP with money but no required campaign authorization → not purchasable. (2) C magazine with no ammunition bundle → empty magazine. (3) R linked ammunition in DZ at a settlement controlled by a faction → faction decision and actual stock required, not ordinary Blackgate checkout. (4) Ra specialist item in SL with a known seller → negotiable but not automatically in stock. (5) U item retained from earlier era → ownership remains; no new retail listing. (6) Two characters withdraw one shared magazine → only one receives it. (7) A credentialed buyer encounters a sold-out R item → no transaction. (8) An R item may be lawfully issued to a character without being commercially purchasable.

**Publication split:** Core Rulebook: access codes, transaction and inventory rules; Signal Lost/Dead Zone: local authority, scarcity and currency examples; Equipment Compendium: item-specific codes and Blackgate catalogue; GM Handbook: adjudication of authorization, faction supply and consequences. No new universal roll or fixed price modifier is introduced by this policy.


### Full equipment catalogue audit — findings and publication gates (2026-11-25)

**Audit method:** Checked the actual base EQ table for ID continuity, field count and three-era code syntax; checked the firearm/ammunition, accessory and knife registers against the mapping sections. This is a **structural and editorial audit**, not a claim of external price verification, physical compatibility testing or completed numerical combat simulation.

| Audit area | Result | Required treatment |
|---|---|---|
| Core EQ-001–EQ-145 | **PASS:** 145 consecutive distinct base records; each has item, gameplay note, three-era code, weight, price and source/date fields | Preserve as game-reference estimates; earlier research-ledger TBR language is historical and superseded by the later approved estimation policy |
| Base era-code syntax | **PASS:** all 145 base records use valid C/R/Ra/U triples | Item-level realism and actual stock still require scenario validation |
| FW-001–FW-024 | **PASS, coverage:** 24 models have ammunition mappings; **OPEN:** model-specific damage/price/weight values and some firearm concepts remain provisional | Do not call all 24 mechanically approved; owner explicitly approved FW-006–FW-012 concepts only |
| AM-C01–AM-C17 | **PASS, coverage:** 17 parent packs mapped to 24 firearms | **RESOLVED:** FW-020/AM-C14 use .338 Northfield Magnum fictional chambering; stock and price still provisional |
| AX-001–AX-044 | **PASS, enumeration:** 44 accessory records with fit descriptors | **OPEN:** confirm physical interface/fit on each specific fictional model; caliber alone never grants magazine compatibility |
| KN-001–KN-016 plus EQ-049/EQ-050 | **PASS:** 18 distinct edged tools; approved harm profile 15×Moderate profile and 3×High profile | Ensure main knife table and final rulebook reflect approved harm; existing EQ values retained |
| Ammunition variants | **PASS, category coverage:** FMJ/HP, SP, OTM, BT, frangible, subsonic, lead, shotgun, muzzleloader, restricted TR/AP represented | **OPEN:** no individually researched prices/stock; niche variants not automatically stocked; shot payloads share provisional Core harm |
| Projectile condition | **DRAFT, NOT CANON:** four-tier recovery/wear procedure exists | Owner approval and shared equipment-wear reconciliation required before promotion |
| Armor and shotgun advanced effects | **CORE PASS / ADVANCED OPEN:** Core retains parent damage and applies armor once | Numerical spread, armor-specific penetration and detection not approved or tested |
| Storefront access | **PASS, editorial:** C/R/Ra/U and BP/SL/DZ procedures documented | Real-world jurisdiction-specific law is not encoded as a universal rule; support weapons restricted |
| Source and publication status | **OPEN:** many prices/masses are estimates; historical research ledger predates populated entries | Separate estimates from independently sourced facts in published Compendium; do not claim all prices verified |

**Audit fixes applied by policy:** (1) the approved Blackgate Armory name supersedes the older draft wording; (2) 2026 USD is a **Core game reference**, not an automatic Signal Lost/Dead Zone conversion; (3) generic ammunition archetypes AM-P01–AM-P05 are not additional stock to double count with AM-C packs; (4) variants never inherit special combat modifiers from their marketing names; (5) firearms and magazines do not automatically include loaded rounds; (6) owned inventory survives era transitions without free replenishment.

**Publication gates:** The **145 base EQ records are structurally ready for Core editorial extraction** with estimates explicitly labeled. Do **not** promote the whole expanded equipment catalogue as mechanically final until the open model stats, specialty ammunition stock/prices and projectile-wear approvals are resolved. Keep detailed variant SKU matrices in the Equipment Compendium and give Core the essential weapon, armor, ammunition, carrying, access and purchasing rules. This avoids duplicating two conflicting authoritative catalogues.


### FW-020 chambering decision — owner direction (2026-11-25)

**Owner-approved direction:** Model the Northfield Summit's long-range .338 precision cartridge on the real-world .338 Lapua Magnum concept, but use an original fictional in-world name. **Fictional cartridge designation: .338 Northfield Magnum** (editorial name; can be renamed without changing SKU). FW-020 Northfield Summit is chambered for this fictional cartridge, supplied as AM-C14, with AX-015 dedicated five-round magazine. The `.338` figure identifies the nominal caliber; `Northfield Magnum` is fictional naming, **not a claim that real .338 Lapua Magnum or other .338 cartridges safely interchange**. Retain existing provisional AM-C14 20-round package, 2.2 lb estimate and $85–$170 game price pending sourcing. Any AM-C14 SP/OTM/BT variants remain special-order pending individual availability/compatibility checks. This resolves the **fictional catalogue naming/chambering gap**, not real-world engineering specifications.


### Owner-delegated catalogue closeout — 2026-11-25

**Decision authority:** Owner instructed the editor to finish and lock routine catalogue weights, accessory fit and specialty-ammunition pricing without further item-by-item questions. This approval is for **fictional game-reference estimates and compatibility policy**, not real-world engineering interchangeability, independently verified retail prices, new damage bonuses or unplaytested Advanced combat mechanics.

**Weapon mass and price baseline (FW-001–FW-024): APPROVED AS GAME ESTIMATES.** Retain the individual unloaded weights and 2026 USD ranges in the 24-row roster above; they are the authoritative *catalogue estimates* until an explicit revision. A weapon's listed unloaded mass includes its standard integral parts and the **one included empty magazine or empty feed box** when specified. It excludes ammunition, separately purchased spare magazines, added optics, lights, slings and other detachable accessories. Do not add the included empty magazine or box twice to encumbrance. An item without a detachable feed is counted with its integral feed mechanism. No assertion of measured manufacturer mass is made.

**Accessory baseline (AX-001–AX-044): APPROVED AS GAME ESTIMATES.** Retain the individual empty weights and 2026 USD ranges in the accessory table above. Compatibility is **closed at the declared interface/weapon family level**: specific magazine IDs in the 24-weapon ammunition/feed matrix are binding; integral magazines, cylinders, tubes and chambers are not separately purchasable magazines. Generic optics, grips, support accessories, lights and slings require both a positive compatible-interface tag on the specific firearm and the corresponding accessory tag. A family-level possibility alone does not certify a particular weapon's mount. Where a model-specific interface has not been positively stated, catalogue status is **fit unconfirmed; no automatic installation or effect**. AX-014 support boxes are feed-specific and empty; AX-044 is a shell carrier, not a magazine. Attachments do not grant unconditional accuracy, damage or penetration bonuses. No new firearm mounting specifications are invented here.

**Specialty-ammunition pricing policy: APPROVED AS GAME ECONOMY, NOT RETAIL RESEARCH.** The 17 AM-C base packages remain the reference prices, weights, counts and chambering compatibility. A compatible specialty variant uses its parent AM-C package count and nominal package weight as an *abstract game estimate*, with these transparent pricing bands applied to both endpoints of the parent price range, rounded to the nearest whole USD: standard FMJ/ordinary lead/standard shotgun loads ×1.00; HP or SP ×1.20; OTM/match or polymer ballistic-tip ×1.40; frangible ×1.50; subsonic ×1.30; restricted tracer ×1.75; restricted armor-piercing ×2.00. When a cartridge has two labels (for example HP and subsonic), use the **higher single factor**, never multiply factors together. Shotgun birdshot/buckshot/slugs, muzzleloader traditional/saboted, and rimfire lead variants use the ×1.00 base unless a separately priced named variant already exists; a separately listed SKU price overrides this fallback. The factors are balancing conventions, not claims about actual market price. Restricted, specialty and era-specific stock remains subject to the existing access and GM-stock rules, with no invented guaranteed availability. Only variants explicitly listed as compatible with the cartridge and weapon may be offered; the price rule does not create new cartridge combinations.

**Core mechanical lock:** All approved ammunition variants use their parent firearm's existing attack calculation, damage and armor application. Price premiums purchase a distinct inventory/fictional role, not automatic numeric superiority. Advanced penetration, spread, sound/detection and injury changes remain **explicitly outside this closeout** until validated against the canonical combat and armor system. The proposed four-tier arrow/bolt condition thresholds also remain outside approval; they require a separate owner decision or canonical wear-rule reconciliation. Do not silently label those draft rules canon.

**Editorial checks:** FW-020 uses only AM-C14 .338 Northfield Magnum and AX-015; FW-006 retains its included AX-002 20-round magazine; weapon, accessory and ammunition mass are never counted twice; estimated values carry an estimate label in both Core and Equipment Compendium. This closes the remaining *routine pricing/mass policy* decision without falsely asserting that all weapon-specific mounting interfaces, physical research or Advanced combat mechanics have been verified.


### Equipment specification and compatibility closeout — 2026-11-25

**Scope and evidence:** This is a complete **catalogue-level** audit of FW-001–FW-024 against AX-001–AX-044, not a real-world installation specification. The weapon roster already supplies each model's fictional chambering, action, included capacity, estimated unloaded mass and price. No barrel length, thread pattern, rail geometry, stock interface, optic footprint, physical dimensions, or real-world safe interchangeability has been established. **Do not invent those dimensions or treat an accessory category as proof of fit.** Owner-delegated routine editorial decisions are resolved below; unestablished physical fit is explicitly marked *unconfirmed*, not silently approved.

**Model-by-model binding feed and attachment audit** (the feed column is authoritative; listed attachment statuses describe catalogue evidence, not manufacturing specifications):

| Model | Binding magazine/feed profile | Other accessory-interface status |
|---|---|---|
| FW-001 | AX-006 | factory sights; other mounts unconfirmed |
| FW-002 | AX-007 | factory sights; other mounts unconfirmed |
| FW-003 | integral cylinder; AX-012/013 conditional | factory sights; loader fit unconfirmed |
| FW-004 | integral cylinder; AX-012/013 conditional | factory sights; loader fit unconfirmed |
| FW-005 | AX-008 | factory sights; other mounts unconfirmed |
| FW-006 | AX-001/002/003; AX-002 included | AR-pattern magazine profile confirmed; other interfaces unconfirmed |
| FW-007 | AX-001/002/003; AX-003 included | AR-pattern magazine profile confirmed; other interfaces unconfirmed |
| FW-008 | AX-004 | precision optic/support profiles not positively specified |
| FW-009 | internal five-round | hunting sight/sling profiles unconfirmed |
| FW-010 | integral six-round tube | sight/sling profiles unconfirmed |
| FW-011 | AX-016 | sight/sling profiles unconfirmed |
| FW-012 | AX-005 | precision optic/support profiles unconfirmed |
| FW-013 | integral five-round tube | AX-044 fit unconfirmed; sights/lights unconfirmed |
| FW-014 | two integral chambers | sight/sling profiles unconfirmed; AX-044 not confirmed |
| FW-015 | integral four-round tube | AX-044 fit unconfirmed; sights/lights unconfirmed |
| FW-016 | integral six-round tube | AX-044 fit unconfirmed; sights/lights unconfirmed |
| FW-017 | AX-009 | compact optic/light/sling profiles unconfirmed |
| FW-018 | AX-010 | compact optic/light/sling profiles unconfirmed |
| FW-019 | AX-011 | compact optic/light/sling profiles unconfirmed |
| FW-020 | AX-015 | AX-022/032/035 fit unconfirmed; AM-C14 only |
| FW-021 | single chamber | sight/sling profiles unconfirmed |
| FW-022 | single muzzleloader charge | sight/sling profiles unconfirmed |
| FW-023 | AX-014 5.56 box; linked AM-C16 | support sights and sling unconfirmed; no generic bipod |
| FW-024 | AX-014 7.62 box; linked AM-C17 | support sights and sling unconfirmed; no generic bipod |

**All 44 accessory disposition:** AX-001–011, AX-015–016 have the exact binding weapon profiles stated above; AX-012–013 remain conditional for both revolvers pending a positive fictional cylinder-fit declaration; AX-014 requires the correct distinct 5.56 or 7.62 linked box; AX-017–024 require a positively recorded optic/sight/scope interface on the selected weapon; AX-025–027 require a positively recorded front accessory interface; AX-028–031 require a positively recorded matching accessory interface; AX-032 requires a support mount; AX-033–034 require sling points; AX-035 requires a matching stock profile; AX-036–038 require an explicitly matching replacement-part profile; AX-039 requires a case size-class check; AX-040 requires a weapon-family care-kit match; AX-041 requires the powered accessory's battery specification; AX-042 requires the selected optic's cover size; AX-043 is not universal and may be selected only after an adapter-eligible weapon profile is recorded; AX-044 is a carrier only and requires a positive shotgun stock/receiver profile. **No AX item grants a numerical combat modifier merely by being owned.** These are definitive publication checks; any unconfirmed accessory must be displayed as *fit unconfirmed*, not purchasable as an assured fit for that firearm.

**Specialty ammunition — fully materialized fictional 2026 USD pack price bands.** Each row inherits its AM-C parent pack count, approximate packaged weight, weapon compatibility and inventory accounting; it does not imply that a niche variant is in stock. Restricted TR/AP remain restricted, and the existing cartridge-specific variant constraints and era supply rules remain binding. Prices use the approved parent-range multiplier, nearest whole dollar per endpoint; these are **game estimates**, not sourced market quotes.

| Variant SKU | Factor | Price per parent-size pack |
|---|---:|---:|
| AM-C01-FR | ×1.50 | $21–$42 |
| AM-C01-SUB | ×1.30 | $18–$36 |
| AM-C01-LRN | ×1.00 | $14–$28 |
| AM-C02-LRN | ×1.00 | $23–$43 |
| AM-C02-LHP | ×1.20 | $28–$52 |
| AM-C02-SP | ×1.20 | $28–$52 |
| AM-C02-FR | ×1.50 | $35–$65 |
| AM-C03-SP | ×1.20 | $34–$66 |
| AM-C03-LRN | ×1.00 | $28–$55 |
| AM-C03-LHP | ×1.20 | $34–$66 |
| AM-C03-FR | ×1.50 | $42–$83 |
| AM-C04-FR | ×1.50 | $36–$72 |
| AM-C04-SUB | ×1.30 | $31–$62 |
| AM-C04-LRN | ×1.00 | $24–$48 |
| AM-C05-SP | ×1.20 | $12–$23 |
| AM-C05-OTM | ×1.40 | $14–$27 |
| AM-C05-BT | ×1.40 | $14–$27 |
| AM-C05-FR | ×1.50 | $15–$29 |
| AM-C05-TR | ×1.75 | $18–$33 |
| AM-C05-AP | ×2.00 | $20–$38 |
| AM-C06-SP | ×1.20 | $23–$47 |
| AM-C06-OTM | ×1.40 | $27–$55 |
| AM-C06-BT | ×1.40 | $27–$55 |
| AM-C06-FR | ×1.50 | $29–$59 |
| AM-C06-SUB | ×1.30 | $25–$51 |
| AM-C06-TR | ×1.75 | $33–$68 |
| AM-C06-AP | ×2.00 | $38–$78 |
| AM-C07-SP | ×1.20 | $24–$50 |
| AM-C07-BT | ×1.40 | $28–$59 |
| AM-C08-SOLID | ×1.00 | $5–$13 |
| AM-C08-HP | ×1.20 | $6–$16 |
| AM-C08-SUB | ×1.30 | $7–$17 |
| AM-C09-SP | ×1.20 | $29–$62 |
| AM-C09-OTM | ×1.40 | $34–$73 |
| AM-C09-BT | ×1.40 | $34–$73 |
| AM-C09-SUB | ×1.30 | $31–$68 |
| AM-C10-BIRD | ×1.00 | $12–$32 |
| AM-C10-BUCK | ×1.00 | $12–$32 |
| AM-C10-SLUG | ×1.00 | $12–$32 |
| AM-C11-BIRD | ×1.00 | $17–$38 |
| AM-C11-BUCK | ×1.00 | $17–$38 |
| AM-C11-SLUG | ×1.00 | $17–$38 |
| AM-C12-BIRD | ×1.00 | $12–$30 |
| AM-C12-BUCK | ×1.00 | $12–$30 |
| AM-C12-SLUG | ×1.00 | $12–$30 |
| AM-C13-FR | ×1.50 | $48–$98 |
| AM-C13-SUB | ×1.30 | $42–$85 |
| AM-C14-SP | ×1.20 | $102–$204 |
| AM-C14-OTM | ×1.40 | $119–$238 |
| AM-C14-BT | ×1.40 | $119–$238 |
| AM-C15-ROUND | ×1.00 | $20–$55 |
| AM-C15-CONICAL | ×1.00 | $20–$55 |
| AM-C15-SABOT | ×1.00 | $20–$55 |
| AM-C16-TR | ×1.75 | $96–$201 |
| AM-C16-AP | ×2.00 | $110–$230 |
| AM-C17-TR | ×1.75 | $175–$385 |
| AM-C17-AP | ×2.00 | $200–$440 |

**Combat/condition reconciliation:** The existing D100 attack, weapon harm profile and D20 base roll, armor-once procedure, Standard encounter-use accounting and Advanced per-load accounting remain authoritative for every variant. No AP bypass, shotgun pellet multiplication, tracer accuracy, automatic subsonic stealth, extra injury, or automatic ammunition damage is introduced. The arrow/bolt six-pack and recoverable inventory states are usable with existing equipment wear: carried → in field → recovered usable, damaged or lost, as the GM and canonical condition procedure establish. The separate four-tier projectile impact/wear ladder is still a **playtest proposal**, not canon; numeric penetration, spread, detection, repair thresholds and injury changes are likewise **not finalized** because the governing subsystem supplies no approved values. This closes the **editorial specification, compatibility audit and per-variant price publication work**, while transparently preserving those mechanical design gates.


### Owner approval of outstanding drafted equipment rules — 2026-11-25

**Owner decision:** “I approve what wasn't approved already.” This explicitly approves the **existing, documented equipment proposals and playtest-ready rules** in this catalogue, including the 24-model fictional firearm roster, all 44 accessory catalogue entries and their stated fit restrictions, the 17 parent ammunition packages and 57 published specialty variant price bands, the Core ammunition/armor/shotgun reconciliation, the Blackgate Armory storefront specification, and the recoverable-arrow/bolt four-tier procedure below. Previously approved figures and constraints remain unchanged. This approval does **not** invent values or approve mechanics that have not yet been written.

**Approved Advanced/Simulation arrow-and-bolt wear procedure:** Four states: tier 0 Serviceable (usable), tier 1 Worn (usable without numeric penalty), tier 2 Damaged (unusable pending repair), tier 3 Destroyed (unusable). On firing, mark the projectile in field; determine accessibility/recovery after the encounter. A recovered projectile experiencing soft impact retains its tier, hard impact worsens one tier, extreme impact worsens two tiers, capped at 3. Apply existing task resolution for uncertain recovery and existing repair rules where applicable; do not invent a universal repair DC or material cost. Unrecovered items are unavailable, not automatically destroyed. Standard play retains its encounter-level ammunition abstraction. Bow and crossbow use the same procedure; damage and attack modifiers remain unchanged. These are now **owner-approved game mechanics**, not merely a proposal.

**Approved Core and advanced-scope guardrails:** Existing D100 attack, parent weapon harm profile and D20 base roll, armor applied once per hit, no automatic ammunition-derived damage/accuracy/penetration, one shotgun attack rather than per-pellet attacks, and the existing ammunition accounting modes are approved as the equipment-integration baseline. The recorded Advanced ammunition distinctions (construction, forensic evidence, scene-dependent visibility, payload identity and inventory) are approved as **descriptive/conditional distinctions**, not numeric modifiers. Restricted variants retain access constraints. Any previously drafted optional Advanced effect that lacks an explicit number or resolved rule remains a design task, not an implied blank-check approval.

**Still unwritten, therefore not approved as numeric rules:** armor-penetration values, shotgun spread or multi-target geometry, suppression/rapid-fire changes from an unmerged branch, subsonic sound or detection modifiers, variant-specific injury effects, universal repair difficulty/material cost, and unverified physical mounting dimensions. These require a documented rule and cross-system consistency check before being called complete. Existing contradictory historical “proposed” labels above are preserved as dated editorial history; this owner decision is the latest status authority for the specific drafted mechanics named here.


### Release-scope decision — streamlined ballistics (owner approved 2026-11-25)

**Owner decision:** Keep the initial release's shotgun and specialty-ammunition combat resolution streamlined. Do **not** draft or require pellet-by-pellet spread patterns, physical dispersion geometry, separate pellet attacks, detailed penetration calculations, or an independent ballistic simulation subsystem. Core retains one D100 attack, the parent weapon's one harm profile and D20 base roll, existing range/cover handling and armor applied once per hit. Birdshot, buckshot and slugs remain separately identified inventory variants; their contextual suitability is adjudicated using existing skills and situational rules, without newly invented fixed modifiers. Advanced can record ammunition construction, visibility/evidence, scene circumstances and compatible feeds, but does not introduce a second ballistics engine. Simulation-specific numerical ballistics are deferred indefinitely unless actual playtesting establishes a need and the owner reopens the decision.

**Editorial consequence:** Prior sections calling for numerical spread, pellet geometry, armor-piercing ladders or variant-specific injury calculations are historical design backlogs, **not launch blockers**. Do not treat their absence as unfinished Core/Advanced equipment rules. Maintain the previously approved four-tier arrow/bolt condition system, equipment compatibility restrictions, pricing and existing ammunition economy. Any future optional suppressor or sound mechanics must likewise use the canonical detection framework rather than automatically granting a stealth modifier.

**Next production step:** Extract the approved equipment roster and play procedures into a clean Core Equipment Manual chapter (general gear, weapons, ammunition, accessories, acquisition/availability, inventory and maintenance), clearly distinguish fictional game estimates from researched specifications, then cross-reference the Advanced appendix without duplicating or silently rewriting canonical combat rules. Run a cross-document editorial/semantic audit before declaring publication-ready.
