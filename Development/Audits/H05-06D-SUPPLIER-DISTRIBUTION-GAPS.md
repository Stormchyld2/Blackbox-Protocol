# H05.06D — Supplier distribution gap register

Status: audit finding, 2026-12-02; implementation required. Approved scope in World/Setting/DEAD-ZONE-WORLD-EXPANSION.md: 15 existing chains, 78 settlements, 2–12 distinct chain branches per settlement; one master inventory per chain; local price and payment per settlement. No new brand approved.

Evidence: canonical repository main tree inspected; no dedicated supplier branch dataset identified. Website repository Stormchyld2/blackboxprotocol-ttrpg main is a placeholder; website-block-3 commit ca037dabf642bf50b55d4a047c64f9500fb80e0a contains dead-zone-suppliers.html blob 70f635e207eb72dba4f1527af519a164b132168c. Other listed website branches 1 and 2 lack that page. Website page has 15 supplier-name entries, five location options, no canonical DZ-SET IDs, no region filter. JS derives each location from the supplier name prefix, which cannot support chains outside founding settlements. Its item index uses displayed text rather than stable SKU. Intro uses outdated 10–15 years after Signal Lost phrasing. These are implementation gaps, not new canon.

| Founding settlement ID | Existing brands |
|---|---|
| DZ-SET-001 | Fenwick Supply; Fenwick Clinic Exchange; Fenwick Water Works |
| DZ-SET-002 | Alder Crossing Co-op; Alder Crossing Seed Exchange; Alder Crossing Preserves |
| DZ-SET-003 | Port Aldane Traders; Port Aldane Boat Yard; Port Aldane Cargo Exchange |
| DZ-SET-004 | Kestrel Bay Supply; Kestrel Bay Drying Sheds; Kestrel Bay Boat Workshop |
| DZ-SET-010 | Hollis Gap Trading Co.; Hollis Gap Hydro Workshop; Hollis Gap Pass Trading Post |

Coverage: 15 existing listings across 5 of 78 settlements; 73 lack branch listings in inspected website implementation. Approved branch range 156–936 worldwide. Retain the existing founding branches. At least 146 additional branches are needed if the existing 15 are retained and each remaining settlement receives at least two. Do not assume branch availability or canon until new allocations are reviewed. Supplier master inventories, local currency, prices, proprietors and restrictions remain separate 06E/DZ work.

## Remediation
1. Create a canonical data register with stable chain IDs and branch IDs; distinguish chain founding location from branch settlement. Allocate 2–12 distinct chains per settlement using 06B/06C evidence, preserving founding branches and all 15 names. Mark new allocations proposed until owner review.
2. Verify referential integrity and counts via GitHub Actions; reject duplicate chain/settlement pairs and unknown settlement IDs.
3. Integrate approved canonical data into website development branch; cascading region/settlement/branch filters; SKU-indexed search; no inference from name prefixes. Correct era phrasing to Dead Zone 2046 onward.
4. Verify inventory/price completeness in 06E. Do not treat structural supplier allocation as evidence of available stock or established logistics.

06D cannot close as passed until branch data exists and passes verification. No website changes made in this audit.
