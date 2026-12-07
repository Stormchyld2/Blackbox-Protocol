import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/construction_materials.py'], { encoding: 'utf8' }));
const doc = readFileSync('Development/Audits/CONSTRUCTION-MATERIALS-RECONCILIATION-2026-12-07.md', 'utf8');
const kits = readFileSync('World/Equipment-and-Commerce/STARTING-INVENTORIES.json', 'utf8');

test('materials reconciliation: coverage counts, no products, no records created, no prices derived', () => {
  assert.equal(m.coveredCount, 7);
  assert.equal(m.partialCount, 2);
  assert.equal(m.gapCount, 5);
  assert.equal(m.totalMaterialRecords, 85);
  assert.equal(m.recordsCreated, 0);
  assert.equal(m.pricesDerived, 0);
  assert.deepEqual(m.productHits.constructionMaterialProducts, []);
  assert.deepEqual(m.productHits.unreviewedMatches, []);
  for (const need of Object.values(m.needs)) for (const r of need.records) assert.equal(r.dzBvuValue, null);
  assert.match(doc, /7 needs covered, 2 partial, 5 gaps/);
  assert.match(doc, /no price or Dead Zone BVU value is derived/);
});

test('units, package scale and duplicate guards are recorded', () => {
  assert.deepEqual(m.units.definedUnits, ['count', 'fl_oz', 'oz']);
  assert.ok(m.units.constructionUnitsUndefined.includes('board foot'));
  assert.equal(m.packageScale.softwoodPackagesForOneHouseFraming, '3450');
  for (const k of ['MAT-051', 'MAT-040', 'MAT-049', 'MAT-006']) assert.ok(doc.includes(k), k);
  assert.match(doc, /ASSUMPTION/);
  assert.match(doc, /SOURCE: NAHB/);
});

test('O-080 stays unchanged and the veterinary equipment gap is an outstanding requirement', () => {
  assert.equal(m.veterinaryRequirement.feedBagIsNotResolution, true);
  assert.match(doc, /No veterinary or animal-handling equipment archetype exists in the catalogue/);
  assert.match(doc, /before the occupational kit is modified/);
  assert.match(doc, /A feed bag does not resolve the underlying deficiency/);
  const k = JSON.parse(kits);
  const o080 = k.byOccupation['O-080'];
  assert.ok(o080, 'O-080 kit exists');
  assert.ok(!JSON.stringify(o080).includes('EQ-124'), 'no feed bag added to the veterinary kit');
});
