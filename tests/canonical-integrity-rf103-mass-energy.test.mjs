import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const carry = readFileSync('Mechanics/Equipment-and-Economy/F17' + 'A-Carry-Capacity-and-Encumbrance.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8').split('\n').find((l) => l.startsWith('| RF-103 |'));
const py = (code) => JSON.parse(execFileSync('python3', ['-I', '-c', `import sys,json;sys.path.insert(0,'tools/integrity');import food_inventory as F;import packaged_food as P;import animal_water as W;from decimal import Decimal as D\nS=lambda x:str(x)\nprint(json.dumps(${code}))`], { encoding: 'utf8' }));
const num = (x) => Number(x);
const near = (a, b) => assert.ok(Math.abs(a - b) < 1e-9, `${a} vs ${b}`);

test('catalogue purchase, emergency pack, canned case, produce, preserved food, mixed inventory: rations and mass come from separate records', () => {
  const lots = `[F.lot("pack","package",2,P.package_rations("EQ-077",1),32), F.lot("case","package",1,P.package_rations("EQ-078",1),192),
     F.lot("grain","loose",100,"0.75",16), F.lot("jerky","loose",3,"0.9298643585",16)]`;
  near(num(py(`S(F.rations(${lots}))`)), 2 * 1.8 + 2.0655 + 75 + 3 * 0.9298643585);
  assert.equal(num(py(`S(F.mass_oz(${lots},"Advanced"))`)), 2 * 32 + 192 + 1600 + 48);
  assert.equal(py(`F.mass_oz(${lots},"Standard")`), null);
  near(num(py(`S(F.days_of_supply(${lots},4))`)), (2 * 1.8 + 2.0655 + 75 + 3 * 0.9298643585) / 4);
});

test('equal ration quantities have different masses: no universal mass per ration exists or is derived', () => {
  const a = num(py('S(F.mass_oz([F.lot("honey","loose",1,"0.5",16)],"Advanced"))'));
  const b = num(py('S(F.mass_oz([F.lot("potatoes","loose",1,"0.5",80)],"Advanced"))'));
  assert.notEqual(a, b);
  assert.equal(num(py('S(F.rations([F.lot("a","loose",1,"0.5",16)]))')), num(py('S(F.rations([F.lot("b","loose",1,"0.5",80)]))')));
});

test('partial consumption keeps mass and energy synchronized without converting between them', () => {
  // loose lot: mass follows the lot's own units
  const loose = 'F.consume([F.lot("grain","loose",10,"0.75",16)],3)';
  assert.equal(num(py(`S(F.rations(${loose}[0]))`)), 4.5);
  assert.equal(num(py(`S(F.mass_oz(${loose}[0],"Advanced"))`)), 96);   // 6 lb left of 10
  // package: a partly eaten case keeps its gross mass until empty, then leaves the load
  const pk = 'F.consume([F.lot("case","package",1,"2.0655",192)],1)';
  assert.equal(num(py(`S(F.rations(${pk}[0]))`)), 1.0655);
  assert.equal(num(py(`S(F.mass_oz(${pk}[0],"Advanced"))`)), 192);
  const empty = 'F.consume([F.lot("case","package",1,"2.0655",192)],2.0655)';
  assert.equal(num(py(`S(F.mass_oz(${empty}[0],"Advanced"))`)), 0);
  assert.equal(num(py(`S(F.rations(${empty}[0]))`)), 0);
});

test('depletion across a mixed inventory is ordered, exact, never negative, a shortage is not debt', () => {
  const r = py('(lambda c: [S(F.rations(c[0])), S(c[1]), S(c[2])])(F.consume([F.lot("a","loose",1,"0.5",16),F.lot("b","loose",2,"1",16)],4))');
  assert.deepEqual(r.map(num), [0, 2.5, 1.5]);
  const part = py('(lambda c: [S(F.rations(c[0])), S(c[1]), S(c[2])])(F.consume([F.lot("a","loose",1,"0.5",16),F.lot("b","loose",2,"1",16)],1))');
  assert.deepEqual(part.map(num), [1.5, 1, 0]);
});

test('abstract or unidentified provisions need an explicit mass where mass is counted; none is derived; Standard needs none', () => {
  assert.equal(py('F.mass_oz([F.lot("mystery","abstract",1,3)],"Standard")'), null);
  assert.throws(() => py('F.mass_oz([F.lot("mystery","abstract",1,3)],"Advanced")'));
  assert.throws(() => py('F.mass_oz([F.lot("mystery","abstract",1,3)],"Simulation")'));
  assert.equal(num(py('S(F.mass_oz([F.lot("mystery","abstract",1,3,40)],"Advanced"))')), 40);
  assert.equal(num(py('S(F.rations([F.lot("mystery","abstract",1,3,40)]))')), 3);
});

test('water stays separate: quarts are ration units but carried mass is the C3 2.1 lb per quart, and animal water consumption has no mass', () => {
  assert.equal(num(py('S(W.carried_mass_lb(10))')), 21);
  assert.equal(num(py('S(W.daily("horse",1))')), 36);
});

test('canon: no mass per ration, three presets, abstract provisions, RF-103 closed', () => {
  assert.match(carry, /A ration unit is 2,000 kcal of food energy, not a mass/);
  assert.match(carry, /no universal mass per ration unit exists and none is derived/);
  assert.match(carry, /\*\*Standard\*\* keeps abstract ration accounting/);
  assert.match(carry, /\*\*Advanced\*\* takes carried food mass from the inventory record/);
  assert.match(carry, /\*\*Simulation\*\* applies the same separation/);
  assert.match(carry, /explicitly established physical mass/);
  assert.match(rf, /Closed \(RF103, 2026-12-10\) \|$/);
});
