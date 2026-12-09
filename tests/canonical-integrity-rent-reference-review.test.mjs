import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/rent_reference_review.py'], { encoding: 'utf8' }));
const v = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/property_valuation.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const sec = doc.split('## 8.')[1];

// the pre-DR-11 results, written independently of the tools: [Core cost rent, Dead Zone cost rent]
const RENT = { 'family house': [991, 69], 'kitchen or restaurant': [5418, 375], barn: [4791, 332], 'industrial hall': [26264, 1818], workshop: [3010, 208] };

test('the existing rent examples and the formula are unchanged', () => {
  assert.ok(v.formula.startsWith('reference rent per year = min(cost rent, income ceiling where the facility is productive);'));
  assert.deepEqual(v.serviceLifeYears, { 'timber frame': 40, 'masonry or mortar': 60, earthen: 30, concrete: 80 });
  assert.equal(v.ownerReturn, '0.02');
  for (const e of Object.values(m.examples)) {
    const [c, d] = RENT[e.facility];
    assert.equal(Number(e.Core.costRent), c, e.facility);
    assert.equal(Number(e['Dead Zone'].costRent), d, e.facility);
  }
  assert.equal(v.examples.residential['Dead Zone'].costRentWithMaterialsSensitivityPerYear, '103');
});

test('cost rent is verified by hand for the family house in both eras', () => {
  // value x (1/40 + 0.02) + upkeep; value = labor value; upkeep = 10% of the hours at the blended wage
  // N-2: a qualifying small residence has no separate upkeep term (F22B 3, F22C 5); the pre-N-2 figures were 3193 and 221
  assert.equal(Math.round(22024 * (1 / 40 + 0.02)), 991);
  assert.equal(Math.round(1525 * (1 / 40 + 0.02) * 100) / 100, 68.63);
  assert.equal(Math.round(22024 * (1 / 40 + 0.02) + 2202), 3193);
  assert.equal(Math.round(1525 * (1 / 40 + 0.02) + 152), 221);
  const o = m.overlap.residential;
  assert.equal(o.Core.upkeep, '0');
  assert.equal(o['Dead Zone'].upkeep, '0');
  assert.equal(Math.abs(Number(o['Dead Zone'].sumBeforeRounding) - 68.6) < 0.05, true);
});

test('the cap is verified and never binds; where it is undefined no cap is evaluated', () => {
  assert.equal(m.capAnalysis.anyBinds, false);
  assert.deepEqual(m.capAnalysis.examplesWithProductiveValue, ['industrial', 'small workshop']);
  assert.deepEqual(m.capAnalysis.examplesWithout, ['agricultural', 'commercial', 'residential']);
  assert.deepEqual(m.capAnalysis.facilitiesWithWorkshopFunction, ['workshop', 'office', 'industrial hall']);
  // independent cap: 25% x stations x 266 x level III wage (DZ 5 BVU; Core 3750 / 21.7)
  assert.equal(Math.round(0.25 * 3 * 266 * 5), 998);
  assert.equal(Math.round(0.25 * 24 * 266 * 5), 7980);
  assert.equal(m.examples['small workshop']['Dead Zone'].cap, '998');
  assert.equal(m.examples.industrial['Dead Zone'].cap, '7980');
  assert.equal(m.examples['small workshop']['Dead Zone'].margin, String(998 - 208));
  assert.equal(m.capAnalysis.smallestRatio, '3.8');
  assert.equal(m.capAnalysis.smallestRatioAtMarket2, '1.9');
  for (const k of ['residential', 'commercial', 'agricultural']) assert.equal(m.examples[k]['Dead Zone'].cap, null);
});

test('the F22H material comparison is recalculated independently', () => {
  // N-2 changes only the upkeep term; the material basis (labor 1525, 50% sensitivity, F22H 1800 and 3300) is unchanged
  assert.equal(m.materials.labor, '1525');
  assert.equal(m.materials.sensitivityShare, '0.5');
  assert.equal(m.materials.f22hMaterialsWithoutWiring, '1800');
  assert.equal(m.materials.f22hMaterialsTotal, '3300');
  const rent = (mat) => Math.round((1525 + mat) * (1 / 40 + 0.02));
  assert.equal(rent(0), 69);
  assert.equal(rent(762), 103);
  assert.equal(rent(1800), 150);
  assert.equal(rent(3300), 217);
  assert.equal(m.materials.f22hWithoutWiring.costRent, '150');
  assert.equal(m.materials.f22hTotal.costRent, '217');
  assert.equal(m.materials.f22hWithoutWiring.increaseOverLaborOnly, '117.4');
  assert.equal(m.materials.f22hTotal.increaseOverLaborOnly, '214.5');
  assert.equal(m.materials.otherFacilitiesAvailable, false);
  assert.equal(m.materials.coreDollarMaterialPricesAvailable, false);
});

test('upkeep and depreciation terms are reproduced and the overlap range is stated correctly', () => {
  const shares = Object.values(m.overlap).flatMap((e) => Object.values(e).map((x) => Number(x.shareDepreciation)));
  const upkept = Object.entries(m.overlap).filter(([k]) => k !== 'residential').flatMap(([, e]) => Object.values(e).map((x) => Number(x.shareDepreciation)));
  assert.equal(Math.max(...upkept), 17.2);
  assert.equal(Math.max(...shares), 55.6);
  assert.equal(m.overlap['small workshop']['Dead Zone'].ifDepreciationOverlapped, '182.5');
  assert.match(sec, /up to 17\.2% of the rent/);
  assert.match(sec, /it is not established whether depreciation and upkeep fund the same deterioration/);
});

test('the affordability percentages reproduce and the household basis mismatch is recorded', () => {
  const a = m.affordability;
  assert.equal(Math.round(266 * 0.6 * 2 * 10) / 10, 319.2); // RF-86: 159.6 paid days
  assert.equal(a.rentBVUPerYear, '69');
  assert.equal(a.grainBVUPerPersonYear, '486.67');
  assert.match(sec, /rent of the family house 69 BVU a year/);
  assert.equal((69 / 319.2 * 100).toFixed(1), a.levels[1].rentShare);
  assert.equal((365 * (4 / 3) / 319.2 * 100).toFixed(1), a.levels[1].grainShare);
  assert.equal(a.levels[1].combinedShare, '174.1');
  assert.equal(a.level1Shortfall, '74.1');
  assert.equal(a.levels[1].residual, '-236.47');
  assert.equal(a.levels[3].combinedShare, '69.6');
  assert.equal(a.householdOf4OneEarnerLevel1.foodShare, '609.9');
  assert.equal(a.householdOf4OneEarnerLevel1.foodPlusRentShare, '631.5');
  assert.equal(a.personsHoused, '5');
  assert.equal(a.sameWorker, true);
  assert.equal(a.householdBasisMatches, false);
  assert.match(sec, /The household is \*\*not\*\* the same: the rent is for the family house, which houses 5 persons, while the grain is for one person/);
  assert.match(sec, /no subsidy, extra income, wage change, alternative food price or other mechanism is assumed/);
});

test('the written tables equal the tool output', () => {
  const f = (x) => Number(x).toLocaleString('en-US');
  const e = m.examples['small workshop']['Dead Zone'];
  assert.ok(sec.includes(`| workshop | Dead Zone | ${f(e.costRent)} | ${f(e.productiveValue)} | ${f(e.cap)} | ${f(e.referenceRent)} | no | ${f(e.margin)} (${e.capToCostRatio} times) |`));
  for (const [l, x] of Object.entries(m.affordability.levels)) assert.ok(sec.includes(`| ${l} | ${f(x.earnings)} | ${x.rentShare}% | ${x.grainShare}% | ${x.combinedShare}% | ${x.residual} |`), l);
  assert.match(sec, /provisionally approved, not economically validated, balanced or publication-ready/);
  assert.match(doc, /Status: \*\*Proposed \(P\), not canonical\.\*\* The Core wage mapping was approved as a provisional wage reference on 2026-12-09 \(DR-12, Option B\)\. The rent procedure was approved provisionally by the author on 2026-12-09 \(DR-11, Option B\)/);
});

test('DR-11 and RF-56 to RF-61 are recorded with their classes', () => {
  assert.match(reg, /DR-11[^\n]*Author decision: approved provisionally 2026-12-09, Option B[^\n]*not economically validated, balanced or publication-ready/);
  const B = /Blocking \(property chapters\); blocks economic-system validation \|$/, N = /Nonblocking, deferred \|$/;
  const C = /Closed \(RF-57, 2026-12-09\) \|$/; // RF-57 closed by #151 (F22G 13); the rest keep their classes
  const cls = { 56: N, 57: C, 58: /Closed \(D5, 2026-12-09\) \|$/, 59: /Closed \(Block 2, 2026-12-09\) \|$/, 60: /Closed \(Block 2, 2026-12-09\) \|$/, 61: N };
  for (const [n, re] of Object.entries(cls)) {
    const row = rf.split('\n').find((l) => l.startsWith(`| RF-${n} |`));
    assert.ok(row, n);
    assert.match(row, re);
    assert.match(row, /unresolved for final publication review/);
  }
});
