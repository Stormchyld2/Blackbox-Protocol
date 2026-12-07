import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const s = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/r11_classify.py'], { encoding: 'utf8' }));
const cat = JSON.parse(readFileSync('World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json', 'utf8'));
const prop = cat.products.filter((p) => p.availability_status === 'proposed');

test('every expansion fill follows the approved category defaults and is traceable', () => {
  assert.equal(s.expansionProducts, 1244);
  assert.equal(s.mismatchWithRules, 0);
  assert.deepEqual(s.byCategory, { durable_general: 1018, specialist_power: 71, cold_chain: 105, facility_specialist_vehicle: 38, ordinary_vehicle: 12 });
  const codes = Object.fromEntries(Object.entries(cat.availability_rules.categories).map(([k, v]) => [k, v.codes]));
  assert.deepEqual(codes, { cold_chain: 'C/Ra', durable_general: 'C/C', specialist_power: 'C/Ra', facility_specialist_vehicle: 'R/Ra', ordinary_vehicle: 'C/Ra' });
  for (const p of prop) {
    assert.ok(p.availability_category && p.availability_rule, p.id);
    assert.equal(p.availability, codes[p.availability_category], p.id);
    assert.equal(p.availability.split('/').length, 2, `${p.id}: Core and Signal Lost positions only, no Dead Zone code`);
    assert.equal(p.stock_default, null, `${p.id}: stock stays unknown`);
  }
});

test('Restricted is reserved for facility assets and specialist vehicles; shortage never produces a code', () => {
  for (const p of prop) if (p.availability.startsWith('R/')) assert.equal(p.availability_category, 'facility_specialist_vehicle', p.id);
  assert.ok(cat.availability_rules.categories.facility_specialist_vehicle.justification.includes('authorization'));
});

test('existing EQ archetype classifications are untouched', () => {
  assert.equal(cat.products.filter((p) => p.archetype && p.availability_status).length, 0);
  assert.equal(cat.products.filter((p) => p.archetype && !p.availability).length, 0);
});

test('the complete facility-asset exception list is published with a rationale for each of the 33 items', () => {
  const ex = cat.products.filter((p) => (p.availability_rule || '').startsWith('FX-'));
  assert.equal(ex.length, 33);
  const doc = readFileSync('Development/Audits/R11-FACILITY-EXCEPTIONS-2026-12-07.md', 'utf8');
  for (const p of ex) assert.ok(doc.includes(`| ${p.id} | ${p.name} |`), p.id);
  assert.match(doc, /26 keep the category default R\/Ra/);
  assert.match(doc, /\*\*Proposed\*\*/);
});
