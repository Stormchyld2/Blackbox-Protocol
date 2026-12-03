# Cross-repository gameplay reconciliation — 2026-12-03

Status: approved-direction consolidation and provenance capture, not exhaustive engine verification. Existing F-series and notes files own canonical rules. Historical records below are evidence only, not an independent rule source; proposed details remain proposed.

## Outstanding discrepancies
- GM Command marketplace stores holdings in financeLedger commerce.inventory; draft F17 PR #68 at d89b992152372cbe48b453c51c2ebf06d1325bcd introduces lots, reservations, consumption, transfer and carried mass. Unify on F17 with lossless migration; persistence and wallet/mailbox integration not supplied by that PR.
- Marketplace Product currently has one retailer and cart identifies product only; separate seller-specific offers from canonical SKU.
- One financed item per seller order and 10,000 units per cart line are implementation limits, not approved tabletop limits. F18B and marketplace numerical defaults retain documented proposal status.
- Numerical Condition Rating source not located in F14/F12B/F20A or exact design-notes phrase scan. Do not substitute or invent. F20A still marked proposed; exact disease approval scope needs verification.
- Individual Dead Zone mission entries remain proposed; interface approval does not approve all entries. Core item-based counteroffer scope, listing visibility, NPC participation and reservation policy remain unresolved.
- R8–R10 merged; release packaging and exact current totals require verification. Website data and standalone dice tray not exhaustively compared; publisher is infrastructure; standalone Character Creator repository empty and its implementation is in GM Command.
- No CI or human playtest claimed. No application changes. Further gameplay mechanics found in other engines must be recorded in the owning canonical rules, preserving status.

## Source records — historical evidence only

### docs/BLACKBOX-OS-APPROVED-DECISIONS.md
Source: https://github.com/Stormchyld2/Blackbox-GM-Command/blob/89c13abc66c93c2fdd8bddfae7a4dd6e68613d0a/docs/BLACKBOX-OS-APPROVED-DECISIONS.md

# Blackbox OS — approved integration decisions
Approved by project owner, 2026-12-03. All D1–D11 design decisions are approved; implementation and verification remain separate gates.

- D1: F17 is the single authoritative inventory engine; migrate existing holdings and character equipment without data loss.
- D2: Reuse existing Dead Zone Suppliers interface and canonical data. Core and Signal Lost Shop Online opens a native retailer directory; retailer cards open existing storefronts in a lightweight simulated in-universe browser, not an external browser or internet dependency. Signal Lost obeys canonical restrictions. Dead Zone uses regional/settlement supplier directories without browser chrome. Standalone era comes from character sheet; connected GM Command is authoritative; disconnected use last confirmed campaign era.
- D3: Core jobs pay conventional currency (cash/direct deposit); Signal Lost currency, goods, services or combinations; Dead Zone local accepted currency, goods, services or barter. GM specifies compensation; generated jobs use canonical era/location economy. Shared inventory/finance settlement; do not invent missing economic rules.
- D4: Integrate existing Character Creator and sheet as-is, sharing components and rules; standalone creation/import, multiple profiles, offline access and GM campaign approval.
- D5: Shared Svelte/Vite build for Android and browser; consistent stacks across applications, preserve existing functionality.
- D6: Reuse GM Command map/casting functionality; GM controls campaign maps and visibility, personal annotations separate. Bundle local world map using the existing CindrixOps map approach, subject to verifying exact source, stack and redistribution licence. No external map dependency. Transfer campaign-specific maps/overlays, cache authorized assets for offline use. GM Command must support Android phones as well as tablets and Windows. Future macOS remains planned.
- D7: Shared persistent local asset management for maps, portraits, evidence, marketplace images, attachments and handouts; transfer changed assets only; enforce character-specific permissions and GM secrecy.
- D8: Merge #71, #67, #68 in that order after conflict reconciliation and passing CI; #71 already merged (faa1277f49f19cda1f4c8e642c55743d87d20414). #67 and #68 previously passed CI but have conflicts; fresh CI required after reconciliation. Update audit/roadmap #72 with these decisions and merge after prerequisites and verification.
- D9: One shared resale/barter transaction engine. Core resale marketplace, Signal Lost restricted marketplace, Dead Zone local trade/barter boards. Support listings, purchases, negotiation, goods exchanges and counteroffers subject to era rules; GM authoritative settlement and offline queue.
- D10: Verify already-merged canonical catalogue release status before repeating any work. Integrate expanded catalogue after release verification; one SKU per product across retailers; bundle catalogue and images offline; GM controls campaign price/stock/availability. No checkout against unreleased data.
- D11: Retain Condition Rating widget; locate/reconcile canonical mechanic and display current rating, effects and recovery on tap. No invented rules.

## Mandatory offline guardrail
Both apps must remain usable without internet, cloud services, external authentication or commercial infrastructure. Local Wi-Fi/hotspot sharing works without WAN; standalone supported functions remain usable without a host. Consequential queued requests await GM authority. Test actual offline launch, restart, reconnect, replay and Android phone operation. Reuse existing engines, assets and UI rather than duplicating them.

## Handoff
Read BLACKBOX-OS-MASTER-SPEC.md and BLACKBOX-OS-HOME-SCREEN.md alongside this record. Native Android navigation and notifications, two tappable widgets, nine home icons and three dock icons remain approved. No simulated system chrome, custom wallpaper, icon rearrangement or internal notification center. Reconcile audit and roadmap with this record. Do not treat approvals as proof of implementation. Verify catalogue release, canonical condition mechanic, map source/licence, native runtime and CI; report unresolved implementation blockers.

---

### docs/BLACKBOX-OS-MASTER-SPEC.md
Source: https://github.com/Stormchyld2/Blackbox-GM-Command/blob/89c13abc66c93c2fdd8bddfae7a4dd6e68613d0a/docs/BLACKBOX-OS-MASTER-SPEC.md

# Blackbox OS — Master design and audit handoff
2026-12-03. Design reviewed with project owner; implementation status unverified. Canonical rules: Stormchyld2/Blackbox-Protocol. Read repository guardrails and roadmap. Reuse existing code; no new tabletop mechanics or unnecessary architecture.

## Platform and shared architecture
Android native shell bundles the same player web interface served by GM Command to browsers. Windows and Android GM Command hosts must support local Wi-Fi/hotspot sharing; future macOS approved. Browser access for iOS and other platforms; no native iOS requirement. No mandatory cloud/accounts/internet. Browser offline launch on plain HTTP is not guaranteed; Android bundled interface must launch offline. QR/manual join, reconnect, stable command IDs, per-character authorization and server-side filtering. GM authoritative for consequential campaign state. Persistent per-profile caches and queues, last confirmed state distinct from pending changes, duplicate-safe replay. Multiple profiles; character is the sign-in identity, no separate username/password/PIN. GM-issued link for connected profiles. Standalone era from character sheet; connected era from GM; offline last confirmed era; mismatch flagged, no silent conversion. See BLACKBOX-OS-ERA-SELECTION.md.

## Twelve sections
1. Characters: reuse existing character creator/sheet and canonical rules; manage/switch profiles, standalone and connected operation. Verify standalone creation workflow against existing creator rather than inventing a new one.
2. Inventory: reuse shared F17 inventory engine and canonical SKU/lot identity. Player inventory, equipped items, weapons/ammunition, supplies, storage views; inspect details/images/quantity/weight/condition where supported; equip/use/reload/transfer/move/drop via existing rules and authoritative requests. Named storage locations were proposed, not separately approved; verify existing contracts. Offline queue and confirmed state. No separate engine.
3. Mailbox: BLACKBOX-OS-MAILBOX.md. Direct private PC-to-PC correspondence without routine GM approval; GM-controlled NPC/org correspondence, attachments, offline drafts/queue, system notifications; technical envelopes separate.
4. Shop Online: BLACKBOX-OS-SHOP-TRADE.md and BLACKBOX-OS-OFFLINE-SHOPPING.md. Core/Signal Lost storefront placeholders until shared engine/front end ready; bring existing Dead Zone Suppliers in as-is. Core eBay/Amazon-style integrated resale page; Signal Lost same subject to restrictions; Dead Zone local trade/barter. Cards from inventory, asking price, offers/counteroffers and authoritative atomic settlement. Core item-based counteroffers, visibility/NPC participation and reservation details were not unambiguously settled; flag only if necessary. One SKU across retailers. Offline catalogue/cart/purchase queue, revalidation and fulfillment.
5. Financial: BLACKBOX-OS-FINANCIAL.md. Reuse GM Command build/engines; no separate ledger; banking, transfers, financing, transactions, statements, eligible repayment; no savings. Dead Zone Wallet.
6. Dice Tray: BLACKBOX-OS-DICE-TRAY.md. Existing Android tray from Stormchyld2/dice-tray-standalone as-is; shared browser implementation, no redesign or new modes.
7. Evidence: BLACKBOX-OS-EVIDENCE.md. Authorized evidence, folders, annotations, imports, in-app camera, offline and explicit sharing.
8. Notes: BLACKBOX-OS-NOTES.md. Personal notebook during/between sessions, Markdown, folders, journal, attachments, links, offline.
9. Contacts: BLACKBOX-OS-CONTACTS.md. Known PCs/NPCs/orgs, personal labels/notes, mailbox, camera/import, offline; no hidden information.
10. Missions & Jobs: BLACKBOX-OS-MISSIONS-JOBS.md. GM and player workflows; default two random jobs per in-game week plus GM postings; era/location appropriate, recurring work, calendar, compensation and existing split-party support.
11. Maps: BLACKBOX-OS-MAPS.md. Library, imports/camera, personal annotations, routes, authorized sharing, offline, live player-visible map; reuse GM map engine.
12. Settings: BLACKBOX-OS-SETTINGS.md. Single conventional settings page, profiles, connection/sync, preferences, storage/backup, information.

## Audit and delivery
Claude to audit current GM Command main and relevant open PRs against all twelve sections, including native Android/browser and host requirements. Distinguish implemented/verified, implemented/unverified, partial, missing, blocked. Cite paths, symbols, tests, PRs and exact commit SHAs. Check shared engine reuse, canonical rule alignment, authorization, persistence, offline/replay, platform limitations. Do not duplicate active work. Identify smallest gap fixes and dependencies; report before implementation. Historical PR references F17 #68, finance #69, companion #70 are starting points only, verify current state. No claim of implementation from documentation alone. Keep roadmap manageable and avoid overengineering.

---

### docs/BLACKBOX-OS-MISSIONS-JOBS.md
Source: https://github.com/Stormchyld2/Blackbox-GM-Command/blob/89c13abc66c93c2fdd8bddfae7a4dd6e68613d0a/docs/BLACKBOX-OS-MISSIONS-JOBS.md

# Missions & Jobs — GM Command and Blackbox OS

2026-12-03. Product requirements; implementation and existing capability audit pending.

## Shared workflow
Reuse existing campaign/mission, calendar, split-party time, occupation/competency, inventory and financial engines. Support assigned missions, public contracts, group assignments, personal objectives, ordinary employment and recurring work. Player interface: board, active/completed/archived records, requirements, objectives, deadlines, duration, compensation, personnel, attachments, progress notes, reports, applications/acceptance and offline access. Personal objectives private by default; official outcomes and compensation GM-authoritative.

## GM Command required functions
Create/edit/publish/withdraw jobs and missions; public or authorized private/targeted distribution; requirements, duration, compensation, applicants, assignments, progress, completion, expiry and payment. Support recurring employment without manual daily reposting. Automatically generate a couple (default two) random jobs per in-game week, plus any GM-authored listings. Use campaign calendar and era/location-appropriate templates grounded in canonical occupations and economy; GM can edit, withdraw or disable generated listings. Suggested template-based implementation, no external AI dependency. Prevent duplicate generation on reload/reconnect/calendar replay; handle multi-week advancement. No new compensation or employment mechanics without approval.

## Blackbox OS
Receive authorized listings and assignments from GM Command; browse/apply/accept/negotiate where permitted; view job history and notifications. Offline reads and queued requests with stable IDs, host validation, profile isolation. Core conventional jobs/contracts; Signal Lost emergency and available employment; Dead Zone settlement job board, skilled/general labor, community work, caravan contracts and barter compensation where canonical rules permit. Android/browser parity. Suggested dashboard label Missions & Jobs.

## Delivery gate
Audit existing GM Command functions against these requirements before implementation; reuse existing code and implement only gaps. Coordinate with Claude's GM Command work. Verify weekly generation, manual publishing, access filtering, application/assignment, time advancement, completion, compensation, duplicate-safe synchronization and offline recovery end to end. Do not mark complete until native/runtime integration verified.

---

### docs/BLACKBOX-OS-SHOP-TRADE.md
Source: https://github.com/Stormchyld2/Blackbox-GM-Command/blob/89c13abc66c93c2fdd8bddfae7a4dd6e68613d0a/docs/BLACKBOX-OS-SHOP-TRADE.md

# Blackbox OS — Shop Online and Sell/Trade

2026-12-03. Approved product direction; implementation pending.

## Storefronts
Create Core and Signal Lost storefront placeholders pending shared inventory engine and player-facing marketplace development. Integrate existing Dead Zone Suppliers interface and catalogue as-is, retaining region/settlement navigation and canonical data. Route by effective era per BLACKBOX-OS-ERA-SELECTION.md. Reuse existing engines, product assets and one SKU per product across retailers. Support retailer/category browsing, search, filters, saved items, cart, orders, fulfillment and applicable financial integration. Offline shopping follows BLACKBOX-OS-OFFLINE-SHOPPING.md.

## Sell/Trade
Approved era-specific resale interface: Core uses an integrated eBay/Amazon-style resale page within Cindrix Marketplace, not a separate trading board. Signal Lost provisionally retains that commercial interface subject to disruptions. Dead Zone uses a local trade/barter board integrated with Dead Zone Suppliers. All reuse the same listing and transaction engine. Select items and quantities from existing character inventory; reuse canonical item details and images. Seller specifies asking price or desired trade/barter. Buyer may accept the asking price or counter with applicable currency, inventory items or a combination where canonical rules permit. Support offer negotiation and acceptance; no auction system required. GM Command remains authoritative and validates ownership, quantities, funds and applicable rules before completing exchange. Use shared inventory and financial engines; no new tabletop mechanics. Offline requests queue per profile and remain pending until confirmed.

Proposed implementation details: Browse/My Listings/Offers/Completed views; mailbox notifications; accept/decline/counter; reserve listed quantities on authoritative listing confirmation and release on cancellation, subject to existing inventory reservation semantics; atomic exchange and duplicate-safe retries. Confirm scope of listing visibility and GM/NPC participation before implementation. Signal Lost presentation and whether Core permits item-based counteroffers remain to be confirmed. Do not silently invent barter valuations or new economic rules.

Acceptance: era routing, existing DZ catalogue reuse, listing from owned inventory, buy at asking price, item/currency counteroffer, acceptance/decline, offline queue/reconnect, no double sale or duplicate settlement, profile isolation, atomic inventory/financial updates, Android/browser parity. Coordinate with Claude's active companion development; this is documentation only.

---

### docs/BLACKBOX-OS-MAILBOX.md
Source: https://github.com/Stormchyld2/Blackbox-GM-Command/blob/89c13abc66c93c2fdd8bddfae7a4dd6e68613d0a/docs/BLACKBOX-OS-MAILBOX.md

# Blackbox OS — Mailbox

Status: approved design, 2026-12-03; implementation pending.

Provide Inbox, Sent, Outbox and Drafts; compose, reply, forward, archive, delete, search, read offline and receive attachments (photos, documents, maps, evidence, briefings). Support private player-character messages routed automatically through the sharing server without routine GM approval, GM correspondence, GM-controlled NPC/organization correspondence, and system notifications including orders and financial statements. In-game delivery restrictions remain under GM control and canonical era rules. Core digital messaging, Signal Lost restricted communications, Dead Zone correspondence/dispatches/notices share one underlying system.

Separate visible correspondence from technical synchronization envelopes. Persist character-specific messages, drafts, pending requests and cached attachments across restart and profile switching. Both Android and browser use the same sharing protocol, permissions and synchronization behavior. Android packaging and durable storage implementation are being investigated by Claude; no specific technology mandated here. Browser offline behavior must be verified in supported deployment contexts. No new tabletop mechanics.

Acceptance checks: offline compose/read, restart persistence, automatic delivery on reconnect, duplicate-safe retries, private recipient isolation, profile isolation, attachment access controls, GM-controlled NPC and era delivery restrictions, Android/browser parity.

---

### docs/BLACKBOX-OS-FINANCIAL.md
Source: https://github.com/Stormchyld2/Blackbox-GM-Command/blob/89c13abc66c93c2fdd8bddfae7a4dd6e68613d0a/docs/BLACKBOX-OS-FINANCIAL.md

# Blackbox OS — Financial

Status: approved design, 2026-12-03; implementation pending.

Reuse GM Command's existing financial build, shared engines and reusable interface components wherever practical. No independent authoritative ledger or duplicated calculations. Provide account overview (cash, bank and pending transactions), deposit, withdrawal, character transfers, financing agreements/installments, transaction history, statements and eligible early repayment. No savings accounts. Core uses Cindrix Financial; Signal Lost uses the same services subject to campaign restrictions; Dead Zone uses Wallet with applicable currency holdings and transaction history. GM Command remains authoritative. Offline requests persist per profile, use stable IDs and are validated on reconnect; show last confirmed balances separately from pending transactions. Android and browser share the interface and protocol. Follow canonical financial rules and existing engine behavior; do not invent mechanics.

Acceptance: shared engine reuse, era routing, profile isolation, offline persistence, duplicate-safe synchronization, correct confirmed balances, applicable restrictions and Android/browser parity.

---

### docs/BLACKBOX-OS-ERA-SELECTION.md
Source: https://github.com/Stormchyld2/Blackbox-GM-Command/blob/89c13abc66c93c2fdd8bddfae7a4dd6e68613d0a/docs/BLACKBOX-OS-ERA-SELECTION.md

# Blackbox OS — Era selection

Status: approved design requirement, 2026-12-03. Implementation and verification pending.

Both Android and browser clients use the same sharing server and era-resolution behavior. Each character profile retains its own character-sheet era, campaign association and last confirmed campaign era.

| Context | Effective OS era |
|---|---|
| Standalone or never linked | Character sheet's assigned era |
| Connected to GM Command | Active campaign era supplied by GM Command |
| Linked but offline | Last confirmed campaign era; use character-sheet era if no campaign era has ever been confirmed |
| Profile switch | Resolve the selected profile independently using the same precedence |

GM Command publishes era changes through the sharing server. Clients update their presentation on receipt. A character/campaign era mismatch is flagged; changing presentation must not silently convert the character sheet or change statistics. No independent OS era selector is required.

## Storefront routing

- Core: Cindrix Marketplace and retailer storefronts.
- Signal Lost: shared marketplace and inventory engine with applicable era restrictions and GM-controlled availability.
- Dead Zone: existing Dead Zone Suppliers directory and settlement inventories.

Reuse the existing shared inventory, marketplace and financial engines and canonical supplier data; do not create parallel engines. Era-dependent modules (financial services, inventory, correspondence, missions and character rules) use the applicable canonical rules. Offline cached data is last-confirmed, and queued requests are validated against current authoritative campaign state on reconnect.

## Acceptance checks

- Standalone profiles for all three eras route to the correct storefront.
- Connected clients follow GM Command era changes consistently on Android and browser.
- Offline restart retains last confirmed era per profile.
- Switching profiles does not leak era, cache or queued requests between characters.
- Mismatch is visible without automatic character conversion.
- Reconnect reconciles the era and revalidates queued requests.

Adaptive storefront button wording is a proposed UI detail, not a requirement. This document defines software behavior, not new tabletop rules.

---

### docs/BLACKBOX-OS-OFFLINE-SHOPPING.md
Source: https://github.com/Stormchyld2/Blackbox-GM-Command/blob/89c13abc66c93c2fdd8bddfae7a4dd6e68613d0a/docs/BLACKBOX-OS-OFFLINE-SHOPPING.md

# Blackbox OS — Offline shopping

Status: approved design, 2026-12-03; implementation pending.

Android and browser clients support browsing cached era-appropriate storefronts, building carts and submitting purchase requests while disconnected from GM Command. Reuse existing inventory, marketplace, financial and mailbox engines. Cache products, images, descriptions, prices and last confirmed availability. Each character has an isolated persistent outgoing queue surviving restart and profile switching. On reconnect, transmit requests through the shared sharing server using stable request IDs and duplicate-safe processing. GM Command validates current prices, stock, funds, financing eligibility and applicable era restrictions. Return confirmation or decline/action-required results; do not silently accept changed purchase conditions. Display last confirmed balances separately from pending purchase totals. Update authoritative inventory upon confirmed fulfillment according to canonical rules. Distinguish real-world connectivity from in-game service availability.

Proposed/accepted workflow statuses: pending connection, processing, confirmed, awaiting fulfillment, action required, declined. Use applicable canonical trade and payment rules for each era; no new tabletop mechanics.

Acceptance checks: offline browse/cart/order, restart persistence, profile isolation, reconnect validation, duplicate-safe retry, changed-price handling, confirmed balance and inventory updates, era-specific restrictions, Android/browser parity.

Browser offline caching requires a supported deployment context; verify on target devices before claiming parity.
