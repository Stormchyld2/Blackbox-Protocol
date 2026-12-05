# Development instructions

Consult the foundation summary, Development/DESIGN-NOTES.md (combined design notes and decision register, including the Outstanding work list), existing rules and publication files before changes. Preserve approved decisions; do not duplicate mechanics or silently introduce unapproved rules. User retains final authority; detailed recommendations and audit resolutions may be developed under explicit delegation. Existing approved mechanics remain unless a documented correction is needed. Numerical defaults require playtesting; unresolved audit items are not completed rules. Keep tabletop independent, software offline-first, and public repository free of restricted third-party content. Audit reused code for compatibility, security and licensing. Document dependencies, probability, examples, tests and migrations. Maintain one authoritative source per mechanic. See Rules/Foundation/F01-GAME-IDENTITY.md for the twenty guardrails.

## Standing publication and artwork rule

Before creating or modifying any Blackbox Protocol publication, page layout, illustration, cover, table, icon, or other publication asset, read and follow [Publication & Artwork Standards](Resources/Publication-Standards/Approved-Book-Sizes.md). This is the authoritative visual and production reference for all rulebooks, expansions, and sourcebooks across all three eras. Preserve approved master templates and original logo assets; do not independently regenerate, distort, or redesign them. Keep manuscript text editable, apply the documented quality-control checklist, and do not treat pending production specifications as approved. Any deviation from approved visual standards requires explicit project-owner approval.

## Standing editorial rule — Claude-authored writing as the style guardrail

**Applies to every future Blackbox Protocol lore, corporate history, character biography, faction description, campaign scenario, and other narrative/documentation writing, including revisions to existing drafts.** Before drafting, inspect the relevant existing Claude-authored material in this repository and use its established prose as the primary editorial reference for voice, pacing, structure, specificity, and treatment of character motivations. Read the actual source, not a remembered summary. When authorship is unclear, use the project's approved narrative files as the reference and do not claim a particular passage was written by Claude without evidence.

Preserve continuity and approved canon, but also match the quality of the source prose: grounded human causality, credible institutional detail, historically plausible development, meaningful internal disagreement, and nuanced motives. Favor coherent narrative paragraphs over repetitive template language, generic corporate boilerplate, slogan-driven prose, or mechanical lists where storytelling is needed. Use headings and tables when they genuinely improve a reference document; do not let a checklist replace a developed explanation. Avoid recycled character names, accidental family connections, invented certainty, omniscient organizations, and treating ordinary commercial relationships as proof of conspiracy.

For each substantial narrative addition, check the result against the source writing and revise passages that sound generic, repetitive, thin, or tonally inconsistent **before committing**. Follow any more specific project editorial instructions and preserve player-facing versus GM-only information boundaries. This is a standing rule; the user does not need to repeat it.

## Standing guardrail — Simplicity and scope control

**Creator-approved, 2026-12-02. Applies to all development, worldbuilding, writing, auditing, testing, and software implementation.** Accomplish the objective using the simplest reliable method. Do not create additional work merely to demonstrate thoroughness.

1. Stay within the requested scope and acceptance criteria.
2. Reuse existing systems, rules, documents, workflows, and infrastructure whenever sufficient.
3. Correct actual problems; do not introduce frameworks, registers, classifications, or procedures for hypothetical problems.
4. Verify what matters. Do not repeat successful audits without relevant changes, evidence of a problem, or an explicit verification requirement.
5. Minimize documentation overhead. Record necessary decisions and results in existing authoritative sources rather than duplicating them.
6. Maintain forward momentum. Do not split straightforward work into unnecessary blocks or approval stages.
7. Recognize completion. Once acceptance criteria are satisfied and verified, close the task and move on.
8. Preserve correctness, security, established canon, and functional reliability. Simplicity is not permission to skip necessary safeguards.
9. Resolve routine implementation decisions independently within delegated authority. Preserve creator approval for actual canon or scope decisions.
10. Before introducing additional complexity, establish why it is necessary to the requested objective.

Before expanding a task, check whether the expansion is necessary, whether an existing solution suffices, whether it addresses an actual problem, whether a simpler reliable approach exists, and whether it delays completion unnecessarily. If the complexity cannot be justified, omit it.

**Build what is needed. Fix what is broken. Verify what matters. Finish and move on.**

## Standing rule — canonical gameplay authority across repositories (2026-12-03)
Owner directive: all Blackbox Protocol rules, mechanics, gameplay procedures, formulas, numerical defaults and approvals belong in this repository, including those discovered in GM Command, Blackbox OS, Character Creator, marketplace, website, dice tray or other companion software. Before implementing or changing a gameplay rule elsewhere, locate its owning canonical source and record approved changes here. Software-only interfaces and technical constraints do not become tabletop rules. Preserve proposed/unresolved status and approval provenance; never infer approval from implemented code or passing tests. For handbook authoring, use this repository alone for rule text, cross-referencing owning documents rather than duplicating rules. When external software and canonical rules differ, record the discrepancy here and reconcile software to canon; do not silently promote its behavior. Keep tabletop playable without software.

## Standing guardrail — definitive inventory catalogues (2026-12-05)
Owner directive: exactly two authoritative game inventory catalogues exist: `World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json` for Core and Signal Lost, and `data/dead-zone/DEAD-ZONE-CATALOGUE.json` for Dead Zone. All rules, publications, GM Command, Blackbox OS, website and companion software must use these exclusively for inventory reference data. Select by campaign/character era automatically. Each catalogue is self-contained; shared SKU identities must remain consistent. Legacy catalogues, expansion drafts and R7–R10 overlays are historical provenance only, not alternate runtime sources. Make future inventory corrections/additions in the relevant definitive catalogue; do not introduce another authoritative catalogue. Bundled offline copies and filtered public projections are derived artifacts, not independent authorities. Preserve proposed/review status, GM authorization, private information boundaries and unknown values; definitive reference authority does not imply automatic release, stock, prices or checkout approval. Campaign stock, ownership, custody and transactions remain GM-authoritative and separate from reference data.
