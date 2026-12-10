import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
const rd = (p) => readFileSync(p, 'utf8');
const py = (code) => JSON.parse(execFileSync('python3', ['-I', '-c', `import sys, json; sys.path.insert(0, "tools/integrity"); import settlement_food_price as S\n${code}`], { encoding: 'utf8' }));
const f18 = rd('Rules/World-Systems/F18-Economics-and-Trade.md');
const f20a = rd('Rules/World-Systems/F20A-Agricultural-Production-Procedure.md');
const rec = rd('Development/Audits/GROUP4-DECISION-RECORD-2026-12-10.md');
const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
const cls = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} |`)).split('|').map((x) => x.trim()).at(-2);
const bullet = (head) => f18.split('\n').find((l) => l.startsWith(head));
const food = bullet('- **Dead Zone settlement food price');
const season = bullet('- **Dead Zone seasons and prices');

test('factor 85 and 115 price 10 BVU at 8.50 and 11.50', () => {
  assert.equal(py('print(json.dumps(S.settlement_price(10,85)))').final, '8.5');
  assert.equal(py('print(json.dumps(S.settlement_price(10,115)))').final, '11.5');
  assert.match(food, /8\.50 BVU/); assert.match(food, /11\.50 BVU/);
});
test('quarter-BVU rounding happens once, halves up, on the bundle', () => {
  const r = py('print(json.dumps([S.settlement_price(1.1,85,quantity=1)["final"],S.settlement_price(1.1,85,quantity=3)["final"],S.settlement_price(0.5,115)["final"]]))');
  assert.deepEqual(r, ['1', '2.75', '0.5']); // 0.935 -> 1.00; 2.805 -> 2.75; 0.575 -> 0.50
  assert.match(food, /round once at the final transaction/); assert.match(food, /halves up/);
});
test('the factor is applied exactly once and never stacked', () => {
  assert.equal(py('print(json.dumps(S.settlement_price(10,85)))').factorApplications, 1);
  assert.match(food, /applied \*\*once\*\*/); assert.match(food, /never stack a scarcity, seasonal or event multiplier/);
});
test('all 78 settlements keep their existing food factors (36 at 85, 42 at 115)', () => {
  const o = py('print(json.dumps({"n":len(S.food_factors()),"a":sum(1 for v in S.food_factors().values() if v==85),"b":sum(1 for v in S.food_factors().values() if v==115)}))');
  assert.deepEqual(o, { n: 78, a: 36, b: 42 });
});
test('food only: other categories and other eras use the catalogue price', () => {
  assert.equal(py('print(json.dumps(S.settlement_price(10,85,category="water")))').final, '10');
  assert.equal(py('print(json.dumps(S.settlement_price(10,85,era="Signal Lost")))').final, '10');
  assert.equal(py('print(json.dumps(S.settlement_price(10,85,era="Core")))').factorApplications, 0);
  assert.match(food, /food only; water, materials and general factors are not authorized/);
  assert.match(rec, /RF-27 residual/); assert.match(cls('RF-106'), /Nonblocking, deferred/);
});
test('no seasonal price modifier; seasons act through F20A availability', () => {
  assert.match(season, /no seasonal price modifier/); assert.match(season, /F20A production and stock quarters/);
  assert.match(season, /automatically adds no price multiplier/); assert.match(season, /No seasonal table/);
  assert.match(f20a, /there is no seasonal price modifier/); assert.match(f20a, /A shortage reduces availability, not the factor/);
  assert.match(f20a, /^## 2\. Crops/m); assert.match(f20a, /^## 5\. Household/m);
});
test('no Signal Lost crisis multiplier, ladder, buyback or merchant limit leaks into the Dead Zone', () => {
  assert.match(food, /not used in the Dead Zone/);
  for (const t of [food, season]) assert.doesNotMatch(t, /x3|×3|x10|(?<![\d.])(1\.50|2\.00)|75%/);
  assert.match(f18, /Signal Lost markets buy at 75% of the state price/); // Signal Lost only, unchanged
  assert.equal(py('print(json.dumps(hasattr(S,"buyback") or hasattr(S,"merchant_limit")))'), false);
});
test('DR-04 provisional status is preserved; nothing promoted', () => {
  assert.match(food, /stay provisional under DR-04/); assert.match(f20a, /remains provisional under DR-04/);
  assert.match(rec, /promotes nothing to Approved/);
  assert.equal(JSON.parse(rd('data/dead-zone/settlement-pricing.proposed.json')).status, 'proposed');
});
test('era behavior: Dead Zone only, campaign years 2046-2051, no profile means catalogue price', () => {
  assert.match(food, /Core and Signal Lost prices are untouched/); assert.match(food, /No profile means the catalogue price stands/);
  assert.match(rec, /2046-2051/);
});
test('RF-27 and RF-28 closed by Group 4; RF-103 and RF-104 stay open', () => {
  assert.equal(cls('RF-27'), 'Closed (G4, 2026-12-10)'); assert.equal(cls('RF-28'), 'Closed (G4, 2026-12-10)');
  for (const id of ['RF-103', 'RF-104']) assert.match(cls(id), /^Nonblocking/);
});
