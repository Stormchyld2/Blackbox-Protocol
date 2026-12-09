import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const d = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/household_production.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F20D-Dead-Zone-Household-Food-Production.md', 'utf8');
const f20c = readFileSync('Rules/World-Systems/F20C-Dead-Zone-Supplemental-Subsistence-Proposals.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const f22g = readFileSync('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md', 'utf8');
const f20a = readFileSync('Rules/World-Systems/F20A-Agricultural-Production-Procedure.md', 'utf8');

// independent arithmetic from the F20A crop table: [yield lb, kcal lb, seed, process, storage, diet weight]
const C = [[900, 1500, 0.10, 0.05, 0.05, 0.6], [5980, 350, 0.15, 0, 0.15, 0.2], [712, 1550, 0.08, 0.02, 0.03, 0.2]];
const net = C.map(([y, k, s, p, st]) => y * k / 2000 * (1 - s) * (1 - p - st));
const rationShare = 1 / C.reduce((a, c, i) => a + c[5] / net[i], 0);
const acreShare = C.reduce((a, c, i) => a + c[5] * net[i], 0);
const deficit = 1460 - 2 * 266 / (4 / 3);

test('the two readings of the mix and the 1.84 verification case are reproduced independently', () => {
  assert.equal(Math.round(rationShare * 10) / 10, Number(d.basis.rationShareNetPerAcre));
  assert.equal(Math.round(acreShare * 10) / 10, Number(d.basis.acreShareNetPerAcre));
  assert.equal(d.basis.acreShareNetPerAcre, '575.7');
  assert.equal(d.basis.rationShareNetPerAcre, '562.9');
  assert.equal(Math.round(deficit), 1061);
  assert.equal(Math.round(deficit / acreShare * 100) / 100, Number(d.examples.C.verification.acreShareBasis));
  assert.equal(d.examples.C.verification.acreShareBasis, '1.84');
  assert.equal(Math.round(deficit / rationShare * 100) / 100, Number(d.examples.C.verification.rationShareBasis));
  assert.equal(d.examples.C.plans['1'].cultivatedAcres, '1.88');
  assert.match(f22g, /about 576 net rations in the F20A mix/);
  assert.match(f20a, /A household needs 1 ration per person per day/);
});

test('examples A to E reproduce from the existing mechanics', () => {
  const e = d.examples;
  assert.equal(e.A.plan.cultivatedAcres, '3.11');
  assert.equal(e.A.plan.production, '1752');
  assert.equal(e.A.plan.spareDaysYear, '224');
  assert.equal(e.A.noMargin.cultivatedAcres, '2.59');
  assert.equal(Math.round(4 * 365 * 1.2 / rationShare * 100) / 100, Number(e.A.plan.cultivatedAcres));
  assert.equal(e.A.years[1].unmet, '146');
  assert.equal(e.B.share.cultivatedAcres, '4.15');
  assert.equal(Math.round(e.A.plan.cultivatedAcres / 0.75 * 100) / 100, Number(e.B.share.cultivatedAcres));
  assert.equal(e.B.share.tenantObligationRations, '584');
  assert.equal(e.B.yearsFixed[1].unmet, '387');
  assert.equal(e.B.yearsShare[1].unmet, '146');
  assert.equal(e.C.plans['1'].purchasedRations, '399');
  assert.equal(e.C.plans['0.5'].cultivatedAcres, '2.24');
  assert.equal(e.C.plans['0'].cultivatedAcres, '2.59');
  assert.equal(e.C.tenantShareFullEmployment.cultivatedAcres, '2.51');
  assert.equal(e.D.plan.unmet, '1061');
  assert.equal(e.D.plan.cultivatedAcres, '0.00');
  assert.deepEqual(e.D.counters.standard.dayReached, { deprived: 4, severelyDeprived: 7, critical: 21 });
  assert.equal(e.D.counters.advanced.dayReached.critical, 29);
  assert.equal(e.E.plan.unmet, '1460');
  assert.deepEqual(e.E.counters.advanced.dayReached, { deprived: 4, severelyDeprived: 7, critical: 21 });
});

test('tenant payment readings differ in a bad year and are marked unauthorized', () => {
  const r = d.tenantPaymentReadings;
  assert.equal(r.authorized, false);
  assert.equal(r.readings.unfavorable.tenantKeepsShare, '253.3');
  assert.equal(r.readings.unfavorable.tenantKeepsFixed, '193.7');
  assert.equal(r.readings.failure.tenantKeepsFixed, '0.0');
  assert.equal(r.readings.normal.shareReading, '140.7');
});

test('the procedure creates no value, rate, share, rent or entitlement', () => {
  assert.match(d.unchanged, /no tenancy payment, plot entitlement or relief is created/);
  assert.match(f22g, /\| 1 \| 101\.38 \| 2 \| 110\.60 \| 2\.50 \|/);
  assert.match(f22g, /\*\*144 BVU per cultivated acre per year\*\*/);
  assert.match(f22g, /landlord share \(25%\)/);
  assert.match(f20a, /1 BVU is the reference value of a standard adult daily food ration/);
});

test('F20D is provisional documentation, not executable for tenants, with access not guaranteed', () => {
  assert.match(doc, /^# F20D[^\n]*\n\nStatus: \*\*Proposed \(P\), not canonical; provisional documentation only \(DR-26B, 2026-12-09\)\.\*\*/);
  assert.match(doc, /The procedure is not executable for tenants\*\* until the tenant payment rule \(RF-79\) is approved/);
  assert.match(doc, /Access to a plot is permitted but not automatic or guaranteed/);
  assert.match(doc, /No settlement is assumed to have plots, and no free land is granted/);
  assert.match(doc, /1\.84 is a verification case, not a household allocation/);
  assert.match(doc, /No emergency aid, free food or guaranteed employment is invented, and neither example succeeds/);
  assert.match(doc, /wages buy 399; \*\*unmet 1061\*\* a year/);
  assert.match(doc, /\*\*unmet 1460\*\* a year/);
  assert.match(doc, /Smallest rule proposed for approval \(not adopted\)/);
  assert.match(doc, /RF-70 stays \*\*blocking\*\*/);
  assert.match(doc, /RF-76 stays \*\*blocking\*\*/);
  assert.match(doc, /Passing tests shows structure; it does not show landless, tenant or mixed households are playable/);
  for (const h of ['Food requirement', 'Stored food and purchases', 'Deficit', 'Tenant obligation', 'Cultivated acreage', 'Labor', 'Year ledger', 'Shortage and insufficient land or labor']) assert.ok(doc.includes(`**${h}`), h);
});

test('B1 stays deferred in F20C and DR-26B is recorded', () => {
  assert.match(f20c, /B1 in-kind compensation is deferred\*\* and kept as a possible future employment-contract mechanic/);
  assert.match(f20c, /Do not add daily rations to wages, change crew costs or change rental calculations/);
  assert.match(reg, /DR-26B \(2026-12-09\): B2 household production approved as the preferred mechanism, B1 deferred[^\n]*RF-70 and RF-76 stay blocking/);
});

test('RF-79 to RF-85 are recorded with classes; RF-70 and RF-76 stay blocking', () => {
  const B = /Blocking \(property chapters\); blocks economic-system validation \|$/, N = /Nonblocking, deferred \|$/;
  const cls = { 79: B, 80: N, 81: N, 82: B, 83: N, 84: N, 85: N };
  for (const [n, re] of Object.entries(cls)) {
    const row = rf.split('\n').find((l) => l.startsWith(`| RF-${n} |`));
    assert.ok(row, n);
    assert.match(row, re);
    assert.match(row, /unresolved for final publication review/);
  }
  assert.match(rf.split('\n').find((l) => l.startsWith('| RF-79 |')), /253\.3 rations an acre under a harvest share and 193\.7 under a fixed 144/);
  for (const n of [70, 76]) assert.match(rf.split('\n').find((l) => l.startsWith(`| RF-${n} |`)), B);
  assert.equal(rf.split('\n').filter((l) => /^\| RF-(8[6-9]|9\d) /.test(l)).length, 0);
});
