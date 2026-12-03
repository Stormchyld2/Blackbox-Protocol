# Owner decision log — 2 to 3 December 2026

Status: record of decisions given by the project owner (Jason) on 2026-12-02 and 2026-12-03. This note changes no rules text and invents no rules. It records what was decided, who decided it, and the status of each item so later readers do not mistake software choices for ratified tabletop rules.

Status labels used here:
- **Owner-directed**: the owner told the project to do it. It governs the software and the project plan. It is not by itself a tabletop rule.
- **Owner-approved**: the owner explicitly approved it (already recorded elsewhere in the repository where noted).
- **Proposed**: working value or software choice, not yet ratified as a rule. Needs explicit ratification or playtest.

Already recorded elsewhere (not repeated in full): purchase financing, campaign finance dashboard and REPO, basic banking, and financial reconciliation are in `Development/DESIGN-NOTES.md` (sections dated 2026-12-03) and `Development/Software/CINDRIX-FINANCIAL-SOFTWARE-HANDOFF.md`. The eleven Blackbox OS decisions D1 to D11 are mirrored in `Development/Software/SOFTWARE-RULES-RECONCILIATION-2026-12-03.md`. This note adds only what those do not say.

## 1. GM Command v1 scope and test run (owner-directed, 2026-12-02)
- GM Command v1 includes the GM-11 to GM-18 aids and the new GM-02 sections.
- The owner does a single test run only after all v1 coding is finished. No earlier test gate.

## 2. Small additions (owner-directed)
- Stress recovery buttons are added to GM Command. Stress stays fully recoverable (no rule change).
- Handouts show their full text inside the app.

## 3. Player-facing guides and sequencing (owner-directed)
- A free Quick-Start / short Player Handbook guide, and the Player Handbook, come after GM Command v1 and before the Zero Day campaign.
- Not started. No content, dates or page counts are committed.

## 4. Cindrix Financial and basic banking in GM Command (implemented in GM Command PRs 69 to 73)
Software behaviour the owner directed. Rules authority stays with F18, F18A and F18B.
- One financing ledger; per-asset REPO (REPO closure default owner-approved 2026-12-03, see DESIGN-NOTES).
- Campaign ID plus character ID isolation of agreements, history and REPO flags.
- Months advance only when the GM presses the "Process next month" button. There is no real-time scheduler.
- Era defaults in software: Signal Lost financing is off until the GM enables it; Dead Zone banking and collection are off by default. Debts are never erased or converted on era change.
- **Proposed**: financed purchases are limited to one item per seller order (implementation limit, not a tabletop limit).
- **Proposed**: vehicles are financeable by default. This is a software choice and has not been ratified as a rule.
- All financing numbers (10% down, 25% combined debt cap, 10% flat charge, category terms) remain **Proposed**.

## 5. Blackbox OS player app decisions (owner-directed)
- Adding a character profile is the sign-in. There is no separate username, password or PIN.
- One device can hold several profiles.
- One sharing server (GM Command) serves both the Android app and the browser page.
- Offline queue: requests wait pending, and only the last GM-confirmed balance is displayed. Nothing mutates funds locally.
- Each character has a private link the GM can revoke.
- The small Android app bundles the player page.

## 6. Blackbox OS approved decisions D1 to D11 (owner-approved, 2026-12-03)
Full text: `docs/BLACKBOX-OS-APPROVED-DECISIONS.md` in https://github.com/Stormchyld2/Blackbox-GM-Command, mirrored in `Development/Software/SOFTWARE-RULES-RECONCILIATION-2026-12-03.md`. Summary: F17 is the single inventory engine; one SKU per product; shared resale/barter engine; reuse of the existing creator, sheet, maps and Dice Tray; shared Svelte/Vite build for Android and browser; Condition Rating widget retained with the canonical mechanic to be located, not invented; mandatory offline guardrail. Approval is not proof of implementation.

## 7. Mockup rulings (owner-directed, 2026-12-03)
- The creator uses the canonical seven-attribute model (STR, CON, DEX, INT, PER, WIL, PRE; 350 total). Mockups change the interface only, never the rules.
- Financial and inventory screens use only established rules and mechanics.
- The GM alone creates missions, including the Dead Zone board. Individual Dead Zone mission entries stay **Proposed**.
- Blackbox OS follows the calm guardrails look (no glow, calm palette).
- Follow the mockups as closely as possible without breaking the documented rules.

## Already present before this note
Seven-attribute canon, rolled D20 initiative, $2,500 default funds, age bands, and the other 2026-12-01 creation rulings are in DESIGN-NOTES ("Jason's creation rulings"). Financing, REPO, banking and reconciliation sections are in DESIGN-NOTES and the handoff.

## Addendum — later decisions of 2026-12-03 (Blackbox OS companion app)
All owner-directed by Jason. They govern the software, not tabletop rules; no rules text changed. Items marked Proposed are wording or defaults not yet ratified.

1. **Start and profiles.** The app opens to the home screen first. The character sheet is the sign-in and profile; creating or importing one creates the profile. A device holds several profiles, and the GM link attaches to the character. Creation works standalone and syncs to GM Command on first link, where the GM accepts or declines.
2. **Standalone sections:** Characters, Dice Tray, Notes, Settings.
3. **Missions and jobs.** Created by the GM only, including the Dead Zone board. Two optional weekly jobs by default, drawn from F26 and the sample boards (default is **Proposed**; individual Dead Zone entries remain Proposed).
4. **Mailbox.** Messages between characters arrive without GM approval unless the GM switches on a hold. Player-to-player mail stays hidden from the GM screen. No extra era delivery limits. Attachments can be viewed or saved to the phone. System notifications (orders, financial statements) are wanted; wording is written by the software thread and is **Proposed**.
5. **Maps.** Fog-of-war reveal only. Players can share their own map. Tokens and the tactical grid belong to GM Command only, not the companion app.
6. **Clues.** A player-facing clue type is wanted.
7. **Era switching.** The companion app shows the Dead Zone Suppliers interface only when the character sheet or GM Command says the selected character is in the Dead Zone era.
8. **Inventory engine.** Still being built by Jason; the F17-based engine is not yet delivered, and inventory features wait on it.
