import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/facility_capacity.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F22F-Facility-Service-Capacity.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const notes = readFileSync('Development/DESIGN-NOTES.md', 'utf8');
const sec7 = doc.split('## 7.')[1];

// all values recorded before DR-10, written independently of the tool: function -> [area per unit, staff per 10 units]
const FUNC = { medical: [150, 3.3], workshop: [200, 10], storage: [62.5, 0.5], food: [100, 2.5], water: [0, 1], power: [0, 2], livestock: [50, 0.5], residential: [200, 0], transport: [1000, 2], education: [150, 3.3] };
const INSTALLED = { 'shelter hut': { residential: 1 }, 'small dwelling': { residential: 2 }, 'family house': { residential: 5 }, 'granary or storage': { storage: 7 }, barn: { livestock: 28, storage: 6 },
  workshop: { workshop: 3 }, office: { workshop: 2 }, 'kitchen or restaurant': { food: 12 }, clinic: { medical: 10 }, school: { education: 10 }, warehouse: { storage: 32, transport: 1 },
  'community hall or headquarters': { residential: 2, education: 5 }, 'multi-unit residence': { residential: 24 }, 'industrial hall': { workshop: 24, transport: 1 } };
const AREA = { 'shelter hut': 150, 'small dwelling': 400, 'family house': 1000, 'granary or storage': 600, barn: 2000, workshop: 800, office: 800, 'kitchen or restaurant': 1200, clinic: 1500, school: 1500, warehouse: 3000,
  'community hall or headquarters': 2500, 'multi-unit residence': 4800, 'industrial hall': 6000 };

test('the formula, all ten functions and every installed capacity are unchanged', () => {
  assert.match(m.formula, /min\(installed x condition x operating-time, staffing-supported, input-supported\); 0 if a needed utility is absent/);
  assert.deepEqual(Object.keys(m.functions), Object.keys(FUNC));
  for (const [k, [a, s]] of Object.entries(FUNC)) {
    assert.equal(Number(m.functions[k].areaPerUnitSqFt), a, k);
    assert.equal(Number(m.functions[k].staffPer10Units), s, k);
  }
  for (const [f, fns] of Object.entries(INSTALLED)) {
    assert.deepEqual(Object.fromEntries(Object.entries(m.facilities[f].functions).map(([k, v]) => [k, Number(v.installedUnits)])), fns, f);
    assert.equal(m.facilities[f].areaSqFt, AREA[f], f);
  }
  assert.equal(m.infrastructure['hand-dug well, lined'].installedUnits, '5');
  assert.equal(m.infrastructure['small power installation'].installedUnits, '3');
  assert.deepEqual([m.scenarios.clinicF22AExample.operational, m.scenarios.clinicDegraded.operational, m.scenarios.kitchenHalfHours.operational, m.scenarios.workshopTwoWorkers.operational], ['4', '5', '6', '2']);
});

test('the editorial corrections change display and wording only', () => {
  assert.equal(m.functions.medical.staffPer10Units, '3.3');
  assert.equal(m.functions.education.staffPer10Units, '3.3');
  assert.ok(!doc.includes('3.2999999'));
  assert.match(doc, /\| medical \| patient under care \(approved\) \| 150 \| 3\.3 \| medical competency \| medical supplies \|/);
  assert.match(doc, /\| education \| 5 students \(approved\) \| 150 \| 3\.3 \| teaching \| materials \|/);
  assert.ok(!/3 power units per kW/.test(doc));
  assert.match(doc, /a small power installation 3 power units for the 3 kW example of F22D section 6\.4, since one power unit is 1 kW installed/);
  assert.match(m.functions.power.unit, /1 kW installed/);
  assert.match(notes, /One unit meets one day's need of 10 people for water, sanitation or food distribution/);
});

test('area percentages are recalculated independently and the over-allocations are exactly two', () => {
  const over = [];
  for (const [f, fns] of Object.entries(INSTALLED)) {
    const used = Object.entries(fns).reduce((s, [k, n]) => s + n * FUNC[k][0], 0);
    const pct = (used / AREA[f] * 100);
    const a = m.areaAllocation[f];
    assert.equal(Number(a.impliedUsedSqFt), used, f);
    assert.equal(Math.abs(Number(a.percentOfArea) - pct) < 0.051, true, f);
    if (used > AREA[f]) over.push(f);
    assert.equal(a.overAllocated, used > AREA[f], f);
    assert.ok(doc.includes(`| ${f} | ${AREA[f].toLocaleString('en-US')} | ${used.toLocaleString('en-US', { minimumFractionDigits: 1, maximumFractionDigits: 1 })} | ${a.percentOfArea}% |`), f);
  }
  assert.deepEqual(over.sort(), ['shelter hut']); // the warehouse was corrected by D4 (2026-12-09): storage 32, 100.0%
  assert.equal(m.areaAllocation.warehouse.percentOfArea, '100.0');
  assert.equal(m.areaAllocation['shelter hut'].percentOfArea, '133.3');
  assert.match(sec7, /these are contradictory allocations, not permitted sharing/);
});

test('demand, utility and sanitation reviews state what the sources do and do not define', () => {
  assert.equal(Object.values(m.demandBasis).filter((v) => v.status.startsWith('derivable')).length, 3);
  for (const k of ['medical', 'education', 'workshop', 'storage', 'power', 'livestock', 'residential', 'transport']) assert.equal(m.demandBasis[k].status, 'undefined', k);
  assert.equal(m.sanitationReview.f22fHasSanitationFunction, false);
  assert.deepEqual(m.sanitationReview.facilitiesWithSanitationUnits, []);
  assert.equal(m.sanitationReview.ruleStatesWhichFacilitiesRequireSanitation, false);
  assert.match(sec7, /no sanitation function, no facility has sanitation units, and no rule states which facilities require sanitation to operate/);
  assert.match(sec7, /no demand figure is invented here/);
  assert.match(sec7, /The calculation therefore cannot be run without a decision this document does not make/);
  assert.match(doc, /Status: \*\*Proposed \(P\), not canonical\.\*\* The framework was approved by the author on 2026-12-09 \(DR-10, Option B\)/);
});

test('DR-10 and RF-49 to RF-55 are recorded with the required classes', () => {
  assert.match(reg, /DR-10[^\n]*Author decision: approved 2026-12-09, Option B[^\n]*not certified as a complete operational facility system/);
  const B = /Blocking \(property chapters\)[^|]*\|$/, N = /Nonblocking, deferred \|$/;
  const C = /Closed \(D3, 2026-12-09\) \|$/;
  const cls = { 49: C, 50: /Closed \(D4, 2026-12-09\) \|$/, 51: N, 52: N, 53: C, 54: C, 55: N };
  for (const [n, re] of Object.entries(cls)) {
    const row = rf.split('\n').find((l) => l.startsWith(`| RF-${n} |`));
    assert.ok(row, n);
    assert.match(row, re);
    assert.match(row, /unresolved for final publication review/);
  }
});
