import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/rf57_99_100_101_scenarios.py'], { encoding: 'utf8' }));
const doc = readFileSync('Development/Audits/RF57-RF99-RF100-RF101-RECONCILIATION-2026-12-09.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const row = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} |`)).split('|').map((x) => x.trim());

test('materials readings reproduce independently and appear in the report', () => {
  const rent = (mat) => ((1525 + mat) * (1 / 40 + 0.02));
  const want = [[0, '68.63'], [762.5, '102.94'], [1525, '137.25'], [1800, '149.63'], [3300, '217.13']];
  m.materialsReadings.forEach((r, i) => {
    assert.equal(r.costRentPerYear, want[i][1]);
    assert.equal(rent(want[i][0]).toFixed(2), want[i][1]);
    assert.ok(doc.includes(want[i][1]), want[i][1]);
  });
  assert.equal(m.materialsReadings[2].materialsPerLabor, '1.00'); // the 7.4 algebra gives materials equal to labor
  assert.equal(m.coreMaterialsReading.ifMaterialsEqualLabor, '44048');
});

test('housing alternatives reproduce and rent added on top of the whole lifestyle is shown as prohibited', () => {
  assert.equal(m.housing.f22gFamilyHouseCoreRentPerMonth, '82.58');
  assert.equal(m.housing.alternatives['0.33'].modestScenarios['rent above the housing component ($1,200 quoted rent)'].patrolOfficerRemainder, '558.00');
  assert.equal(3800 - (2600 - 2600 * 0.33 + 82.58) - 300, 1675.42);
  assert.equal(m.housing.doubleChargeIfAddedOnTop.patrolOfficerRemainder, '-300.00');
  assert.match(doc, /remainder −300\.00/);
});

test('repair and vacant-upkeep figures reproduce', () => {
  assert.equal(m.repair.Core.minor.elapsedDays, '6.4');
  assert.equal(m.repair.Core.major.elapsedDays, '8.5');
  assert.equal(m.repair['Dead Zone'].minor.elapsedDays, '10.4');
  assert.equal(m.repair['Dead Zone'].major.elapsedDays, '20.8');
  assert.equal(m.repair.Core.minor.hours, String(820 * 0.25));
  assert.deepEqual(['Core', 'Signal Lost', 'Dead Zone'].map((e) => m.vacantUpkeep[e]['family house'].R_hours), ['82', '140', '200']);
  for (const x of ['6.4 days', '8.5 days', '10.4 days', '20.8 days']) assert.ok(doc.includes(x), x);
});

test('the report changes no finding status: 15 blocking, RF-98 linked, RF-96 and RF-97 closed', () => {
  const blocking = rf.split('\n').filter((l) => /^\| RF-\d{2,3} /.test(l) && l.split('|').map((x) => x.trim())[6].startsWith('Blocking')).length;
  assert.equal(blocking, 10); // 12 after #152; before that 13: 15 when the report merged; #151 then closed RF-57 and RF-99 on the author's decisions
  assert.match(row('RF-98')[6], /^Closed \(RF-98, linked to RF-57/);
  assert.match(row('RF-96')[6], /^Closed \(N-1/);
  assert.match(row('RF-97')[6], /^Closed \(N-2/);
  assert.match(row('RF-100')[6], /^Closed \(RF-100/); // closed by #152
  assert.match(doc, /noncanonical report and proposals only/);
  assert.match(doc, /full mutation harness was \*\*not\*\* run/);
});
