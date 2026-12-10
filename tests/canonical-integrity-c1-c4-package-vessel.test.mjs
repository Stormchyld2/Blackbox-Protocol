import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
const rd = (p) => readFileSync(p, 'utf8');
const py = (code) => JSON.parse(execFileSync('python3', ['-I', '-c', `import sys, json; sys.path.insert(0, "tools/integrity"); import packaged_food as P; import agri_reconcile as A\nS=lambda x: str(x)\n${code}`], { encoding: 'utf8' }));
const pk = JSON.parse(rd('World/Equipment-and-Commerce/PACKAGED-FOOD-RATIONS.json'));
const vs = JSON.parse(rd('World/Equipment-and-Commerce/DZ-WATER-VESSELS.json'));
const f20 = rd('Rules/World-Systems/F20-Survival-and-Resources.md');
const carry = rd('Mechanics/Equipment-and-Economy/F17' + 'A-Carry-Capacity-and-Encumbrance.md');
const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
const core = JSON.parse(rd('World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json')).products;

test('data arithmetic validates: EQ-077 = 3,600 kcal / 2,000 = 1.8; vessel full mass = empty + quarts x 33.6 oz', () => {
  assert.deepEqual(py('print(json.dumps(P.validate()))').errors, []);
  const r = pk.records.find((x) => x.archetype === 'EQ-077');
  assert.equal(r.barsPerPack * r.kcalPerBar, r.totalKcal); assert.equal(r.totalKcal / 2000, 1.8); assert.equal(r.rationUnitsPerPackage, '1.8');
  assert.equal(py('print(json.dumps(S(P.package_rations("EQ-077",2))))'), '3.6');
});
test('servings and advertised duration are not ration quantities; sources are cited', () => {
  const r = pk.records.find((x) => x.archetype === 'EQ-077');
  assert.match(r.notRationQuantities, /nine bars are servings, not ration units/); assert.match(r.notRationQuantities, /advertised duration/);
  assert.ok(r.sources.length >= 2 && r.sources.every((s) => s.url.startsWith('https://')));
  assert.match(f20, /the bars are servings, and the three-day label is an advertised duration/);
});
test('EQ-078 (C2) is the approved kidney-bean median: 0.172125 a can, 2.0655 a case, variation documented', () => {
  const r = pk.records.find((x) => x.archetype === 'EQ-078');
  assert.equal(r.status, 'approved'); assert.equal(r.rationUnitsPerPackage, '2.0655'); assert.equal(r.rationUnitsPerCan, '0.172125');
  assert.equal(Number(r.rationUnitsPerCan) * r.cans, Number(r.rationUnitsPerPackage));
  assert.equal(Number(r.kcalPerCan), (425 * 81) / 100); assert.equal(Number(r.totalKcal), 4131);
  const per = r.variationCandidates.map((c) => Number(c.rationUnitsPerCan));
  assert.ok(Math.max(...per) / Math.min(...per) > 2.4);
  assert.ok(per.sort((a, b) => a - b)[1] === Number(r.rationUnitsPerCan), 'reference is the median');
  assert.match(r.selectionRationale, /median/); assert.match(r.specificProducts, /own canonical conversion/);
  for (const c of r.variationCandidates) assert.equal(Number(c.rationUnitsPerCan), (c.contentsG * c.kcalPer100g) / 100 / 2000);
  assert.equal(Number(py('print(json.dumps(S(P.package_rations("EQ-078",1))))')), 2.0655);
  assert.equal(Number(py('print(json.dumps(S(P.package_rations("EQ-078",2.5))))')), 5.16375);
  assert.throws(() => py('print(json.dumps(S(P.package_rations("EQ-999",1))))'));
  assert.match(f20, /2\.0655 ration units/); assert.match(f20, /the GM invents none/);
  // purchase to days of supply to depletion for a party of 3 eating two cases
  assert.equal(Number(py('print(json.dumps(S(P.days_of_supply(P.package_rations("EQ-078",2),3))))')), 1.377);
});
test('gross catalogue masses are preserved and a partly eaten package keeps its mass until empty', () => {
  const m = Object.fromEntries(core.map((p) => [p.id, p.weight_oz]));
  assert.equal(m['SKU-EQ-077'], 32); assert.equal(m['SKU-EQ-078'], 192);
  assert.equal(Number(py('print(json.dumps(S(P.mass_oz(32,1))))')), 32);
  assert.match(f20, /a partly eaten package keeps its gross catalogue mass for load until it is empty/);
});
test('purchase, inventory, days of supply, daily depletion and shortage counters (Standard, Advanced)', () => {
  const o = py('st=P.package_rations("EQ-077",2); sup,close=P.deplete(st,1,5); print(json.dumps({"days":S(P.days_of_supply(st,1)),"daysTwo":S(P.days_of_supply(st,2)),"sup":[S(x) for x in sup],"close":S(close),"std":A.food_counter(sup,"standard"),"adv":A.food_counter(sup,"advanced")}))');
  assert.equal(o.days, '3.6'); assert.equal(o.daysTwo, '1.8');
  assert.deepEqual(o.sup.map(Number), [1, 1, 1, 0.6, 0]); assert.equal(Number(o.close), 0);
  assert.equal(o.std.finalCounter, '1'); // 0.6 counts as supplied; the empty day is one counted day
  assert.equal(o.adv.finalCounter, '1.4'); // 0.4 missing on day four, one whole ration on day five
});
test('a shortage is never negative stock or debt', () => {
  const o = py('sup,close=P.deplete(P.package_rations("EQ-077",1),3,2); print(json.dumps({"sup":[S(x) for x in sup],"close":S(close)}))');
  assert.equal(Number(o.close), 0); assert.ok(o.sup.every((x) => Number(x) >= 0 && Number(x) <= 1));
});
test('vessel references: capacity, empty and full mass, partial fill; Standard is items only', () => {
  const by = Object.fromEntries(vs.vessels.map((v) => [v.id, v]));
  assert.deepEqual([158, 159, 160].map((n) => by[`DZ-LOCAL-${n}`].capacityQuarts), [120, 4, 20]);
  assert.deepEqual([158, 159, 160].map((n) => by[`DZ-LOCAL-${n}`].emptyMassOz), [1248, 8, 40]);
  const full = (id) => py(`print(json.dumps(S(P.vessel_mass_oz("${id}",${by[id].capacityQuarts}))))`);
  assert.equal(full('DZ-LOCAL-158'), '5280.0'); assert.equal(full('DZ-LOCAL-159'), '142.4'); assert.equal(full('DZ-LOCAL-160'), '712.0');
  assert.equal(Number(py('print(json.dumps(S(P.vessel_mass_oz("DZ-LOCAL-160",10))))')), 376);
  assert.equal(Number(py('print(json.dumps(S(P.vessel_mass_oz("DZ-LOCAL-160",0))))')), 40); // empty keeps container mass
  assert.equal(py('print(json.dumps(P.vessel_mass_oz("DZ-LOCAL-160",5,"Standard")))'), null);
  const m = Object.fromEntries(core.map((p) => [p.id, p.weight_oz])); assert.equal(m['EXP-1430'], 40); assert.equal(m['EXP-0063'], 24);
});
test('no water above capacity, water counted once, transfers conserve quantity', () => {
  assert.throws(() => py('print(json.dumps(S(P.vessel_mass_oz("DZ-LOCAL-159",5))))'));
  assert.notEqual(py('print(json.dumps(S(P.vessel_mass_oz("DZ-LOCAL-160",20))))'), '1384.0'); // 712 + 672 would be a double count
  const t = py('s,d,a=P.transfer(10,2,4,5); print(json.dumps([S(s),S(d),S(a),S(s+d)]))');
  assert.deepEqual(t.map(Number), [8, 4, 2, 12]); // destination free capacity 2; 12 quarts before and after
  assert.deepEqual(py('s,d,a=P.transfer(1,0,4,5); print(json.dumps([S(s),S(d)]))').map(Number), [0, 1]);
});
test('rules and register: F20 item 8, vessel text in the carry-capacity document, RF-103 C1/C2/C4 closed', () => {
  assert.match(f20, /8\. \*\*Packaged food \(author-approved 2026-12-10, C1 and C2\)\.\*\* A package is never assumed to be one ration unit/);
  assert.match(carry, /A container is acquired empty unless its record or the declared fiction says otherwise/);
  assert.match(carry, /emptying a vessel removes the water mass and keeps the vessel's empty mass/);
  assert.match(carry, /water barrel 30 US gal \(120 quarts\), 78 lb empty/);
  const row = rf.split('\n').find((l) => l.startsWith('| RF-103 |'));
  assert.match(row, /C1 closed 2026-12-10/); assert.match(row, /C4 closed 2026-12-10/); assert.match(row, /C2 closed 2026-12-10/); assert.match(row, /Closed \(RF103, 2026-12-10\) \|$/);
});
