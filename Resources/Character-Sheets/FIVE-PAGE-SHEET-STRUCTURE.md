# Five-page character sheet — approved structure

Status: **Recovered from the 2026-12-01 Character Creator planning discussions and recorded here by the creator's direction on 2026-12-06.** The original visual mockup was not recovered. This structure is the authorized organizational basis for the Quick Start sheets and for any later Character Creator sheet. Field lists are organizational guidance; every mechanical field, term and calculation is verified against current canonical rules. Final graphical styling is refined separately and does not block playtesting.

| Page | Title | Contents |
|---|---|---|
| 1 | Primary character sheet | Identification; attributes; skills; derived statistics; Resolve; conditions and Condition Rating; initiative; other frequently referenced statistics |
| 2 | Competencies & advancement | Competencies and levels; specializations; occupation-related competencies and benefits; training; advancement; progression records. Reconcile against the merged F28 matrix and authoritative advancement rules |
| 3 | Equipment & combat | Carried equipment; weapons; armor; ammunition; equipment condition; carrying capacity; total carried weight; combat statistics and references. Pounds and ounces throughout |
| 4 | Finances & resources | Cash; bank balance; monthly net income; living expenses; debt balances and payments; remaining monthly income; other obligations; notes. Core economic mechanics for the Quick Start |
| 5 | Character dossier | Detailed identity; personal background; languages; character history; relevant personal information; narrative notes |

**Tracking-field note (2026-12-09, author-approved).** F17 stays the authority for tracked items. Page 3 names weapons, armor, ammunition, equipment condition, carrying capacity and total carried weight; it does not yet name three F17 tracked categories: **medical supplies, fuel and power, and valuable materials**. They currently fall under "carried equipment". A later sheet revision adds labels for them; no sheet, software or character-creation mechanic is changed by this note.

Approved placements: Resolve, conditions and initiative on page 1; cash, bank balances and debts on page 4; identity prompts and languages on page 5.

## Implementation notes (2026-12-06)

- Generator: `tools/sheets/generate_quickstart.py` writes one blank sheet and the six pregenerated sheets to `Resources/Character-Sheets/Quick-Start/`. The three-page `character-sheet.html` stays until the replacement has been verified.
- **Condition Rating (retired 2026-12-06, N-011).** The page-1 list above names it historically; there is no such field. See `Development/Audits/CONDITION-FUNCTIONAL-COVERAGE-2026-12-06.md`. Earlier note: `Rules/GLOSSARY-AND-RULES-INDEX.md` records the numerical Condition Rating rule as unresolved (no canonical source or approval found). The sheet therefore provides the canonical injury and condition record (severity, penalty, minimum rest), deprivation counters and per-item equipment condition (usable, degraded, unusable), and invents no rating number. Add the field when the owner source is approved.
- **Resolve** is the optional F28A module (Proposed, 0–3). Its box is on page 1 and labeled optional.
- Pregenerated sheet masses use the heaviest catalogue model of each kit item (the catalogue holds several models for some items); this is a sheet convention, stated on the sheet.
- Pregenerated finances: Core $2,500 total accessible funds (F18); income, lifestyle and debts are GM-set before play.
- Pregenerated languages and specializations are left blank because the pregenerated character document records neither.
