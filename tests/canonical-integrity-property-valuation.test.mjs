import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/property_valuation.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md', 'utf8');
const f22b = readFileSync('Rules/World-Systems/F22B-Property-Acquisition-and-Operating-Costs.md', 'utf8');

test('the universal lease formula is withdrawn and replaced by reference procedures', () => {
  assert.equal(m.universalLeaseFormula, 'none');
  assert.equal(m.materialsIncluded, false);
  assert.match(f22b, /was rejected by the author on 2026-12-07 and is withdrawn/);
  assert.match(doc, /No formula divides price by a fixed number of months/);
  assert.match(doc, /labor-only lower bound/);
  assert.match(doc, /No dollar is converted to BVU and no BVU to dollars/);
  assert.match(doc, /leases are allowed/);
});

test('wages come from the approved BVU scale and the F18A income bands, never from each other', () => {
  assert.deepEqual(Object.values(m.wagesPerDay['Dead Zone']), ['2', '3', '5', '8', '12']);
  assert.equal(m.wagesPerDay['Core']['3'], '172.81');
  assert.equal(m.wagesPerDay['Core']['1'], '101.38');
  assert.equal(m.blendedWagePerDay['Dead Zone']['5'], '6.10');
  assert.deepEqual(Object.keys(m.marketStates), ['x0.75', 'x1', 'x1.25', 'x1.5', 'x2']);
});

test('examples cover residential, commercial, agricultural and industrial and reproduce', () => {
  assert.deepEqual(Object.keys(m.examples), ['residential', 'commercial', 'agricultural', 'industrial', 'small workshop']);
  const h = m.examples.residential['Dead Zone'];
  assert.equal(h.replacementLaborOnly, '1525');
  assert.equal(h.annualUpkeepF22C, '0');                       // N-2: a qualifying single-household residence carries no upkeep charge (F22C 5)
  assert.equal(h.referenceRentPerYear, '69');                  // 1,525 x (1/40 + 0.02) = 68.625 BVU, rounded once; was 221 with the contradictory 152 BVU upkeep term
  assert.equal(m.examples.residential['Core'].annualUpkeepF22C, '0');
  assert.equal(m.examples.residential['Core'].referenceRentPerYear, '991');   // 22,024 x 0.045 = 991.08
  assert.equal(m.examples['small workshop']['Dead Zone'].annualUpkeepF22C, '152');   // non-residential facilities keep the upkeep term
  assert.equal(m.examples['small workshop']['Dead Zone'].referenceRentPerYear, '208');
  assert.equal(m.examples.commercial['Core'].referenceRentPerYear, '5418');
  assert.equal(m.examples.industrial['Dead Zone'].referenceRentPerYear, '1818');
  assert.ok(Number(m.examples.residential['Dead Zone'].highDemand) > Number(h.referenceRentPerYear) * 1.4);
  assert.ok(Number(h.worn) < Number(h.referenceRentPerYear));
  assert.equal(m.landDeadZone.annualUseValueBVUPerAcre, '144');
  assert.match(doc, /Reference rent\*\* = the cost rent, limited for a productive facility to \*\*25% of the annual productive value\*\*/);
});
