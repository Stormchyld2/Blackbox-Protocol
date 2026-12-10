import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
const rd = (p) => readFileSync(p, 'utf8');
const py = (code) => JSON.parse(execFileSync('python3', ['-I', '-c', `import sys, json; sys.path.insert(0, "tools/integrity"); import water_mass as W\n${code}`], { encoding: 'utf8' }));
const carry = rd('Mechanics/Equipment-and-Economy/F17' + 'A-Carry-Capacity-and-Encumbrance.md');
const f20 = rd('Rules/World-Systems/F20-Survival-and-Resources.md');
const f19a = rd('Rules/World-Systems/F19A-Mounts-and-Animal-Travel.md');
const gm09 = rd('Resources/GM-Support/GM-09-SURVIVAL-AND-RESOURCES-REFERENCE.md');
const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
const core = JSON.parse(rd('World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json')).products;
const empty = (a) => core.find((p) => p.archetype === a).weight_oz;

test('a US quart counts 2.1 lb (33.6 oz) in the rule text and the tool', () => {
  assert.match(carry, /\*\*2\.1 lb per US quart\*\* \(33\.6 oz\)/);
  assert.match(f20, /\*\*2\.1 lb per US quart\*\*/);
  assert.equal(py('print(json.dumps(str(W.OZ_PER_QUART)))'), '33.6');
});
test('filled container = catalogue empty mass + quarts x 33.6 oz (real records)', () => {
  assert.equal(empty('EQ-072'), 6); assert.equal(empty('EQ-073'), 16);
  assert.equal(py(`print(json.dumps(str(W.filled_container_oz(${empty('EQ-072')},1,1))))`), '39.6');
  assert.equal(py(`print(json.dumps(str(W.filled_container_oz(${empty('EQ-073')},20,20))))`), '688.0');
  assert.equal(py(`print(json.dumps(str(W.filled_container_oz(${empty('EQ-072')},0,1))))`), '6.0');
  assert.equal(py(`print(json.dumps(str(W.filled_container_oz(${empty('EQ-073')},10,20))))`), '352.0');
});
test('water is counted once: sold-filled records stay at gross mass; never above capacity; not from days of supply', () => {
  assert.equal(py('print(json.dumps(str(W.sold_filled_oz(34))))'), '34');
  assert.throws(() => py('print(json.dumps(str(W.filled_container_oz(6,2,1))))'));
  assert.match(carry, /a record sold already filled counts at its gross catalogue mass under \(a\) and gets no water mass added/);
  assert.match(carry, /water mass is never also derived from days of supply under \(b\)/);
  assert.match(carry, /never more than its stated capacity/);
});
test('Standard counts items not pounds; consumption and the quart unit are unchanged', () => {
  assert.equal(py('print(json.dumps(W.filled_container_oz(6,1,1,preset="Standard")))'), null);
  assert.match(carry, /Standard is unchanged \(items, not pounds\), and water consumption rates are unchanged/);
  assert.match(f20, /Standard counts items, not pounds/);
  assert.match(f20, /one US quart of water is one water ration unit/);
  assert.match(f20, /changes no demand, doubling rule, deprivation threshold or consumption rule; its one mass use is/);
  assert.match(carry, /not a redefinition of the quart/);
});
test('no invented capacity, no food ration mass, animals stay supply costs; GM-09 and F19A agree', () => {
  assert.match(carry, /not given an invented one \(RF-103 C4\)/);
  assert.match(carry, /No food ration-unit mass is defined/);
  assert.match(carry, /consumed by animals \(F19A section 6\) are supply costs, not load/);
  assert.match(gm09, /2\.1 lb per quart plus the container's empty mass, once/);
  assert.match(f19a, /animal consumption is a supply cost, not load/);
});
test('RF-103 stays open with C3 closed and C1, C2, C4, C5 outstanding', () => {
  const row = rf.split('\n').find((l) => l.startsWith('| RF-103 |'));
  assert.match(row, /C3 closed by author decision 2026-12-10/);
  for (const k of ['C1', 'C2', 'C4', 'C5']) assert.match(row, new RegExp(`${k} `));
  assert.match(row, /Nonblocking, deferred \|$/);
});
