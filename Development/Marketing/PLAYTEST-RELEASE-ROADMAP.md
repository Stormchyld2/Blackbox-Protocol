# Minimum Viable Playtest Package (MVPP)

Date: 2026-12-03
Status: User-directed release objectives; proposed implementation details require review.

## Required deliverables
- Quickstart PDF: 10–20 pages of canonical core rules sufficient for a first session.
- Character Creator: standalone build or Svelte/Vite web demo with clean five-page character sheet PDF export.
- Brief README / Quick-Start Guide: installation, local-network connection for hybrid/digital play, feedback instructions.
- Complete and deploy the official website as primary landing page, with verified Windows/Android downloads and GitHub links.
- Launch a free Itch.io project page for the Blackbox Protocol Playtest Packet.

## Proposed additions
Four pregenerated characters, one introductory adventure, GM reference materials, structured feedback form, release ZIP and known-issues list. Keep tabletop play independent of software. Proposed Quickstart allocation (20 pages): welcome 1, core mechanics 2, attributes/skills 2, character creation 2, combat 3, conditions/recovery 2, investigation 1, equipment 1, adventure 4, quick reference 2. Pregenerated sheets separate.

## Proposed work blocks
- MV01: Quickstart rules — extract canonical rules, author, format, reconcile.
- MV02: Playable content — pregens, adventure, GM references.
- MV03: Character Creator — validate generation and five-page PDF export.
- MV04: Digital tools — verify GM Command, Blackbox OS, offline LAN; do not block standalone tabletop play on unfinished optional tools.
- MV05: Documentation and packaging — README, feedback, release archive.
- MV06: Website — landing page, verified downloads, repository links.
- MV07: Release verification — fresh installation, offline testing, rules reconciliation and package validation.
- MV08: Itch.io — free public playtest page and release.

## Release guardrails
Follow Development/Marketing/GUARDRAILS.md. Do not advertise unfinished functionality as available. No mandatory accounts, subscriptions or remote services for core play. Keep scope minimal; do not duplicate canonical rules in ways that create conflicting sources of truth. Audit actual repository/build/site status before assigning completion percentages. The stated remaining 40% of website work is a planning estimate, not a verified audit result. Publication and external account setup are not completed by this roadmap.
