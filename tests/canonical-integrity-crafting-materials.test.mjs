import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const a = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/crafting_materials.py', '--full'], { encoding: 'utf8' }));
const rec = JSON.parse(readFileSync('Development/Audits/CRAFTING-MATERIALS-RECONCILIATION-2026-12-07.json', 'utf8'));
const mats = JSON.parse(readFileSync('Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json', 'utf8')).materials;
const pkgs = JSON.parse(readFileSync('Mechanics/Crafting-and-Construction/CRAFTING-PURCHASE-REFERENCES.json', 'utf8')).material_packages;

test('record is current and the data is internally consistent', () => {
  assert.deepEqual(rec, a);
  assert.deepEqual([a.materials, a.packages, a.recipes, a.inputs, a.outputDefinitions], [85, 85, 50, 84, 33]);
  assert.deepEqual(a.problems, {});
  assert.deepEqual(a.materialsWithoutPackage, []);
  assert.deepEqual(a.circularMaterialsEqualOutputs, []);
  assert.deepEqual(a.multiPackageRecipes, ['CR-BP-032', 'CR-BP-033', 'CR-BP-039']);
  assert.deepEqual(a.outputModes, { manufacture: 33, repair: 11, existing_stock_transform: 6 });
});

test('no GM-authority placeholder availability remains; categories follow the R11 rules', () => {
  assert.equal(a.placeholderMaterialAvailability, 0);
  assert.equal(a.placeholderPackageAvailability, 0);
  const by = {};
  for (const m of mats) { by[m.availability_category] = (by[m.availability_category] || 0) + 1; assert.match(m.availability, /^C\/(C|Ra)$/); }
  assert.deepEqual(by, { durable_general: 71, specialist_power: 8, cold_chain: 6 });
  const cat = Object.fromEntries(mats.map((m) => [m.id, m.availability_category]));
  assert.deepEqual(a.categories, cat);
  for (const p of pkgs) assert.equal(p.availability_category, cat[p.material_id]);
  assert.equal(a.categories['MAT-055'], 'cold_chain');
  assert.equal(Object.values(a.categories).filter((c) => c === 'specialist_power').length, 8);
});

test('Dead Zone BVU for materials is a registered gap and derived recipe access is recorded', () => {
  assert.equal(a.bvuReferenceValuesForMaterials, 0);
  assert.match(a.bvuGap, /never derive from dollar prices/);
  assert.deepEqual(a.recipeDeadZoneAccess, { C: 10, R: 2, Ra: 38 });
  assert.equal(Object.keys(a.recipeEra).length, 50);
});
