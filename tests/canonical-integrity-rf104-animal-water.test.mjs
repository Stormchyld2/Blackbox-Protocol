import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const T = JSON.parse(readFileSync('World/Equipment-and-Commerce/ANIMAL-WATER-REFERENCE.json', 'utf8'));
const f19a = readFileSync('Rules/World-Systems/F19A-Mounts-and-Animal-Travel.md', 'utf8');
const f20a = readFileSync('Rules/World-Systems/F20A-Agricultural-Production-Procedure.md', 'utf8');
const py = (code) => JSON.parse(execFileSync('python3', ['-I', '-c', `import sys,json;sys.path.insert(0,'tools/integrity');import animal_water as A;S=lambda x:str(x);print(json.dumps(${code}))`], { encoding: 'utf8' }));
const agri = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/agri_reconcile.py'], { encoding: 'utf8' }));
const want = { horse: 36, 'draft cattle': 44, 'milking cow': 100, dog: 1.5, goat: 8, sheep: 6, 'laying hen': 0.3 };

test('the approved table has exactly seven species and the approved values, with sources and no expansion', () => {
  assert.equal(T.status, 'approved');
  assert.deepEqual(Object.fromEntries(T.records.map((r) => [r.id, Number(r.quartsPerDay)])), want);
  for (const r of T.records) assert.ok(r.sources && r.sourcedRangeQuartsPerDay, r.id);
  assert.ok(T.sourceUrls.length >= 5 && T.sourceUrls.every((u) => u.startsWith('https://')));
  assert.match(T.decision, /not universal physiological requirements/);
  assert.deepEqual(py('A.validate()'), { records: 7, errors: [] });
});

test('F19A 6a states the same table; F20A uses the same values; no second table', () => {
  for (const [name, v] of [['Horse', 36], ['Draft cattle', 44], ['Milking cow', 100], ['Dog', 1.5], ['Goat', 8], ['Sheep', 6], ['Laying hen', 0.3]]) {
    assert.match(f19a, new RegExp(`\\| ${name} \\| ${String(v).replace('.', '\\.')} \\|`), name);
  }
  assert.match(f19a, /one authoritative daily water table/);
  assert.match(f19a, /standardized gameplay references, not universal physiological requirements/);
  assert.match(f20a, /shared table in F19A section 6a/);
  assert.doesNotMatch(f19a, /4 water ration units/);
  const L = agri.livestock;
  assert.equal(L['draft animal'].waterUnitsYear, '16060'); assert.equal(L['dairy cow'].waterUnitsYear, '36500');
  assert.equal(L.goat.waterUnitsYear, '2920'); assert.equal(L.sheep.waterUnitsYear, '2190');
  assert.equal(L['laying hen'].waterUnitsYear, '109.5', 'fractions preserved, not rounded');
});

test('annual need derives from the daily table; fractions are exact', () => {
  assert.equal(py('S(A.annual("laying hen",1))'), '109.5');
  assert.equal(py('S(A.daily("laying hen",10))'), '3.0');
  assert.equal(py('S(A.daily("dog",3))'), '4.5');
  assert.equal(py('S(A.annual("horse",2))'), '26280');
  assert.equal(py('S(A.annual("dairy cow",1))'), '36500');
});

test('conditions double a day once and never compound; consumption has no mass; only loaded water weighs', () => {
  assert.equal(py('S(A.daily("horse",1,1))'), '72'); assert.equal(py('S(A.daily("horse",1,3))'), '72');
  assert.equal(py('S(A.carried_mass_lb(36))'), '75.6');
  assert.equal(py('S(A.carried_mass_lb(0))'), '0.0');
  assert.match(f19a, /doubling applies once to a day however many of those conditions apply/);
});

test('local water and no double counting: an animal at a source draws nothing from carried stock; shortage is exact', () => {
  assert.deepEqual(py('[S(x) for x in A.day_supply("horse",2,100,at_source=True)]').map(Number), [0, 100, 0]);
  assert.deepEqual(py('[S(x) for x in A.day_supply("horse",2,100)]').map(Number), [72, 28, 0]);
  assert.deepEqual(py('[S(x) for x in A.day_supply("horse",2,50)]').map(Number), [50, 0, 22]);
  assert.match(f19a, /One animal-day is charged once/);
  assert.match(f19a, /takes nothing from carried stock that day/);
  assert.throws(() => py('A.quarts_per_day("camel")'));
});
