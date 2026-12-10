import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const py = (f) => JSON.parse(execFileSync('python3', ['-I', `tools/integrity/${f}`], { encoding: 'utf8' }));
const f22d = readFileSync('Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md', 'utf8');
const f22f = readFileSync('Rules/World-Systems/F22F-Facility-Service-Capacity.md', 'utf8');
const f22c = readFileSync('Rules/World-Systems/F22C-Property-Maintenance-and-Deterioration.md', 'utf8');
const f22g = readFileSync('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const cls = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} |`)).split('|')[6].trim();

test('D1: electrical items lead by G-071, SL-G-011 or DZ-G-047; excavation is general labor under the lead', () => {
  const c = py('construction_crew.py');
  for (const k of ['small power installation', 'power wiring run']) {
    assert.match(c.infrastructure[k].leadCompetency, /G-071.*DZ-G-047.*SL-G-011/);
    assert.doesNotMatch(c.infrastructure[k].leadCompetency, /G-043/);
  }
  assert.match(f22d, /Excavation and grading are general labor under the designated lead/);
  assert.match(f22d, /DZ-G-019 Manual well maintenance \(well\), DZ-G-022 Composting sanitation \(latrine pit\) and DZ-G-053 Community road maintenance/);
});

test('D2: generic classes are the Dead Zone base with era factors and ladder crews; wall hours declared once; conflicts reported', () => {
  const m = py('size_class_reconcile.py');
  const exp = { Small: [['16', 3, 2], ['28', 4, 2], ['40', 4, 2]], Medium: [['164', 6, 4], ['280', 6, 4], ['400', 6, 4]], Large: [['820', 7, 6], ['1400', 8, 8], ['2000', 8, 8]], Major: [['3280', 9, 12], ['5600', 9, 12], ['8000', 9, 12]] };
  for (const [k, rows] of Object.entries(exp)) ['Core', 'Signal Lost', 'Dead Zone'].forEach((era, i) => {
    const r = m.genericEra[k][era];
    assert.deepEqual([r.hours, r.scale, r.crew], rows[i], `${k} ${era}`);
  });
  assert.match(f22d, /declared once\*\*, before work begins/);
  assert.match(f22d, /no crew above 20 exists/);
  assert.match(f22d, /DESIGN-NOTES 7\.4 prints crew 6, 12 and 30/);
  assert.match(cls('RF-44'), /^Closed \(D2/); assert.match(cls('RF-45'), /^Closed \(D2/); assert.match(cls('RF-47'), /^Closed \(D2/); assert.match(f22d, /superseded; the 7\.4 text is not edited|the 7\.4 figure is superseded/);
});

test('D3: closed utility list, need table, demand for the six rated services only; zero capacity only for needed utilities', () => {
  const d = py('facility_capacity.py').d3;
  assert.deepEqual(d.utilities, ['water', 'sanitation', 'power']);
  assert.deepEqual(Object.keys(d.ratedServices), ['water', 'sanitation', 'food', 'healthcare', 'education', 'workshops']);
  assert.deepEqual(d.examples.population50, { water: '5', sanitation: '5', food: '5' });
  assert.equal(d.examples.educationStudents20, '4');
  assert.deepEqual(d.examples.noDemand, ['storage', 'power', 'livestock', 'residential', 'transport']);
  assert.equal(d.examples.clinicNoWaterOperational, '0');
  assert.equal(d.examples.clinicWithUtilities, '4');
  assert.deepEqual(d.examples.storageNeeds, []);
  assert.match(f22f, /Utilities are exactly \*\*water, sanitation and power\*\*/);
  for (const id of ['RF-49', 'RF-53', 'RF-54']) assert.match(cls(id), /^Closed \(D3/);
});

test('D4: exception stated; warehouse storage corrected to 32 by the approved method; RF-50 closed', () => {
  assert.match(f22f, /Explicit minimum-one-unit exception \(D4, approved 2026-12-09\)/);
  assert.match(f22f, /\| warehouse \| 3000 \| storage 32; transport 1 \|/);
  const w = py('facility_capacity.py');
  assert.equal(w.facilities.warehouse.functions.storage.installedUnits, '32');
  assert.equal(w.areaAllocation.warehouse.percentOfArea, '100.0');
  assert.match(cls('RF-50'), /^Closed \(D4/);
});

test('D5: depreciation funds renovation, upkeep funds routine maintenance, life assumes full maintenance; RF-58 closed; no rent changes', () => {
  assert.match(f22c, /Depreciation funds renovation\.\*\*/);
  assert.match(f22c, /The service life assumes full required maintenance\./);
  assert.match(f22g, /depreciation \(value ÷ service life\) funds renovation and replacement; upkeep funds routine maintenance/);
  assert.match(cls('RF-58'), /^Closed \(D5/);
  const rent = py('rent_reference_review.py');
  assert.ok(JSON.stringify(rent).includes('68.6'));
});

test('register after the sprint closures: no blocking findings (RF-47 and RF-50 closed)', () => {
  const b = rf.split('\n').filter((l) => /^\| RF-\d{2,3} /.test(l) && l.split('|')[6].trim().startsWith('Blocking')).map((l) => l.split('|')[1].trim());
  assert.deepEqual(b, []);
});

test('Block 3: ordinary construction, property and utilities are short standard procedures with the detail marked optional', () => {
  assert.match(f22d, /## 7\. Block 3: ordinary construction at the table/);
  assert.match(f22d, /No wage, crew-mix, productivity or site-factor arithmetic is done at the table/);
  assert.match(f22c, /does no routine property bookkeeping: no maintenance ledger, no annual hours, no household maintenance budget, no depreciation or reserve/);
  assert.match(f22f, /\*\*Available\*\* \(normal operation\), \*\*Limited\*\*.*\*\*Unavailable\*\*/);
  assert.match(f22f, /A storage building needs no staff and no calculation/);
  assert.match(f22g, /## 17\. Block 3: valuation and rent are optional detail/);
  assert.ok(f22c.trim().split('\n').some((l) => l.startsWith('## 7. Eras')) && f22c.indexOf('## 6d.') < f22c.indexOf('## 7. Eras'));
});

test('Block 4: crafting, buying, scavenging and resupply have short standard procedures that keep eras distinct', () => {
  const f21 = readFileSync('Mechanics/Crafting-and-Construction/F21-Crafting-and-Manufacturing.md', 'utf8');
  const f18 = readFileSync('Rules/World-Systems/F18-Economics-and-Trade.md', 'utf8');
  const f17 = readFileSync('Rules/World-Systems/F17-Equipment-and-Inventory.md', 'utf8');
  assert.match(f21, /Routine work \(no roll\)/);
  assert.match(f21, /Important work \(one D100\)/);
  assert.match(f21, /competency, the tools and the materials/);
  assert.match(f18, /Common \(C\) items are simply available/);
  const sl = f18.split('\n').find((l) => l.includes('**Eras stay distinct.**'));
  // governing sources: F18 Markets and value (mixed currency and exchange where accepted), F18 compensation (currency, goods, services or combinations), F18A starting funds in the accepted currency, F18C scope (prices in dollars)
  assert.match(f18, /Signal Lost permits mixed currency and exchange where accepted/);
  assert.match(f18, /Signal Lost currency, goods, services or combinations/);
  assert.match(sl, /Signal Lost: market prices, limits and the F18C procedure are quoted in dollars, while payment may be any accepted currency, goods, services or an agreed combination/);
  assert.doesNotMatch(sl, /Signal Lost: dollars only/); // the bare statement contradicted the approved mixed-currency and barter rules
  assert.match(sl, /write one market state word per market and category/);
  assert.match(f18, /Dead Zone: local barter or labor/);
  assert.match(f18, /one Scavenging check \(PER\) per site/);
  assert.match(f17, /Track the things that drive decisions: weapons and armor with their condition step, ammunition/);
  assert.match(f17, /GM Command and Blackbox OS may automate this but are never required/);
});

test('Block 5: survival and equipment procedures keep the approved deprivation consequences and distinguish the eras', () => {
  const f20 = readFileSync('Rules/World-Systems/F20-Survival-and-Resources.md', 'utf8');
  const f17 = readFileSync('Rules/World-Systems/F17-Equipment-and-Inventory.md', 'utf8');
  const b5 = f20.split('## Block 5: survival at the table')[1];
  assert.ok(b5, 'Block 5 section exists');
  // Block 6: the Standard summary now points to the approved DESIGN-NOTES 7.3 lookup (RF-102)
  assert.match(f20, /half a ration or more counts as supplied/);
  assert.match(f20, /thresholds water 2\/3\/5 days and food 4\/7\/21 days; flat 5 stamina per unmet category per day/);
  assert.doesNotMatch(f20, /half to less than full adds one and costs 3 stamina/);
  assert.match(b5, /At each day boundary subtract one day of food and one of water/);
  assert.match(b5, /run the deprivation lookup above once for that category and day/);
  assert.match(b5, /Routine\*: the character is qualified[^.]*no roll/);
  for (const era of ['Core', 'Signal Lost', 'Dead Zone']) assert.match(b5, new RegExp(`\\*${era}:\\*`));
  assert.match(b5, /Dead Zone:\* days of food and water are always tracked/);
  assert.match(b5, /Core:\* ordinary food, water, shelter and services are covered by the lifestyle/);
  assert.match(f17, /One record per item/);
  for (const keep of ['ammunition spent', 'weapon and armor condition', 'medical supplies', 'fuel', 'power sources', 'valuable materials']) assert.ok(f17.includes(keep), keep);
});

const b6 = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/block6_scenarios.py'], { encoding: 'utf8' }));
const b6md = execFileSync('python3', ['-I', 'tools/integrity/block6_scenarios.py', '--markdown'], { encoding: 'utf8' }).trim();
const b6doc = readFileSync('Development/Audits/BLOCK6-INTEGRATION-2026-12-09.md', 'utf8');

test('Block 6: Core scenario spends and updates correctly', () => {
  assert.equal(b6.core.state.cash, '$463.01');
  assert.equal(b6.core.state.bank, '$2900');
  assert.equal(b6.core.state['water counter'], 1);
  assert.deepEqual([b6.core.rolls, b6.core.calcs, b6.core.lookups, b6.core.records_n, b6.core.gm_decisions], [1, 10, 5, 6, 3]);
  assert.ok(b6.core.log.some(([, t]) => t.includes('900') && t.includes('2900')));
  assert.ok(b6.core.log.some(([, t]) => t.includes('capacity 0')));
});

test('Block 6: Signal Lost prices in dollars, applies the market factor once, pays in cash or barter', () => {
  assert.equal(b6.signalLost.state.cash, '$353.76');
  assert.ok(b6.signalLost.log.some(([, t]) => t.includes('3699 cents x 1.25') && t.includes('4624 cents')));
  assert.ok(b6.signalLost.log.some(([s]) => s.startsWith('Barter')));
  assert.deepEqual([b6.signalLost.rolls, b6.signalLost.calcs, b6.signalLost.lookups, b6.signalLost.records_n, b6.signalLost.gm_decisions], [2, 6, 6, 6, 5]);
});

test('Block 6: Dead Zone carries by band, counts deprivation by the Standard lookup, builds in stages', () => {
  assert.equal(b6.deadZone.state['water counter'], 2);
  assert.equal(b6.deadZone.state['house days'], '31.2');
  const t = b6.deadZone.log.map(([, x]) => x).join('\n');
  assert.match(t, /C = 33\.07 lb/);
  assert.match(t, /C' = 34\.72 lb/);
  assert.match(t, /Unencumbered/);
  assert.match(t, /counter 2 \(Deprived\)/);
  assert.match(t, /scale 8, crew 8/);
  assert.match(t, /services D100 94 failure/);
  assert.deepEqual([b6.deadZone.rolls, b6.deadZone.calcs, b6.deadZone.lookups, b6.deadZone.records_n, b6.deadZone.gm_decisions], [7, 6, 5, 8, 5]);
  for (const e of [b6.core, b6.signalLost, b6.deadZone]) assert.equal(e.software, false);
});

test('Block 6: report embeds the executed scenarios and records the closed F20 finding and the open ration-mass gap; canonical text unchanged by it', () => {
  assert.ok(b6doc.includes(b6md));
  assert.match(b6doc, /\| Closed \| F20 Standard half-ration/);
  assert.match(b6doc, /RF-103/);
  assert.match(b6doc, /Status: \*\*noncanonical verification report/);
  const f20 = readFileSync('Rules/World-Systems/F20-Survival-and-Resources.md', 'utf8');
  assert.match(f20, /DESIGN-NOTES 7\.3 governs daily deprivation/);
});

test('Block 6 correction: Standard deprivation is stated once, identically, in F20, GM-09 and F28, and matches the DESIGN-NOTES 7.3 lookup', () => {
  const dn = readFileSync('Development/DESIGN-NOTES.md', 'utf8');
  assert.match(dn, /half a ration or more counts as supplied\); every 4 consecutive fully supplied days remove 1 counted day; thresholds are the table above; flat 5 stamina per unmet category per day/);
  const gm9 = readFileSync('Resources/GM-Support/GM-09-SURVIVAL-AND-RESOURCES-REFERENCE.md', 'utf8');
  const f28 = readFileSync('Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md', 'utf8');
  const f20 = readFileSync('Rules/World-Systems/F20-Survival-and-Resources.md', 'utf8');
  for (const [name, t] of [['F20', f20], ['GM-09', gm9], ['F28', f28]]) {
    assert.doesNotMatch(t, /8\/14\/42|4\/6\/10|half to less than full adds one|half-to-less-than-full demand adds one/, name);
    assert.match(t, /half a ration or more counts as supplied/, name);
    assert.match(t, /flat 5 stamina per unmet category per day/, name);
  }
  assert.match(f20, /Advanced\/Simulation retain fractional accounting/);
  const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
  assert.match(rf, /\| RF-102 \|[^\n]*\| Closed \(Block 6, 2026-12-09\) \|/);
});

test('Block 6: Advanced load counts carried food and water by existing catalogue masses only; the missing ration mass is a recorded gap', () => {
  const enc = readFileSync('Mechanics/Equipment-and-Economy/F17' + 'A-Carry-Capacity-and-Encumbrance.md', 'utf8');
  assert.match(enc, /Carried food and water count toward Advanced and Simulation load/);
  assert.match(enc, /using only existing approved mass values/);
  assert.match(enc, /No food ration-unit mass is defined/);
  assert.match(enc, /the GM does not invent one/);
  assert.match(enc, /Standard is unchanged: it counts items, not pounds/);
  const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
  assert.match(rf, /\| RF-103 \|[^\n]*\| Nonblocking, deferred \|/);
  const cat = JSON.parse(readFileSync('World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json', 'utf8')).products;
  const m = Object.fromEntries(cat.map((p) => [p.id, p.weight_oz]));
  assert.equal(m['SKU-EQ-077'], 32);
  assert.equal(m['EXP-0650'], 17);
  assert.ok(!cat.some((p) => /ration unit/i.test(p.name || '')), 'no ration-unit mass record exists');
});

const rd = (p) => readFileSync(p, 'utf8');
const F18T = rd('Rules/World-Systems/F18-Economics-and-Trade.md');
const F20T = rd('Rules/World-Systems/F20-Survival-and-Resources.md');
const F22DT = rd('Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md');

test('Post-simplification P2: market access has three outcomes, adds no roll, and rests on the six existing availability steps', () => {
  const av = rd('Rules/World-Systems/F17' + 'D-Availability-Codes-and-Era-Access.md');
  for (let i = 1; i <= 6; i++) assert.ok(av.includes(`\n${i}. `), `availability step ${i}`);
  const s = F18T.split('**Availability outcome')[1].split('- **Signal Lost Code R.**')[0];
  for (const w of ['*Obtainable*', '*Conditional*', '*Not obtainable now*']) assert.ok(s.includes(w), w);
  assert.match(s, /No additional roll, procedure, wealth statistic or value is added/);
  assert.match(s, /record a non-transaction \(no funds deducted, no goods created, no confiscation\)/);
  assert.match(s, /which stays authoritative/);
});

test('Post-simplification P6: Code R is organization/GM controlled and holds per seller and item category', () => {
  const s = F18T.split('- **Signal Lost Code R.**')[1].split('- **Selling.**')[0];
  assert.match(s, /controlling organization or seller sets the Restricted condition/);
  assert.match(s, /no roll or permission statistic/);
  assert.match(s, /holds for that \*\*seller and that item category\*\*/);
  assert.match(s, /not access to every seller or every category/);
  assert.match(s, /changes or revokes the authorization/);
  assert.match(s, /narrower restriction/);
  assert.match(F18T, /Signal Lost: market prices, limits and the F18C procedure are quoted in dollars/);
  assert.match(F18T, /Dead Zone: local barter or labor, both sides agreed, no universal valuation; BVU is used only where a price is stated/);
});

test('Post-simplification P4: days of supply is a derived view of F17 stock, never a second ledger', () => {
  const s = F20T.split('6. **Keeping the days-of-supply number.**')[1].split('Paper play needs only')[0];
  assert.match(s, /never a second ledger/);
  assert.match(s, /physical stock is owned by F17/);
  assert.match(s, /\(b\) Resupply and transfers change the F17 stock once/);
  assert.match(s, /\(c\) A change in group size recalculates days remaining from the same stock/);
  assert.match(s, /\(d\) Under the approved Standard deprivation procedure \(DESIGN-NOTES 7\.3\), half a ration or more counts as supplied/);
  assert.match(s, /Advanced and Simulation keep their F17 lots and fractional accounting/);
  assert.match(s, /F19 travel consumption stays a declared supply cost/);
});

test('Post-simplification P5: a failed construction stage keeps spent resources, is degraded and not completed, and cannot bypass completion', () => {
  const s = F22DT.split('**Default for a failed stage**')[1].split('*Stage status and building condition are different records.*')[0];
  assert.match(s, /an announced consequence always wins/);
  assert.match(s, /\(1\) time and materials already spent remain spent/);
  assert.match(s, /\(2\) the stage is recorded \*\*Failed \/ Pending Rework\*\*/);
  assert.doesNotMatch(s, /degraded/i, 'stage status never uses the building-condition word');
  assert.match(s, /\(3\) work may continue[^;]*without automatically repeating the failed check, subject to existing completion requirements/);
  assert.match(s, /\(4\) the group may \*\*redo that stage\*\* as a new attempt, paying its applicable time and material costs again/);
  assert.match(s, /\(5\) the stage is \*\*unusable\*\* or \*\*destroyed\*\* only when an existing authoritative rule requires it, when that result was announced beforehand, or on a natural 100/);
  assert.match(s, /A Failed \/ Pending Rework stage does not count as a successfully completed stage/);
  assert.match(s, /function of F22F only when every required stage has succeeded/);
  assert.match(s, /adds no number and bypasses no competency gate/);
  // the F22C building-condition criteria are untouched and the conflict is reported, not resolved by editing F22C
  const f22c = rd('Rules/World-Systems/F22C-Property-Maintenance-and-Deterioration.md');
  assert.match(f22c, /\| Degraded \| enclosure or services damaged or lost; foundation and structure sound \| half capacity/);
  assert.match(f22c, /\| Unusable \| the foundation or the structure is damaged but still stands \| capacity 0/);
  const sep = F22DT.split('*Stage status and building condition are different records.*')[1].split('\n')[0];
  assert.match(sep, /\*\*Degraded\*\* is reserved for the F22C building-condition classification/);
  assert.match(sep, /F22C's Unusable and Destroyed classifications are unchanged/);
  assert.match(sep, /A stage status never sets a building condition by itself/);
  assert.doesNotMatch(F22DT, /Reported conflict with F22C/);
  assert.match(rd('Mechanics/Crafting-and-Construction/F21-Crafting-and-Manufacturing.md'), /follows the F22D 7 default \(spent time and materials stay spent, stage recorded Failed \/ Pending Rework and not completed, redo allowed\)/);
  // repairs keep the existing rework rule
  assert.match(rd('Mechanics/Crafting-and-Construction/F21-Crafting-and-Manufacturing.md'), /failure means rework \(declared extra time and materials, usable work kept\)/);
});

test('Post-simplification P7 and RF-103: sheet note names the three missing categories; RF-103 lists exact catalogue entries and assigns no mass', () => {
  const sh = rd('Resources/Character-Sheets/FIVE-PAGE-SHEET-STRUCTURE.md');
  assert.match(sh, /\*\*medical supplies, fuel and power, and valuable materials\*\*/);
  assert.match(sh, /F17 stays the authority for tracked items/);
  assert.match(sh, /no sheet, software or character-creation mechanic is changed/);
  const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md').split('\n').find((l) => l.startsWith('| RF-103 |'));
  for (const w of ['SKU-EQ-077', 'SKU-EQ-078', 'EXP-0650', 'EXP-0651', 'no food ration-unit mass and no food conversion factor']) assert.ok(rf.includes(w), w);
  const cat = JSON.parse(rd('World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json')).products;
  const m = Object.fromEntries(cat.map((p) => [p.id, p.weight_oz]));
  assert.deepEqual([m['SKU-EQ-077'], m['SKU-EQ-078'], m['EXP-0650'], m['EXP-0651']], [32, 192, 17, 34]);
});

test('RF-103 editorial: packages count once at gross catalogue mass, days of supply is never a mass formula, partial packages keep their mass; water planning unit derives no mass', () => {
  const enc = rd('Mechanics/Equipment-and-Economy/F17' + 'A-Carry-Capacity-and-Encumbrance.md');
  assert.match(enc, /\(a\) a carried package counts \*\*once at its existing gross catalogue mass\*\*/);
  assert.match(enc, /\(b\) Days of supply \(F20\) is \*\*never used as a mass-conversion formula\*\*/);
  assert.match(enc, /\(c\) A \*\*partly consumed package keeps its catalogue mass for encumbrance until it is empty\*\*/);
  assert.match(enc, /never meal by meal/);
  assert.match(enc, /\(d\) \*\*Water mass \(author-approved 2026-12-10\)\.\*\* Carried water counts/);
  const f20 = rd('Rules/World-Systems/F20-Survival-and-Resources.md');
  const w = f20.split('7. **Water planning unit')[1].split('Paper play needs only')[0];
  assert.match(w, /one US quart of water is one water ration unit/);
  assert.match(w, /changes no demand, doubling rule, deprivation threshold or consumption rule; its one mass use is/);
  assert.match(w, /not a claim about physiological requirement/);
  // the unit maps the catalogue containers exactly: quart bottle 1, 32 fl oz 1, 16 fl oz one half, five-gallon jug 20 quarts
  assert.equal(5 * 4, 20);
  const cat = JSON.parse(rd('World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json')).products;
  const by = Object.fromEntries(cat.map((p) => [p.id, p]));
  assert.match(by['SKU-EQ-072'].package, /one-quart/);
  assert.match(by['SKU-EQ-073'].package, /five-gallon/);
  assert.match(by['EXP-0650'].package, /16 fl oz/);
  assert.match(by['EXP-0651'].package, /32 fl oz/);
  // approved masses and deprivation thresholds are untouched, and no ration mass was assigned
  assert.deepEqual([by['SKU-EQ-077'].weight_oz, by['SKU-EQ-078'].weight_oz, by['EXP-0650'].weight_oz, by['EXP-0651'].weight_oz], [32, 192, 17, 34]);
  assert.ok(cat.every((p) => !p.resource_conversion), 'no ration conversion assigned');
  assert.match(f20, /thresholds water 2\/3\/5 days and food 4\/7\/21 days/);
  const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md').split('\n').find((l) => l.startsWith('| RF-103 |'));
  for (const w2 of ['C1', 'C2', 'C4', 'C5', 'deferred', 'unapproved until verified individually', 'DZ-LOCAL-158']) assert.ok(rf.includes(w2), w2);
  assert.ok(rf.endsWith('| Nonblocking, deferred |'));
});

test('RF-104: the animal-water realism review is a nonblocking finding and the F19A values stay unchanged', () => {
  const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md').split('\n').find((l) => l.startsWith('| RF-104 |'));
  assert.ok(rf && rf.endsWith('| Nonblocking, deferred |'));
  assert.match(rf, /no new value assigned/);
  assert.match(rd('Rules/World-Systems/F19A-Mounts-and-Animal-Travel.md'), /needs \*\*4 food ration units and 4 water ration units per day\*\* \(a person needs 1 of each, F20\)/);
});
