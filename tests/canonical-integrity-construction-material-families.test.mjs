import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/construction_material_families.py'], { encoding: 'utf8' }));
const committed = JSON.parse(readFileSync('Mechanics/Crafting-and-Construction/CONSTRUCTION-MATERIALS-FAMILIES.proposed.json', 'utf8'));
const doc = readFileSync('Mechanics/Crafting-and-Construction/F22H-Construction-Materials-and-Equipment.md', 'utf8');
const approved = JSON.parse(readFileSync('Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json', 'utf8'));

test('the committed proposed data equals fresh tool output', () => {
  assert.deepEqual(committed, m);
});

test('ten authorized families are covered, ids are new, and nothing duplicates an existing record', () => {
  assert.deepEqual(m.families, ['Binder', 'Building wire', 'Glazing', 'Insulation', 'Pipe', 'Roofing', 'Sanitary fittings', 'Structural steel', 'Ventilation', 'Weatherproofing']);
  assert.equal(m.forms.length, 17);
  const used = new Set(approved.materials.map((x) => x.id));
  for (const id of m.ids) assert.ok(!used.has(id), id);
  assert.equal(new Set(m.ids).size, m.ids.length);
  const names = new Set(approved.materials.map((x) => x.name.toLowerCase()));
  for (const f of m.forms) assert.ok(!names.has(f.name.toLowerCase()), f.name);
  assert.ok(m.forms.every((f) => f.status === 'proposed'));
});

test('trade units use their own mass and keep net apart from shipping', () => {
  assert.equal(m.universalMassConversion, false);
  const bag = m.forms.find((f) => f.id === 'MAT-100');
  assert.equal(bag.netOzPerTradeUnit, '1504.0');
  assert.ok(Number(bag.shippingOzPerTradeUnit) > Number(bag.netOzPerTradeUnit));
  const bf = m.existingUnitConversions.find((f) => f.materialId === 'MAT-001');
  assert.equal(bf.netOzPerTradeUnit, '35');
  assert.equal(m.existingUnitConversions.find((f) => f.materialId === 'MAT-047').netOzPerTradeUnit, '43200');
  assert.equal(m.corePriceSet, false);
  assert.match(doc, /no universal mass conversion/);
  // the rule is stated where the trade units are introduced (line 9), not only in the later approval note
  assert.match(doc.split('\n')[8], /so \*\*no universal mass conversion\*\* is used/);
});

test('Dead Zone values come from existing catalogue valuations or labor content, never dollars', () => {
  const steel = m.forms.find((f) => f.id === 'MAT-102');
  assert.equal(steel.dzBVUPerTradeUnit, '3.99');
  assert.equal(steel.dzReuse, 'DZ-LOCAL-134');
  assert.equal(m.forms.find((f) => f.id === 'MAT-092').dzBVUPerTradeUnit, '0.625');
  assert.equal(m.forms.find((f) => f.id === 'MAT-086').dzBVUPerTradeUnit, '2.25');
  assert.equal(m.forms.find((f) => f.id === 'MAT-100').dzBVUPerTradeUnit, '16.00');
  assert.equal(m.forms.find((f) => f.id === 'MAT-096').dzBVUPerTradeUnit, '7.50');
  assert.equal(m.calibration.plank.impliedHoursAtLevel2, '6.7');
  assert.equal(m.familyHouseTakeoff.withoutWiringBVU, '1550');
  assert.equal(m.familyHouseTakeoff.totalBVU, '3050');
  for (const f of m.forms) assert.ok(!/dollar|\$|cents/i.test(f.dzBVUMethod));
  assert.equal(m.equipment.length, 6);
  assert.ok(m.existingEquipmentReused.crowbar.includes('EQ-034'));
});
