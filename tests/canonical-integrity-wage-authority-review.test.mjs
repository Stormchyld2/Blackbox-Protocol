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

test('the investigation changes no finding or rule: RF-62 and RF-64 stay Blocking and the report is labelled not approved', () => {
  assert.match(row('RF-62'), /Blocking \(property chapters\); blocks wage-system validation \|$/);
  assert.match(row('RF-64'), /Blocking \(Core and Signal Lost property chapters\); blocks wage-system validation \|$/);
  assert.equal(rf.split('\n').filter((l) => /^\| RF-\d\d /.test(l) && l.split('|').map((x) => x.trim())[6].startsWith('Blocking')).length, 17);
  assert.match(doc, /investigation and decision proposals, not canon, not approved/);
  assert.match(doc, /## 9\. Proposed wording, \*\*not approved\*\*/);
  assert.match(doc, /\*\*Stop\.\*\* Nothing was implemented\./);
  assert.match(d.unchanged, /no wage, band, divisor, table, finding status or rule was changed/);
  const f22g = readFileSync('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md', 'utf8');
  assert.match(f22g, /daily wage = F18A net monthly take-home income ÷ 21\.7 working days/);
});
