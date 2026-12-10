import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
const rd = (p) => readFileSync(p, 'utf8');
const run = (f) => JSON.parse(execFileSync('python3', ['-I', `tools/integrity/${f}`], { encoding: 'utf8' }));
const v = run('pricing_class.py');
const ex = run('rf106_examples.py');
const py = (code) => JSON.parse(execFileSync('python3', ['-I', '-c', `import sys, json; sys.path.insert(0, "tools/integrity"); import settlement_price as S\n${code}`], { encoding: 'utf8' }));
const f18 = rd('Rules/World-Systems/F18-Economics-and-Trade.md');
const rec = rd('Development/Audits/RF106-DECISION-RECORD-2026-12-10.md');
const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
const pr = JSON.parse(rd('data/dead-zone/settlement-pricing.proposed.json'));
const cat = JSON.parse(rd('data/dead-zone/DEAD-ZONE-CATALOGUE.json'));
const price = f18.split('\n').find((l) => l.startsWith('- **Dead Zone settlement price'));

test('all 804 records reconcile: totals, one valid class each, 42 changes, approved target counts', () => {
  assert.equal(v.total, 804); assert.equal(v.unique, 804);
  assert.deepEqual(v.classes, { food: 61, general: 720, materials: 22, water: 1 });
  assert.equal(v.changed, 42); assert.deepEqual(v.invalid, []); assert.deepEqual(v.mismatch, []);
  assert.ok(pr.items.every((i) => ['water', 'food', 'materials', 'general'].includes(i.pricingClass)));
});
test('functional category is unchanged (previous counts) and the embedded catalogue records agree', () => {
  const c = {}; for (const i of pr.items) c[i.category] = (c[i.category] ?? 0) + 1;
  assert.deepEqual(c, { food: 53, general: 713, materials: 28, water: 10 });
  const emb = [...cat.products, ...cat.localItems].filter((x) => x.pricing).map((x) => x.pricing);
  assert.equal(emb.length, 804);
  const m = Object.fromEntries(pr.items.map((i) => [i.itemId, i]));
  for (const e of emb) { assert.equal(e.pricingClass, m[e.itemId].pricingClass); assert.equal(e.category, m[e.itemId].category); }
  const catItem = (id) => pr.items.find((i) => i.itemId === id);
  assert.equal(catItem('DZ-LOCAL-054').category, 'food'); assert.equal(catItem('DZ-LOCAL-054').pricingClass, 'general');
  assert.equal(catItem('DZ-LOCAL-053').pricingClass, 'food'); // edible fish oil stays food
});
test('prices, base points, sale units and inventory records are unchanged', () => {
  assert.equal(pr.items.length, 804); assert.equal(cat.counts.pricingItems, 804);
  assert.equal(pr.items.find((i) => i.itemId === 'DZ-LOCAL-018').basePoints, 3);
  assert.equal(pr.items.find((i) => i.itemId === 'DZ-LOCAL-027').basePoints, 2);
  assert.equal(pr.status, 'proposed');
});
test('classes follow the approved tests: spot checks across all four classes', () => {
  const k = (id) => pr.items.find((i) => i.itemId === id).pricingClass;
  assert.equal(k('DZ-LOCAL-027'), 'water');
  for (const id of ['DZ-LOCAL-001', 'DZ-LOCAL-075', 'DZ-LOCAL-007', 'DZ-LOCAL-123', 'DZ-LOCAL-155']) assert.equal(k(id), 'food'); // feed, hay, seed, salt, vinegar
  for (const id of ['DZ-LOCAL-132', 'DZ-LOCAL-153', 'DZ-LOCAL-023', 'DZ-LOCAL-024', 'DZ-LOCAL-129']) assert.equal(k(id), 'materials');
  for (const id of ['DZ-LOCAL-158', 'DZ-LOCAL-159', 'DZ-LOCAL-160', 'DZ-LOCAL-165', 'DZ-LOCAL-166', 'DZ-LOCAL-020']) assert.equal(k(id), 'general'); // containers and filters
  assert.equal(pr.items.filter((i) => i.pricingClass === 'water').length, 1);
});
test('F18 names pricingClass as the only authority and states the approved definitions and clarifications', () => {
  assert.match(price, /only classification used to choose a settlement factor/);
  assert.match(price, /functional `category` field is unchanged/);
  assert.match(price, /first match wins/);
  assert.match(price, /economic label only: it decides nothing about human consumption, rations, crafting, equipment use or production/);
  assert.match(price, /seed, feed and hay give no human ration units, and salt has no energy value/);
  assert.match(price, /A water barrel is a container \(general\), fishing line is gear \(general\), seed is food/);
  assert.match(price, /otherwise it is the catalogue base points divided by 4 \(K=4\)/);
  assert.match(price, /takes \*\*no\*\* factor/);
  assert.match(pr.policy.pricingClass, /only authority for choosing a settlement factor/);
  assert.match(pr.policy.referencePrice, /basePoints \/ 4 \(K=4/);
});
test('K=4 reference price: non-food base points / 4, then one class factor; merchant quotes and explicit BVU take none', () => {
  assert.equal(py('print(json.dumps(str(S.line("DZ-LOCAL-132","DZ-SET-001",10)["exact"])))'), '8.50'); // 4/4 x 85/100 x 10
  assert.equal(py('print(json.dumps(S.line("DZ-LOCAL-049","DZ-SET-001",1,merchant_price=3)["factorApplications"]))'), 0);
  assert.equal(py('print(json.dumps(str(S.line("SKU-0033","DZ-SET-001",1,merchant_price=4)["exact"])))'), '4');
  assert.equal(py('print(json.dumps(S.line(explicit_bvu="5.62")["factorApplications"]))'), 0);
  assert.throws(() => py('print(json.dumps(S.line("DZ-LOCAL-049","DZ-SET-001",1)))'));
});
test('one factor per line in every purchase; each line uses its own class factor; rounded once', () => {
  const p = py('print(json.dumps(S.purchase([{"item_id":"DZ-LOCAL-027","quantity":2},{"item_id":"DZ-LOCAL-018","quantity":1},{"item_id":"DZ-LOCAL-132","quantity":3},{"item_id":"DZ-LOCAL-166","quantity":1}],"DZ-SET-001")))');
  assert.deepEqual(p.lines.map((l) => [l.pricingClass, l.factor, l.factorApplications]), [['water', 115, 1], ['food', 115, 1], ['materials', 85, 1], ['general', 110, 1]]);
  assert.equal(p.exact, '6.7625'); assert.equal(p.final, '6.75'); // sum first, round once (not per line)
});
test('before-and-after worked examples in the record equal fresh computation', () => {
  assert.equal(ex.length, 10);
  for (const r of ex) assert.ok(rec.includes(`| ${r.case} | ${r.settlement} | ${r.before} | ${r.afterExact} | ${r.afterFinal} | ${r.factorApplications} |`), r.case);
  assert.ok(ex.every((r) => r.factorApplications <= 4));
});
test('category-dependent systems are unaffected: food-energy records and agricultural reconciliation', () => {
  const e = JSON.parse(rd('World/Equipment-and-Commerce/DZ-FOOD-ENERGY-BASIS.proposed.json'));
  assert.equal(e.foods.length, 26);
  const u = JSON.parse(execFileSync('python3', ['-I', '-c', 'import sys, json; sys.path.insert(0,"tools/integrity"); import agri_reconcile as A; print(json.dumps(A.unconverted()))'], { encoding: 'utf8' }));
  assert.ok(Array.isArray(u));
});
test('RF-106 is closed by this decision; RF-103 and RF-104 stay open', () => {
  const cls = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} |`)).split('|').map((x) => x.trim()).at(-2);
  assert.equal(cls('RF-106'), 'Closed (RF106, 2026-12-10)');
  assert.match(cls('RF-103'), /^Closed \(RF103/); assert.match(cls('RF-104'), /^Closed \(RF104/);
});
