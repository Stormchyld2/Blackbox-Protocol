import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
const rd = (p) => readFileSync(p, 'utf8');
const r = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/rf106_classification.py'], { encoding: 'utf8' }));
const prop = rd('Development/Audits/RF106-CLASSIFICATION-PROPOSAL-2026-12-10.md');
const dec = rd('Development/Audits/DATA-COMPLETION-DECISIONS-2026-12-10.md');
const f18 = rd('Rules/World-Systems/F18-Economics-and-Trade.md');
const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
const data = JSON.parse(rd('data/dead-zone/settlement-pricing.proposed.json'));

test('proposal counts equal the data and the tool; every changed row is in the document', () => {
  assert.deepEqual(r.current, { food: 53, general: 713, materials: 28, water: 10 });
  assert.deepEqual(r.proposed, { food: 61, general: 720, materials: 22, water: 1 });
  assert.equal(r.changed, 42); assert.equal(r.localChanged, 26); assert.equal(r.legacyChanged, 16);
  assert.match(prop, /food 53 to 61, water 10 to 1, materials 28 to 22, general 713 to 720/);
  for (const c of r.changes.filter((x) => x.id.startsWith('DZ-LOCAL'))) assert.ok(prop.includes(`| ${c.id} |`), c.id);
});
test('the proposal reads the current category and changes no data', () => {
  const byId = Object.fromEntries(data.items.map((i) => [i.itemId, i.category]));
  for (const c of r.changes) assert.equal(byId[c.id], c.from, c.id);
  assert.equal(data.status, 'proposed'); assert.ok(!data.items.some((i) => 'pricingClass' in i));
  assert.match(prop, /Status:\*\* PROPOSAL, not canon and not applied/);
});
test('each proposed class has exactly one decision; the K=4 dependency and the four decisions are stated', () => {
  assert.match(prop, /K=4/); for (const p of ['P1', 'P2', 'P3', 'P4']) assert.match(prop, new RegExp(`- ${p}:`));
  assert.match(prop, /first match wins; one class per item, one factor per purchase/);
});
test('water, materials and general factors stay inactive; food rule unchanged', () => {
  const food = f18.split('\n').find((l) => l.startsWith('- **Dead Zone settlement food price'));
  assert.match(food, /It applies to food only; water, materials and general factors are not authorized for this use/);
  assert.doesNotMatch(f18, /pricingClass|settlement water price|settlement materials price/);
  assert.match(prop, /stay \*\*inactive\*\*/);
  assert.match(rf.split('\n').find((l) => l.startsWith('| RF-106 |')), /Nonblocking, deferred \|$/);
});
test('C1 C2 C4 RF-104 C5 decisions are recorded without invented values and RF-103/104 stay open', () => {
  for (const h of ['## C1 and C2', '## C4', '## RF-104', '## C5']) assert.ok(dec.includes(h), h);
  assert.match(dec, /\*\*Implemented now:\*\* nothing \(no approved value\)/);
  assert.match(dec, /I did not estimate any/);
  assert.match(dec, /4 a day in F19A and 8 a day in F20A/);
  for (const id of ['RF-103', 'RF-104']) assert.match(rf.split('\n').find((l) => l.startsWith(`| ${id} |`)), /Nonblocking, deferred \|$/);
});
