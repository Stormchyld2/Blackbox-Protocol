import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
const rd = (p) => readFileSync(p, 'utf8');
const T = "{'T':{'itemId':'T','quoteMode':'conditional_reference','basePoints':40,'pricingClass':'food'}}";
const py = (code) => JSON.parse(execFileSync('python3', ['-I', '-c', `import sys, json; sys.path.insert(0, "tools/integrity"); import settlement_price as S\nPF={'A':{'food':85,'water':115,'materials':85,'general':110},'B':{'food':115,'water':75,'materials':115,'general':95}}\nIT=${T}\n${code}`], { encoding: 'utf8' }));
const f18 = rd('Rules/World-Systems/F18-Economics-and-Trade.md');
const f20a = rd('Rules/World-Systems/F20A-Agricultural-Production-Procedure.md');
const rec = rd('Development/Audits/GROUP4-DECISION-RECORD-2026-12-10.md');
const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
const cls = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} |`)).split('|').map((x) => x.trim()).at(-2);
const bullet = (head) => f18.split('\n').find((l) => l.startsWith(head));
const price = bullet('- **Dead Zone settlement price');
const season = bullet('- **Dead Zone seasons and prices');
const one = (s, q = 1) => py(`print(json.dumps(str(S.line("T","${s}",${q},_items=IT,_profiles=PF)["exact"])))`);

test('factor 85 and 115 price 10 BVU at 8.50 and 11.50', () => {
  assert.equal(Number(one('A')), 8.5); assert.equal(Number(one('B')), 11.5);
  assert.match(price, /8\.50 BVU/); assert.match(price, /11\.50 BVU/);
});
test('quarter-BVU rounding happens once, halves up, on the bundle', () => {
  const r = py('print(json.dumps([str(S.quarter_round("0.935")),str(S.quarter_round("2.805")),str(S.quarter_round("0.625")),str(S.quarter_round("0.375"))]))');
  assert.deepEqual(r, ['1', '2.75', '0.75', '0.5']);
  assert.match(price, /round once at the final transaction/); assert.match(price, /halves up/);
  assert.equal(py('print(json.dumps(S.purchase([{"item_id":"DZ-LOCAL-027","quantity":4}],"DZ-SET-001")["final"]))'), '2.25');
});
test('the factor is applied exactly once and never stacked', () => {
  assert.equal(py('print(json.dumps(S.line("T","A",1,_items=IT,_profiles=PF)["factorApplications"]))'), 1);
  assert.match(price, /applied \*\*once\*\*/); assert.match(price, /never stack a scarcity, seasonal or event multiplier/);
});
test('all 78 settlements keep their existing factors; food 36 at 85 and 42 at 115', () => {
  const o = py('print(json.dumps({"n":len(S.profiles()),"a":sum(1 for v in S.profiles().values() if v["food"]==85),"b":sum(1 for v in S.profiles().values() if v["food"]==115)}))');
  assert.deepEqual(o, { n: 78, a: 36, b: 42 });
});
test('other eras and merchant-quoted items take no factor', () => {
  assert.throws(() => py('print(json.dumps(S.line("T","A",1,era="Signal Lost",_items=IT,_profiles=PF)))'));
  assert.throws(() => py('print(json.dumps(S.line("T","A",1,era="Core",_items=IT,_profiles=PF)))'));
  assert.match(price, /Core and Signal Lost prices are untouched/); assert.match(price, /takes \*\*no\*\* factor/);
});
test('no seasonal price modifier; seasons act through F20A availability', () => {
  assert.match(season, /no seasonal price modifier/); assert.match(season, /F20A production and stock quarters/);
  assert.match(season, /automatically adds no price multiplier/); assert.match(season, /No seasonal table/);
  assert.match(f20a, /there is no seasonal price modifier/); assert.match(f20a, /A shortage reduces availability, not the factor/);
  assert.match(f20a, /^## 2\. Crops/m); assert.match(f20a, /^## 5\. Household/m);
});
test('no Signal Lost crisis multiplier, ladder, buyback or merchant limit leaks into the Dead Zone', () => {
  assert.match(price, /not used in the Dead Zone/);
  for (const t of [price, season]) assert.doesNotMatch(t, /x3|×3|x10|(?<![\d.])(1\.50|2\.00)|75%/);
  assert.match(f18, /Signal Lost markets buy at 75% of the state price/);
  assert.equal(py('print(json.dumps(hasattr(S,"buyback") or hasattr(S,"merchant_limit")))'), false);
});
test('DR-04 provisional status is preserved; nothing promoted', () => {
  assert.match(price, /stay provisional under DR-04/); assert.match(f20a, /remains provisional under DR-04/);
  assert.match(rec, /promotes nothing to Approved/);
  assert.equal(JSON.parse(rd('data/dead-zone/settlement-pricing.proposed.json')).status, 'proposed');
});
test('era behavior: Dead Zone only; no profile means catalogue price', () => {
  assert.match(price, /No profile means the catalogue price stands/);
  assert.equal(py('print(json.dumps(str(S.line("T","ZZ",1,_items=IT,_profiles=PF)["exact"])))'), '10');
  assert.match(rec, /2046-2051/);
});
test('RF-27 and RF-28 stay closed by Group 4; RF-103 and RF-104 stay open', () => {
  assert.equal(cls('RF-27'), 'Closed (G4, 2026-12-10)'); assert.equal(cls('RF-28'), 'Closed (G4, 2026-12-10)');
  assert.match(cls('RF-103'), /^Closed \(RF103/); assert.match(cls('RF-104'), /^Closed \(RF104/);
});
