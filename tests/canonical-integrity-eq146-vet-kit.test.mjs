// DR-17: EQ-146 Veterinary field kit, one bundled record, added once to the O-080 kit. Independent arithmetic, not the tool's.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';

const rd = (p) => readFileSync(p, 'utf8');
const J = (p) => JSON.parse(rd(p));
const rec = J('World/Equipment-and-Commerce/EQ-146-VETERINARY-FIELD-KIT.json');
const cat = rd('World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md');
const inv = J('World/Equipment-and-Commerce/STARTING-INVENTORIES.json').byOccupation;
const invMd = rd('World/Equipment-and-Commerce/STARTING-INVENTORIES.md');
const rows = cat.split('\n').filter((l) => /^\| EQ-\d{3} \|/.test(l));

test('EQ-146 identifier is unique and the catalogue row is complete and unpriced', () => {
  const ids = rows.map((l) => l.split('|')[1].trim());
  assert.equal(ids.filter((i) => i === 'EQ-146').length, 1);
  assert.ok(ids.includes('EQ-145'));
  const cells = rows.find((l) => l.startsWith('| EQ-146 |')).split('|').map((x) => x.trim());
  assert.equal(cells[2], 'Veterinary field kit');
  assert.equal(cells[4], 'C/C/C');
  assert.equal(cells[5], '3 lb 12 oz');
  assert.equal(cells[6], 'unset');
  assert.match(cells[7], /Provisional: mass and labor hours are assumptions/);
  assert.match(cat, /146 archetypes \(EQ-001 to EQ-145 and the bundled EQ-146/);
});

test('bundled composition: four components, 60 oz and 9 h are sums, none is a purchasable product', () => {
  const names = rec.components.map((c) => c.item);
  assert.deepEqual(names, ['halter and lead', 'hoof pick and trimming nippers', 'large-animal dosing syringe and drench tube', 'examination gloves (consumable, 10 pairs)']);
  assert.equal(rec.components.reduce((a, c) => a + Number(c.weightOz), 0), 24 + 16 + 10 + 10);
  assert.equal(rec.components.reduce((a, c) => a + Number(c.laborHours), 0), 2 + 3 + 3 + 1);
  assert.equal(Number(rec.weightOz), 60);
  assert.equal(Number(rec.laborHours), 9);
  assert.equal(rec.componentsPurchasableSeparately, false);
  assert.equal(rec.purchasableUnit, 'one kit');
  for (const c of rec.components) assert.equal(c.catalogueProduct, false);
  for (const w of ['halter', 'hoof pick', 'dosing syringe', 'examination gloves']) {
    assert.equal(rows.filter((l) => new RegExp(w, 'i').test(l) && !l.startsWith('| EQ-146 |')).length, 0, w);
    if (w === 'examination gloves') continue; // an unrelated existing market product carries that phrase
    for (const f of ['World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json', 'World/Equipment-and-Commerce/MARKET-PRODUCTS.json']) {
      try { assert.ok(!new RegExp(w, 'i').test(rd(f)), `${w} in ${f}`); } catch (e) { if (e.code === 'ENOENT') continue; throw e; }
    }
  }
});

test('valuation: 52 + 9 x 5/8 = 57.625, shown 57.62; dollar price unset; mass and hours are provisional assumptions', () => {
  assert.ok(Math.abs(9 * 5 / 8 - 5.625) < 1e-12);
  assert.equal(rec.dzBVU, '5.62');
  assert.equal(rec.o080Kit.baseBVU, '52');
  assert.equal(rec.o080Kit.kitBVU, '57.62');
  assert.equal(rec.dollarPrice, null);
  assert.match(rec.dollarPriceStatus, /^unset/);
  assert.match(rec.weightStatus, /^provisional assumption/);
  assert.match(rec.laborHoursStatus, /^provisional assumption/);
  assert.match(rec.dzBVUMethod, /no dollar conversion/);
  const fresh = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/dz_kits.py', '--kits'], { encoding: 'utf8' }));
  assert.equal(fresh['O-080'].total, '57.62');
});

test('O-080 carries EQ-146 exactly once with its original contents; no other kit changed', () => {
  const k = inv['O-080'];
  assert.deepEqual(k.items.slice(0, 8), ['EQ-072', 'EQ-026', 'EQ-087', 'EQ-055', 'EQ-060', 'EQ-065', 'EQ-064', 'EQ-045']);
  assert.equal(k.items.filter((i) => i === 'EQ-146').length, 1);
  assert.equal(k.items.length, 9);
  assert.deepEqual(Object.entries(inv).filter(([, o]) => o.items.includes('EQ-146')).map(([id]) => id), ['O-080']);
  assert.equal(k.referenceTotals.ordinary.weightOz, 198 + 60);
  assert.equal(k.referenceTotals.wellSupported.weightOz, 232 + 60);
  assert.deepEqual(k.referenceTotals.ordinary.unpricedItems, ['EQ-146']);
  assert.equal(k.referenceTotals.ordinary.referenceMinCents, 16500);
  assert.equal(k.referenceTotals.ordinary.referenceMaxCents, 49000);
  assert.match(invMd.split('\n').find((l) => l.includes('O-080')), /EQ-146/);
  assert.equal((invMd.match(/EQ-146/g) || []).length, 1);
});

test('referential integrity: every kit item exists in the catalogue; record, row and tool agree', () => {
  const ids = new Set(rows.map((l) => l.split('|')[1].trim()));
  for (const [o, v] of Object.entries(inv)) for (const i of v.items) assert.ok(ids.has(i), `${o} ${i}`);
  const chk = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/eq146_vet_kit.py', '--check'], { encoding: 'utf8' }));
  assert.equal(chk.matchesStored, true);
  assert.deepEqual(chk.kitsWithEQ146, ['O-080']);
  assert.equal(chk.o080Count, 1);
  assert.equal(chk.catalogueRows, 1);
  assert.equal(rec.o080Kit.occupation, 'O-080');
  assert.ok(J('Mechanics/Characters/OCCUPATION-INDEX.json').profiles.some((p) => p.id === 'O-080'));
});
