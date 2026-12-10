// RF-62 and RF-64 investigation (2026-12-09): read-only reproduction and source checks. Nothing here changes a wage, finding or rule.
import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const d = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/wage_authority_review.py'], { encoding: 'utf8' }));
const doc = readFileSync('Development/Audits/RF62-RF64-WAGE-AUTHORITY-INVESTIGATION-2026-12-09.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const row = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} |`));

test('every quoted source statement still exists in its source', () => {
  assert.equal(d.sources.length, 18);
  for (const s of d.sources) assert.equal(s.present, true, `${s.id} ${s.file}`);
});

test('the current wage table is reproduced from monthly income and 21.7, independently', () => {
  const monthly = { 1: 2200, 2: 2600, 3: 3750, 4: 5750, 5: 9000 };
  for (const [l, m] of Object.entries(monthly)) {
    assert.equal(d.currentTable[l], (Math.round((m / 21.7) * 100) / 100).toFixed(2));
    assert.ok(doc.includes(d.currentTable[l]), `report lists ${d.currentTable[l]}`);
  }
  assert.equal(d.days.divisor21_7_annual, '260.4');
  assert.equal(d.days.differencePercent, '2.15');
  assert.equal(d.days.level3AnnualOn260_4, '45000');
  assert.equal(d.days.level3AnnualOn266, '45967');
});

test('interpretation effects match the report and the independent arithmetic', () => {
  const v = d.variants;
  assert.equal(v.A_current_DR12.familyHouseCoreLaborOnly, '22024');
  assert.equal(v.C_divisor_266_over_12.wages['1'], (Math.round((2200 / (266 / 12)) * 100) / 100).toFixed(2));
  for (const [k, x] of Object.entries(v)) {
    assert.ok(doc.includes(Number(x.familyHouseCoreLaborOnly).toLocaleString('en-US')), `${k} house value in the report`);
    for (const w of Object.values(x.wages)) assert.ok(doc.includes(w), `${k} wage ${w}`);
  }
  // the one-band-per-level reading raises every level by one band step; the +10% case is exactly proportional
  assert.equal(v.E_employer_cost_plus_10pct_illustrative.changeAgainstCurrent, '10.0');
  assert.equal(d.familyHouse.SignalLost.replacementLaborOnly, '37602');
  assert.equal(d.rounding.bothModesAgree, true);
});

test('Signal Lost scaling illustration and the stated purchasing-power ratios', () => {
  assert.equal(d.signalLostScaling['x1.25'].wageToPriceRatioUnscaled, '0.800');
  assert.equal(d.signalLostScaling['x2'].wageToPriceRatioUnscaled, '0.500');
  assert.equal(d.signalLostScaling['x2'].level1DailyWageIfScaled, '202.76');
  assert.match(doc, /0\.80 at x1\.25, 0\.50 at x2/);
});

test('the investigation report stays labelled as such; RF-62 and RF-64 were closed by the later author decisions (F22G 9a) and the other wage findings stay open', () => {
  assert.match(row('RF-62'), /Closed \(RF-62, 2026-12-09\) \|$/);
  assert.match(row('RF-64'), /Closed \(RF-64, 2026-12-09\) \|$/);
  for (const id of ['RF-63', 'RF-66', 'RF-68']) assert.match(row(id), /Nonblocking, deferred \|$/);
  for (const id of ['RF-65', 'RF-67']) assert.match(row(id), /Closed \(M2, 2026-12-10\) \|$/);
  assert.equal(rf.split('\n').filter((l) => /^\| RF-\d{2,3} /.test(l) && l.split('|').map((x) => x.trim())[6].startsWith('Blocking')).length, 0);
  assert.match(doc, /investigation and decision proposals, not canon, not approved/);
  assert.match(doc, /## 9\. Proposed wording, \*\*not approved\*\*/);
  assert.match(doc, /\*\*Stop\.\*\* Nothing was implemented\./);
  assert.match(d.unchanged, /no wage, band, divisor, table, finding status or rule was changed/);
  const f22g = readFileSync('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md', 'utf8');
  assert.match(f22g, /daily wage = F18A net monthly take-home income ÷ 21\.7 working days/);
});

test('RF-62 and RF-64 decisions are implemented in F22G 9a, F18C, F18A and F22B; no value, Dead Zone wage or Signal Lost multiplier changed', () => {
  const f22g = readFileSync('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md', 'utf8');
  const sec = f22g.split('## 9a.')[1].split('## 10.')[0];
  for (const [l, w] of [['I', '101.38'], ['II', '119.82'], ['III', '172.81'], ['IV', '264.98'], ['V', '414.75']]) assert.ok(sec.includes(`| ${l} | ${w} |`), `level ${l}`);
  for (const [l, w] of Object.entries(d.currentTable)) assert.ok(sec.includes(`| ${['', 'I', 'II', 'III', 'IV', 'V'][l]} | ${w} |`));
  assert.match(sec, /Net take-home pay is the simplified game basis for labor cost\. Employer taxes, benefits and overhead are outside the current model\./);
  assert.match(sec, /not a universal occupational salary/);
  assert.match(sec, /Cents, halves up/);
  assert.match(sec, /separate from the 266 days|are a separate allowance used for agricultural and Dead Zone time budgets/);
  assert.match(sec, /Signal Lost inherits the Core daily reference wage table in nominal dollars\./);
  assert.match(sec, /the recorded wage takes precedence\. There is no universal numerical cap on that discretion/);
  assert.match(sec, /No wage is scaled automatically by scarcity, inflation, emergency conditions or F18C market-state factors/);
  assert.match(sec, /Employment availability, the wage agreed and whether it is actually paid are three separate matters/);
  assert.match(sec, /2, 3, 5, 8 and 12 BVU/);
  assert.match(readFileSync('Rules/World-Systems/F18C-Signal-Lost-Market-Procedure.md', 'utf8'), /no market state, scarcity or crisis factor changes a wage automatically/);
  assert.match(readFileSync('Mechanics/Equipment-and-Economy/F18A-Lifestyle-and-Income-Calibration.md', 'utf8'), /the GM's recorded wage overrides it/);
  assert.match(readFileSync('Rules/World-Systems/F22B-Property-Acquisition-and-Operating-Costs.md', 'utf8'), /not a universal salary; Signal Lost may use the wage the GM's employment record states/);
  // unchanged values and Dead Zone wages: the valuation output equals the pre-decision output
  const pv = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/property_valuation.py'], { encoding: 'utf8' }));
  assert.deepEqual(pv.wagesPerDay.Core, { 1: '101.38', 2: '119.82', 3: '172.81', 4: '264.98', 5: '414.75' });
  assert.deepEqual(pv.wagesPerDay['Dead Zone'], { 1: '2', 2: '3', 3: '5', 4: '8', 5: '12' });
  assert.equal(pv.examples.residential.Core.replacementLaborOnly, '22024');
  assert.equal(pv.examples.residential.Core.costRentPerYear, '991');
  assert.deepEqual(pv.blendedWagePerDay.Core, { 1: '110.60', 2: '113.37', 3: '127.77', 4: '160.14', 5: '214.87' });
  // Signal Lost uses the same per-day wage as Core (hours differ by the DR-07 era factor, the wage does not)
  assert.equal(d.familyHouse.SignalLost.blendedDailyWage, d.familyHouse.Core.blendedDailyWage);
  // the other wage findings are not closed by implication
  for (const id of ['RF-63', 'RF-66', 'RF-68']) assert.match(row(id), /Nonblocking, deferred \|$/);
  for (const id of ['RF-65', 'RF-67']) assert.match(row(id), /Closed \(M2, 2026-12-10\) \|$/);
});
