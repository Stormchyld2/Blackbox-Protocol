import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const d = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/land_value_review.py'], { encoding: 'utf8' }));
const v = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/property_valuation.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const model = readFileSync('tools/integrity/agri_model.py', 'utf8');
const sec = doc.split('## 10.')[1];

// independent arithmetic written without the tools
const crops = { grain: [900, 1500, 0.10, 0.05, 0.05, 56, 0.6], potatoes: [5980, 350, 0.15, 0, 0.15, 190, 0.2], beans: [712, 1550, 0.08, 0.02, 0.03, 118, 0.2] };
let gross = 0, net = 0, days = 0;
for (const [y, k, seed, proc, stor, hrs, w] of Object.values(crops)) {
  const g = y * k / 2000; gross += w * g; net += w * g * (1 - seed) * (1 - proc - stor); days += w * hrs / 8;
}

test('canonical inputs are unchanged: share 25%, fallow 1.5, level 1 wage 2, 266 days', () => {
  assert.equal(d.landlordShare, '0.25');
  assert.equal(d.fallowFactor, '1.5');
  assert.equal(d.wageComparison.level1WageBVUPerDay, '2');
  assert.equal(d.wageComparison.usableDays, '266');
  assert.match(model, /FALLOW = D\("1\.5"\)/);
  assert.equal(v.landDeadZone.landlordShare, '0.25');
});

test('144 and 96 BVU are reproduced from independent arithmetic', () => {
  assert.equal(Math.round(net * 0.25), 144);
  assert.equal(Math.round(net * 0.25 / 1.5), 96);
  assert.equal(d.canonicalUseValuePerCultivatedAcre, '144');
  assert.equal(d.parcels['1'].perCultivatedAcre, '144');
  assert.equal(d.parcels['1'].perHeldAcre, '96.0');
  assert.equal(v.landDeadZone.annualUseValueBVUPerAcre, '144');
  assert.equal(Number(d.mix.grossRationsPerAcre), Math.round(gross * 10) / 10);
  assert.equal(Number(d.mix.netRationsPerAcre), Math.round(net * 10) / 10);
  assert.equal(Number(d.mix.fieldDaysPerAcre), Math.round(days * 10) / 10);
  assert.equal(d.parcels['10'].heldAcres, '15.0');
  assert.equal(d.parcels['40'].fallowAcres, '20.0');
  assert.equal(d.parcels['40'].annualValueBVU, '5757');
});

test('the wage comparison matches independent arithmetic and does not depend on the share', () => {
  const w = d.wageComparison;
  assert.equal(Number(w.netOutputOverWagePerDay), Math.round(net / days / 2 * 10) / 10);
  assert.equal(Number(w.tenantShareOverWagePerDay), Math.round(net * 0.75 / days / 2 * 10) / 10);
  assert.equal(w.netOutputOverWagePerDay, '24.2');
  assert.equal(w.tenantShareOverWagePerDay, '18.1');
  assert.equal(w.netOutputPerWorkerOverAnnualWage, '14.5');
  assert.equal(w.tenantKeepsPerWorkerOverAnnualWage, '10.9');
  assert.equal(w.netOutputOverLevel2WagePerDay, '16.1');
  const totals = new Set(d.sensitivity.map((r) => r.totalNetOverWage));
  assert.equal(totals.size, 1);
  assert.equal(d.sensitivity.filter((r) => r.isCanonical).length, 1);
  assert.equal(d.sensitivity.find((r) => r.isCanonical).share, '25.00');
  assert.equal(d.sensitivity.find((r) => r.share === '50.00').landlordPerCultivatedAcre, '288');
});

test('the catalogue valuation is reported, not adopted', () => {
  assert.equal(d.catalogueValue.netValuePerCultivatedAcreBVU, '1241');
  assert.equal(d.catalogueValue.landlordShareBVU, '310');
  assert.equal(d.catalogueValue.ratioToAnchorValue, '2.2');
});

test('F22G section 10 records the decision, the figures and the limits', () => {
  assert.ok(sec);
  assert.match(sec, /\*\*Decision \(Option B\)\.\*\*/);
  assert.match(sec, /\*\*144 BVU per cultivated acre per year\*\* and \*\*96 BVU per held acre\*\*/);
  assert.match(sec, /unsourced, adjustable gameplay assumption/);
  assert.match(sec, /No share, yield, fallow, wage or food-price value is changed/);
  assert.match(sec, /\| Reference mix, 1 acre \| 1 \| 1\.5 \| 0\.5 \(33\.3%\) \| 725 \| 149 \| 576 \| 25% \| 144 \| 144 \| 96\.0 \|/);
  assert.match(sec, /143\.9 \/ 1\.5 = 95\.9/);
  assert.match(sec, /The disparity does not depend on the landlord share/);
  assert.match(sec, /Under comparable assumptions the gap persists \(RF-70\)/);
  assert.match(sec, /\| 25% \(canonical\) \| 144 \| 96\.0 \| 36\.3 \| 18\.1 \| 24\.2 \|/);
  assert.match(sec, /none is an approved gameplay value/);
  assert.match(sec, /1,?241|1241 BVU/);
});

test('DR-13 and RF-69 to RF-74 are recorded with their classes', () => {
  assert.match(reg, /DR-13[^\n]*Author decision: approved provisionally 2026-12-09, Option B; the 25% share is an unsourced adjustable assumption; not validated, reconciled or publication-ready/);
  const B = /Blocking \(property chapters\); blocks economic-system validation \|$/, N = /Nonblocking, deferred \|$/;
  const cls = { 69: N, 70: /Closed \(RF-70, 2026-12-09\) \|$/, 71: N, 72: N, 73: N, 74: N };
  for (const [n, re] of Object.entries(cls)) {
    const row = rf.split('\n').find((l) => l.startsWith(`| RF-${n} |`));
    assert.ok(row, n);
    assert.match(row, re);
    assert.match(row, /unresolved for final publication review/);
  }
  assert.match(rf.split('\n').find((l) => l.startsWith('| RF-70 |')), /18\.1 rations per field-day/);
  assert.match(rf.split('\n').find((l) => l.startsWith('| RF-58 |')), /Blocking \(property chapters\); blocks economic-system validation \|$/);
  assert.equal(rf.split('\n').filter((l) => /^\| RF-(10[2-9]|1[1-9][0-9]) /.test(l)).length, 0);
});
