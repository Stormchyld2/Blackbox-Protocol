import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const d = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/labor_budget.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F20D-Dead-Zone-Household-Food-Production.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const f20a = readFileSync('Rules/World-Systems/F20A-Agricultural-Production-Procedure.md', 'utf8');
const near = (a, b, t = 0.06) => assert.ok(Math.abs(Number(a) - b) <= t, `${a} vs ${b}`);

// independent arithmetic from the approved F20A parameters
const USABLE = 365 * 6 / 7 * 0.85;           // 265.9 -> 266 reference
const U = 266, CH = 0.4 * U, PROD = U - CH, MAINT = 60, W = 2, P = 4 / 3;
const C = [[900, 1500, 0.10, 0.05, 0.05, 0.6, 56], [5980, 350, 0.15, 0, 0.15, 0.2, 190], [712, 1550, 0.08, 0.02, 0.03, 0.2, 118]];
const net = C.map(([y, k, s, p, st]) => y * k / 2000 * (1 - s) * (1 - p - st));
const inv = C.reduce((a, r, i) => a + r[5] / net[i], 0);
const perAcre = 1 / inv;
const share = C.map((r, i) => (r[5] / net[i]) / inv);
const fd = C.reduce((a, r, i) => a + share[i] * r[6] / 8, 0);
const acresFor = (paid, persons = 4) => (persons * 365 - paid * W / P) / perAcre;

test('159.6 is productive days after household work, not paid employment or agricultural labor', () => {
  assert.ok(Math.abs(USABLE - U) < 0.2);
  assert.equal(d.meaning.productiveDays, '159.6');
  assert.equal(d.meaning.householdWorkDays, '106.4');
  near(PROD, 159.6);
  assert.equal(d.meaning.sourceTextPresent, true);
  assert.equal(d.meaning.paidWorkDaysDefinedInF20A, false);
  assert.match(d.meaning.meaning, /not a seasonal limit and not a paid-work allowance/);
  for (const t of ['266 usable', '40%', '160 productive', '40 field-days']) assert.ok(f20a.includes(t) || f20a.includes(t.replace('266 usable', '266')), t);
});

test('the 1.88-acre example needs 266 paid days and overruns the shared budget', () => {
  const e = d.existing;
  near(fd, 11.30, 0.01);
  near(e.fieldDays, 1.88 * fd, 0.15);
  const need = 2 * CH + MAINT + 266 + 1.88 * fd;
  near(e.totalDaysRequired, need, 0.3);
  assert.equal(e.totalDaysAvailable, '532.0');
  near(e.shortfallDays, need - 532, 0.3);
  assert.equal(e.feasible, false);
  assert.equal(e.ifAllHouseholdWorkWereCarriedByTheOtherWorker.feasible, false);
  assert.equal(e.deficit, '1061');
  assert.equal(e.purchasedRations, '399');
});

test('the conditional table is not supported by canonical text', () => {
  const t = d.conditionalTable;
  assert.equal(t.supported, false);
  assert.match(JSON.stringify(t), /106\.4/);
  assert.match(JSON.stringify(t), /not remaining paid employment|not supported/);
});

test('acreage depends on paid days; 1.88 acres is right only at 266 paid days', () => {
  const r = d.recalc188;
  for (const row of r.requiredAcresByPaidDays) near(row.acresNeeded, acresFor(Number(row.paidDays)), 0.011);
  near(acresFor(266), 1.88, 0.02);
  near(acresFor(159.6), 2.17, 0.011);
  assert.equal(r.foodWith188AcresAndPaid159_6, '1298');
  assert.equal(r.deficitWith188Acres, '162');
  assert.equal(r.acresOneFarmerCanWorkBySeason, '8.17');
});

test('five scenarios: separate worker budgets, no overlap, conservation', () => {
  const S = d.scenarios;
  const all = [];
  for (const [k, v] of Object.entries(S)) {
    if (v.workers) all.push(v);
    else for (const x of Object.values(v)) if (x && x.workers) all.push(x);
  }
  assert.ok(all.length >= 6);
  for (const s of all) for (const w of s.workers) {
    const sum = ['household', 'maintenance', 'field', 'paid', 'other'].reduce((a, k) => a + Number(w[k]), 0);
    near(w.allocated, sum, 0.11);
    near(Number(w.allocated) + Number(w.unallocated), 266, 0.11);
    assert.equal(w.withinBudget, true);
    assert.equal(w.available, '266.0');
  }
  const s1 = S['1 full paid employment, no agriculture'];
  near(s1.workers[0].paid, PROD, 0.06);
  near(s1.workers[1].paid, PROD - MAINT, 0.06);
  const s3 = S['3 mixed employment and agriculture, non-overlapping'];
  near(s3.workers[0].paid, 159.6, 0.06);
  near(s3.workers[1].field, acresFor(159.6) * fd, 0.2);
  const s4 = S['4 household with three eligible workers (five persons)'];
  assert.equal(s4.workers.length, 3);
  near(s4.workers[2].field, acresFor(319.2, 5) * fd * 1, 0.5);
  const s5 = S['5 seasonally restricted agricultural labor'];
  near(s5.oneFarmer.workers[1].field, 6 * fd, 0.1);
  near(s5.twoFarmers.workers[0].field, 3 * fd, 0.1);
  assert.equal(s5.maxAcresOneFarmerBySeason, '8.17');
  assert.equal(s5.oneFarmer.workers[1].withinBudget, true);
});

test('single-worker paths: field work is not assumed to leave 266 paid days', () => {
  const s = d.singleWorker;
  const j = JSON.stringify(s);
  assert.match(j, /"paidJobsAssumed":\s*false/);
  const row = Object.entries(s).find(([k]) => /3 one worker, 1\.88/.test(k))[1];
  near(row.paid, U - CH - MAINT - 1.88 * fd, 0.2);
  near(row.wageBVU, row.paid * W, 0.3);
  near(row.surplusOrDeficitFourPersons, Number(row.foodRations) - 1460, 1.1);
});

test('RF-70: equal-day ratios replace the mismatched-period ratio and do not close the finding', () => {
  const r = d.rf70;
  near(r.reproduction.dividedBy266Wage, 14.5, 0.06);
  near(r.reproduction.dividedBySameDaysWage, 24.2, 0.06);
  near(r.perFieldDay.netOverWage, perAcre / fd / W, 0.06);
  near(r.perFieldDay.tenantOverWage, 0.75 * perAcre / fd / W, 0.06);
  near(r.perFieldDay.landlordOverWage, 0.25 * perAcre / fd / W, 0.06);
  near(r.sameBudgetYear.farmNetOwnerOverWageBudget, 18.6, 0.06);
  near(r.sameBudgetYear.tenantOverWageBudget, 14.0, 0.06);
  assert.match(JSON.stringify(r.notEquivalent), /different periods/);
});

test('documentation and registers state the verified facts and keep blocking findings open', () => {
  assert.match(doc, /## 11\. Shared annual labor budget \(RF-86/);
  assert.match(doc, /## 12\. RF-70 reassessment/);
  assert.match(doc, /560\.1 days against 532 available \(28\.1 short\)/);
  assert.match(doc, /24\.2 to 24\.9 times/);
  assert.match(doc, /159\.6 excess\) is \*\*not supported\*\*/);
  const row = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} `));
  assert.match(row('RF-86'), /Closed \(RF-86, 2026-12-09\)/);
  assert.match(row('RF-86'), /closed 2026-12-09 \(F20D 14, labor_ledger\.py\)/);
  assert.match(row('RF-86'), /every affected affordability table now uses the 159\.6-day paid ceiling/);
  assert.doesNotMatch(row('RF-86'), /keeps the 266-day paid ceiling/);
  assert.match(row('RF-70'), /Closed \(RF-70, 2026-12-09\)/);
  assert.match(row('RF-70'), /disparity remains/);
  assert.match(row('RF-93'), /Closed \(RF-93 decision, 2026-12-09\)/);
  assert.equal(row('RF-93').split('|').length, 8);
});

test('RF-93: household work is per working member, applied once, never to household totals', () => {
  const rows = d.householdBasis;
  assert.equal(rows.length, 4);
  rows.forEach((r, i) => {
    const n = i + 1;
    near(r.available, n * 266, 0.06);
    near(r.householdWork, n * CH, 0.06);
    near(r.productive, n * PROD, 0.06);
    assert.equal(r.appliedOncePerMember, true);
    near(r.householdShareOfAvailable, 40, 0.06);
  });
  // a second 40% on the household total would leave less than the sum of member budgets
  near(rows[1].productive, 2 * PROD, 0.06);
  assert.ok(Math.abs(rows[1].productive - 532 * 0.6 * 0.6) > 1);
  assert.match(doc, /Household work basis \(RF-93, approved 2026-12-09\)/);
  assert.match(doc, /never applied a second time to a household total/);
  assert.match(doc, /\*\*Decided 2026-12-09 \(RF-93\): per working member/);
  assert.equal(rf.split('\n').find((l) => l.startsWith('| RF-93 ')).split('|').length, 8);
});
