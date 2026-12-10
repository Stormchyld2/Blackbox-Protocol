import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const d = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/household_cycle.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F20D-Dead-Zone-Household-Food-Production.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const S = d.scenarios;
const c = (k) => { const x = S[k]; return x.cycle || x; };

// independent arithmetic from the F20A crop table: [yield lb, kcal lb, seed, process, storage, diet weight, field hours]
const C = [[900, 1500, 0.10, 0.05, 0.05, 0.6, 56], [5980, 350, 0.15, 0, 0.15, 0.2, 190], [712, 1550, 0.08, 0.02, 0.03, 0.2, 118]];
const net = C.map(([y, k, s, p, st]) => y * k / 2000 * (1 - s) * (1 - p - st));
const inv = C.reduce((a, r, i) => a + r[5] / net[i], 0);
const perAcre = 1 / inv;                                              // 562.88 net rations an acre (ration-share)
const share = C.map((r, i) => (r[5] / net[i]) / inv);                 // acre shares
const daysPerAcre = C.reduce((a, r, i) => a + share[i] * r[6] / 8, 0); // field-days an acre
const near = (a, b, t = 0.06) => assert.ok(Math.abs(Number(a) - b) <= t, `${a} vs ${b}`);

test('owner and tenant cases follow independent arithmetic', () => {
  const a = c('1 owned-land farming household');
  near(a.production, 3 * perAcre);
  near(a.closingStore, (3 * perAcre - 1460) * 0.9);
  assert.equal(a.unmet, '0.0');
  assert.equal(a.reserveMetByStore, false);
  near(a.requiredFieldDays, 3 * daysPerAcre);
  const t = c('2 tenant farming household');
  near(t.production, 4 * perAcre);
  near(t.tenantObligation, 4 * perAcre * 0.25);
  near(t.retained, 4 * perAcre * 0.75);
  assert.equal(t.tenantHarvest, t.production);
  const f = c('10 tenant household, crop failure');
  near(f.production, 4 * perAcre * 0.2);
  near(f.tenantObligation, 4 * perAcre * 0.2 * 0.25);
  const z = c('10b tenant household, no harvest (no field work)');
  assert.equal(z.production, '0.0');
  assert.equal(z.tenantObligation, '0.0');
});

test('wage cases: landless, mixed, interrupted and unemployed', () => {
  assert.equal(c('3 mixed farming and wage household').wagesBVU, '300.0');
  near(c('3 mixed farming and wage household').purchasedRations, 300 / (4 / 3));
  near(c('3 mixed farming and wage household').production, 2.2 * perAcre);
  const l = c('4 landless employed household');
  assert.equal(l.production, '0.0');
  near(l.eaten, 225);
  near(l.unmet, 1235);
  const u = c('5 landless unemployed household');
  assert.equal(u.wagesBVU, '0.0');
  assert.equal(u.unmet, '1460.0');
  assert.deepEqual(u.members.a.standard, { deprived: 4, severelyDeprived: 7, critical: 21 });
  const i = c('8 household with interrupted employment');
  near(i.paidDays, 100 * 266 / 365);
  near(i.wagesBVU, 2 * 100 * 266 / 365);
  assert.match(i.notes[0], /fall outside the position's days or expiry and earn nothing/);
});

test('the tenant share falls on tenant acres only and a seller\'s stock limits purchases', () => {
  const m = c('13 household with owned and tenant land');
  near(m.production, 3 * perAcre);
  near(m.tenantHarvest, 2 * perAcre);
  near(m.tenantObligation, 2 * perAcre * 0.25);
  const s = c('14 landless employed, seller holds 100 rations');
  near(s.purchasedRations, 100);
  near(s.moneyCarried, 300 - 100 * 4 / 3);
  near(s.unmet, 1360);
});

test('shortage, no plots, inadequate labor, overlap and plot competition', () => {
  near(c('6 household with insufficient food (poor year)').production, 3 * perAcre * 0.6);
  near(c('6 household with insufficient food (poor year)').unmet, 1460 - 3 * perAcre * 0.6);
  assert.equal(S['7 household with no available plots'].allocation.ok, false);
  assert.match(S['7 household with no available plots'].allocation.reason, /default available plots: zero/);
  const l = c('9 household with inadequate agricultural labor');
  near(l.workedFraction, 10 / (3 * daysPerAcre), 0.002);
  near(l.production, 3 * perAcre * 10 / (3 * daysPerAcre));
  const o = c('12 overlapping time assignments');
  assert.match(o.errors[0], /overlapping time rejected/);
  assert.equal(o.completedFieldDays, '20.0');
  const p = S['11 multiple households, one plot'];
  assert.equal(p.first.ok, true);
  assert.equal(p.second.ok, false);
  assert.match(p.second.reason, /double allocation refused: 1.00 acres free of 5.00/);
  assert.equal(p.secondSmaller.ok, true);
  assert.equal(p.third.ok, false);
  assert.equal(p.free, '0');
});

test('conservation, no negatives, no double counting across cycles, explicit distribution', () => {
  for (const [k, v] of Object.entries(S)) {
    const r = v.cycle || v;
    if (!r.checks) continue;
    for (const [n, ok] of Object.entries(r.checks)) assert.equal(ok, true, `${k} ${n}`);
  }
  const t = d.twoCycles;
  near(t.cycle2.available, Number(t.cycle1.closingStore) + 3 * perAcre, 0.15);
  near(t.cycle2.closingStore, (Number(t.cycle2.available) - 1460) * 0.9, 0.15);
  assert.match(t.rule, /unmet food is not a debt|unmet food is not carried as a debt/);
  const e = d.explicitDistribution;
  assert.deepEqual(e.declared, { a: '365.0', b: '365.0', c: '100.0', d: '0.0' });
  const each = Number(e.available) / 4;
  assert.equal(Number(e.equalDefault.a), Math.round(each * 10) / 10);
});

test('time budget: 266 usable days, 106.4 household share, 159.6 productive', () => {
  const b = d.dayBasis;
  assert.equal(b.choresPerWorker, '106.4');
  assert.equal(b.productiveDaysPerWorker, '159.6');
  assert.equal(b.level1PaidYearAtProductiveDays, '319.2');
  assert.equal(b.rationsAtGrain, '239.4');
  assert.equal(b.overstatementFactor, '1.67');
  assert.equal(b.farmReturnPerWorkerYearOverWageAtProductiveDays, '24.2');
  assert.equal(d.verification188.acresRationShare, '1.88');
  assert.equal(d.verification188.acresAcreShare, '1.84');
  assert.equal(d.verification188.feasibleUnderSharedBudget, false);
  assert.match(d.unchanged, /no plot, job, aid or food entitlement is created/);
});

test('F20D states the approved rules, defaults and limits', () => {
  assert.match(doc, /Status: \*\*Proposed \(P\), not canonical; rules approved by the author \(DR-26C, 2026-12-09\)/);
  assert.match(doc, /\*\*25% of the net rations actually harvested\*\* on the tenant acres, \*\*in kind\*\*/);
  assert.match(doc, /no harvest means no payment; fallow is not charged separately/);
  assert.match(doc, /are already deducted in the net rations and are not deducted again from the payment/);
  assert.match(doc, /\*\*Default available plots: zero\*\*/);
  assert.match(doc, /\*\*Default paid work: zero\.\*\*/);
  assert.match(doc, /the same acreage is never allocated twice/);
  assert.match(doc, /available food is shared equally among members, each capped at their ration requirement/);
  assert.match(doc, /The default additional margin is \*\*zero\*\*/);
  assert.match(doc, /is \*\*not\*\* a retail price/);
  assert.match(doc, /the purchase is \*\*not made\*\* and the missing value is flagged/);
  assert.match(doc, /overlapping paid and agricultural time is refused/);
  assert.match(doc, /unmet food is a shortage, never a debt, and is not added to next year's need/);
  assert.match(doc, /so these households do not succeed/);
  assert.match(doc, /the landless household cannot feed itself/);
  assert.match(doc, /Case 7:/);
  assert.match(doc, /25% of 1125\.7 is 281\.4 rations, not 25% of the whole harvest/);
  assert.match(doc, /the seller holds 100, so 100 are bought, 166\.7 BVU is carried and 1,360 rations stay unmet/);
  assert.match(doc, /The household-production mechanics are \*\*not\*\* complete/);
  for (const n of ['1. **Members and needs.', '2. **Land, stocks and employment.', '3. **Assign non-overlapping labor.', '4. **Production from completed work.', '5. **Tenant obligations.', '6. **Wages and other confirmed resources.',
    '7. **Purchases.', '8. **Allocate food**', '9. **Existing consequences.', '10. **Carry forward.']) assert.ok(doc.includes(n), n);
});

test('findings: closed rows, retained rows, new RF-86 to RF-92 and register note', () => {
  const C = /Closed \(DR-26C, 2026-12-09\) \|$/, B = /Blocking \(property chapters\); blocks economic-system validation \|$/, N = /Nonblocking, deferred \|$/;
  const cls = { 75: C, 76: C, 77: C, 79: C, 80: C, 81: C, 82: C, 84: C, 85: C, 83: /Closed \(G2, 2026-12-10\) \|$/, 78: N, 86: /Closed \(RF-86, 2026-12-09\) \|$/, 87: /Closed \(RF-87 decision, 2026-12-09\) \|$/, 88: N, 89: N, 90: /Closed \(RF-90 decision, 2026-12-09\) \|$/, 91: N, 92: N, 70: /Closed \(RF-70, 2026-12-09\) \|$/ };
  for (const [n, re] of Object.entries(cls)) {
    const row = rf.split('\n').find((l) => l.startsWith(`| RF-${n} |`));
    assert.ok(row, n);
    assert.match(row, re, n);
  }
  for (const n of [86, 88, 89, 91, 92]) assert.match(rf.split('\n').find((l) => l.startsWith(`| RF-${n} |`)), /unresolved for final publication review/);
  assert.match(rf.split('\n').find((l) => l.startsWith('| RF-86 |')), /overstate by 1\.67 times/); // the finding text is kept; its status is Closed
  assert.match(reg, /DR-26C \(2026-12-09\): the eight household rules are approved and implemented in F20D[^\n]*RF-70 stays blocking/);
  assert.match(rf, /A row marked \*\*Closed\*\* names the decision/);
  assert.equal(rf.split('\n').filter((l) => /^\| RF-(10[6-9]|1[1-9][0-9]) /.test(l)).length, 0);
});
