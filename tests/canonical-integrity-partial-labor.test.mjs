import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const d = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/partial_labor.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F20D-Dead-Zone-Household-Food-Production.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const near = (a, b, t = 0.06) => assert.ok(Math.abs(Number(a) - b) <= t, `${a} vs ${b}`);

// independent arithmetic from the F20A crop table
const C = [[900, 1500, 0.10, 0.05, 0.05, 0.6, 56, 0.3, 0.2, 0.5, 3], [5980, 350, 0.15, 0, 0.15, 0.2, 190, 0.3, 0.3, 0.4, 4], [712, 1550, 0.08, 0.02, 0.03, 0.2, 118, 0.3, 0.3, 0.4, 4]];
const net = C.map(([y, k, s, p, st]) => y * k / 2000 * (1 - s) * (1 - p - st));
const inv = C.reduce((a, r, i) => a + r[5] / net[i], 0);
const perAcre = 1 / inv;
const share = C.map((r, i) => (r[5] / net[i]) / inv);
const fd = C.reduce((a, r, i) => a + share[i] * r[6] / 8, 0);
const acres = 1460 / perAcre;
const byQ = [0, 0, 0, 0, 0];
C.forEach((r, i) => { const days = share[i] * r[6] / 8 * acres; byQ[2] += days * r[7] + days * r[8] / 2; byQ[3] += days * r[8] / 2; byQ[r[10]] += days * r[9]; });
const peak = Math.max(...byQ);
const byLabel = (s) => d.cases.find((c) => c.label.startsWith(s));

test('supported area equals completed over required, capped by season, and agrees with the cycle', () => {
  near(fd, 11.30, 0.01);
  near(acres, 2.594, 0.003);
  for (const [lab, f] of [['full', 1], ['half', 0.5], ['a quarter', 0.25], ['no labor', 0]]) {
    const c = byLabel(lab);
    near(c.supportedFraction, f, 0.001);
    near(c.supportedAcres, acres * f, 0.011);
    near(c.production, acres * f * perAcre, 0.11);
    assert.equal(c.production, c.cycleProduction);
    assert.equal(c.supportedFraction, c.cycleWorkedFraction);
  }
  near(byLabel('half').requiredFieldDays, acres * fd, 0.06);
  near(byLabel('ten acres, one').supportedFraction, 39.8 / (10 / acres * peak), 0.001);
  assert.equal(byLabel('ten acres, one').fitsBudgetAfterMaintenance, false);
  assert.equal(byLabel('ten acres, two').supportedFraction, '1.000');
});

test('the supplied example: about 1.30 of 2.59 acres, 730 of 1,460 rations, no second yield penalty', () => {
  assert.equal(d.halfLaborExample.supportedAcres, '1.30');
  assert.equal(d.halfLaborExample.cultivatedAcres, '2.59');
  assert.equal(d.halfLaborExample.halfProduction, '730.0');
  for (const c of d.cases) {
    assert.equal(c.yieldPerAcreReducedAgain, false);
    if (Number(c.supportedAcres) > 0) near(c.netRationsPerSupportedAcre, perAcre, 0.06);
    assert.equal(c.fullYieldPerAcre, d.cases[0].fullYieldPerAcre);
  }
  near(d.cases[0].fullYieldPerAcre, perAcre, 0.06);
});

test('one worker day serves one use and over-assignment is rejected', () => {
  const s = d.sharedDays;
  near(s.workerBudgetAfterHouseholdAndMaintenance, 266 - 106.4 - 60, 0.06);
  near(Number(s.plot1FieldDays) + Number(s.daysLeftForPlot2), Number(s.workerBudgetAfterHouseholdAndMaintenance), 0.06);
  near(Number(s.paidDays) + Number(s.fieldDaysLeftAfterPaid), Number(s.workerBudgetAfterHouseholdAndMaintenance), 0.06);
  assert.equal(s.overAssignedMemberRejected, true);
  assert.match(s.rejection[0], /356\.4 days against 266 usable days/);
});

test('documentation and registers record the approved rule and record RF-70 as closed (RF-86 closed later the same day)', () => {
  assert.match(doc, /## 13\. Partial labor and competencies \(RF-87 and RF-90, approved 2026-12-09\)/);
  assert.match(doc, /Yield per acre is \*\*not\*\* reduced a second time/);
  assert.match(doc, /apply to GM-adjudicated agricultural tasks only/);
  assert.match(doc, /no automatic yield bonus, labor-speed multiplier, acreage increase or penalty/);
  const row = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} `));
  assert.match(row('RF-87'), /Closed \(RF-87 decision, 2026-12-09\)/);
  assert.match(row('RF-90'), /Closed \(RF-90 decision, 2026-12-09\)/);
  assert.match(row('RF-94'), /Nonblocking, deferred/);
  assert.match(row('RF-70'), /Closed \(RF-70, 2026-12-09\)/);
  assert.match(row('RF-86'), /Closed \(RF-86, 2026-12-09\)/);
  for (const id of ['RF-87', 'RF-90', 'RF-94']) assert.equal(row(id).split('|').length, 8);
  assert.match(doc, /\*\*Approved 2026-12-09; see section 13\.\*\*/);
});
