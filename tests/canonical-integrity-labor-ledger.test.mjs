// RF-86 and RF-94 (2026-12-09): shared labor budget in the household scenarios, and the quarterly ledger. Independent arithmetic.
import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const d = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/labor_ledger.py'], { encoding: 'utf8' }));
const f20d = readFileSync('Rules/World-Systems/F20D-Dead-Zone-Household-Food-Production.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const S = Object.values(d.scenarios);
const n = (x) => Number(x);
const USABLE = 266, HH = USABLE * 0.4, PROD = USABLE - HH; // 106.4 charged once per member, 159.6 left
const W = 2, PRICE = 4 / 3, NEED = 1460;
const near = (a, b, m) => assert.ok(Math.abs(n(a) - b) < 0.06, `${m}: ${a} vs ${b}`);

test('the 40% household work is charged exactly once and the budget is 159.6 a member', () => {
  assert.equal(HH.toFixed(1), '106.4');
  assert.equal(PROD.toFixed(1), '159.6');
  assert.equal(d.authority.productiveDays, '159.6');
  assert.equal(d.authority.householdWorkPerWorker, '106.4');
  assert.equal(d.authority.quarterCeiling, '39.78');
  assert.equal(d.authority.residualDays, '0.48'); // 159.6 - 4 x 39.78, displayed, not discarded and not a capacity increase
  assert.equal(d.authority.quarterAvailability, undefined); // no 39.9 convention
  for (const x of S) for (const w of Object.values(x.workers)) for (const v of Object.values(w.quarters)) assert.notEqual(v, '39.90');
  assert.equal(d.authority.growingQuarterFieldLimit, '39.78');
  assert.notEqual(d.authority.productiveDays, (USABLE * 0.6 * 0.6).toFixed(1)); // not applied twice
  for (const s of S) assert.equal(s.productiveDaysPerWorker, '159.6');
});

test('annual conservation: every worker stays within 159.6 and the parts sum to the total', () => {
  for (const s of S) {
    assert.equal(s.withinBudget, true, s.label);
    near(n(s.paidDays) + n(s.agriculturalDays) + n(s.otherProductiveDays), n(s.totalAllocatedLabor), `${s.label} parts`);
    near(s.eligibleWorkers * PROD - n(s.totalAllocatedLabor), n(s.unallocatedProductiveDays), `${s.label} unallocated`);
    for (const [name, w] of Object.entries(s.workers)) {
      assert.ok(n(w.annual) <= PROD + 0.005, `${s.label} ${name}`);
      near(n(w.paid) + n(w.field) + n(w.other), n(w.annual), `${s.label} ${name} sum`);
    }
  }
  assert.equal(d.conservation.every((c) => c.withinBudget && c.eachWorkerWithin), true);
});

test('quarterly conservation and reconciliation with the annual totals', () => {
  for (const s of S) {
    for (const [name, w] of Object.entries(s.workers)) {
      const qs = Object.values(w.quarters).map(n);
      assert.deepEqual(Object.keys(w.quarters).sort(), ['1', '2', '3', '4', 'R'], `${s.label} ${name} quarters and residual line`);
      for (const k of ['1', '2', '3', '4']) assert.ok(n(w.quarters[k]) <= 39.78 + 0.005, `${s.label} ${name} quarter ${k}`);
      assert.ok(n(w.quarters.R) <= 0.48 + 0.005, `${s.label} ${name} residual line`);
      assert.ok(n(w.annual) <= PROD + 0.005, `${s.label} ${name} annual budget`);
      near(qs.reduce((a, b) => a + b, 0), n(w.annual), `${s.label} ${name} quarters sum to annual`);
    }
    for (const r of s.ledgerRows) {
      assert.ok(n(r.field) >= 0 && n(r.other) >= 0 && n(r.paid) >= 0);
      if (r.quarter === 1) assert.equal(n(r.field), 0, 'no field work in winter');
      assert.ok(n(r.field) <= 39.78 + 0.005);
    }
    const byWorker = {};
    for (const r of s.ledgerRows) byWorker[r.worker] = (byWorker[r.worker] || 0) + n(r.field) + n(r.other) + n(r.paid);
    for (const [name, v] of Object.entries(byWorker)) near(v, n(s.workers[name].annual), `${s.label} ledger rows ${name}`);
  }
});

test('one-worker and two-worker paid-only households use 99.6 and 259.2 paid days, not 266', () => {
  const [s1, s2] = S;
  near(s1.paidDays, PROD - 60, 's1 paid'); near(s1.wageIncomeBVU, (PROD - 60) * W, 's1 wage'); near(s1.foodPurchased, (PROD - 60) * W / PRICE, 's1 rations');
  near(s1.surplusOrDeficit, (PROD - 60) * W / PRICE - NEED, 's1 deficit');
  near(s2.paidDays, 2 * PROD - 60, 's2 paid'); near(s2.foodPurchased, (2 * PROD - 60) * W / PRICE, 's2 rations');
  assert.ok(n(s1.paidDays) < 266 && n(s2.paidDays) < 2 * 266);
});

test('farming, mixed and tenant households: acreage, field days and food balance', () => {
  const netPerAcre = 562.87, fieldPerAcre = 11.3029;
  const [, , s3, s4, s5] = S;
  near(s3.cultivatedAcres, NEED / netPerAcre, 's3 acres'); near(s3.agriculturalDays, NEED / netPerAcre * fieldPerAcre, 's3 field days'); near(s3.surplusOrDeficit, 0, 's3 balance');
  const paid4 = PROD, deficit4 = NEED - paid4 * W / PRICE;
  near(s4.paidDays, paid4, 's4 paid'); near(s4.cultivatedAcres, deficit4 / netPerAcre, 's4 acres'); near(s4.surplusOrDeficit, 0, 's4 balance');
  near(s5.cultivatedAcres, NEED / 0.75 / netPerAcre, 's5 acres'); near(s5.tenantObligation, NEED / 0.75 * 0.25, 's5 obligation'); near(s5.foodProduced, NEED, 's5 kept'); near(s5.surplusOrDeficit, 0, 's5 balance');
});

test('insufficient acreage, insufficient employment and partial labor', () => {
  const [, , , , , s6, s7, s8] = S;
  assert.equal(s6.availableAcres, '1.50');
  near(s6.supportedProductionNet, 1.5 * 562.87, 's6 production'); near(s6.surplusOrDeficit, 1.5 * 562.87 - NEED, 's6 deficit');
  assert.equal(n(s6.paidDays), 0); // no employment record, none assumed
  assert.equal(s7.employmentRecordDays, '60.0');
  near(s7.paidDays, 60, 's7 paid'); near(s7.foodPurchased, 60 * W / PRICE, 's7 rations'); assert.ok(n(s7.paidDays) <= n(s7.employmentRecordDays));
  assert.equal(s8.supportedFraction, '0.500');
  near(s8.supportedAcres, 2.59 / 2, 's8 supported acres'); near(s8.supportedProductionNet, NEED / 2, 's8 production');
  assert.equal(s8.quarterDetail.annualRuleFraction, '0.500'); // on time, so both rules agree
  assert.deepEqual(s8.quarterDetail.windows.map((w) => w.completion), ['0.500', '0.500', '0.500', '0.500']);
  for (const s of S) assert.equal(s.tenantObligation === '0.0' || s.label === '5', true);
});

test('defective ledgers are all detected (266 paid days, double household work, overlap, quarter excess, annual mismatch, unsupported production, retroactive work, employment availability)', () => {
  const det = d.defects.detected;
  assert.equal(Object.keys(det).length, 12);
  for (const [k, v] of Object.entries(det)) assert.equal(v, true, k);
  assert.match(d.defects.messages['266 paid days despite the 159.6-day limit'].join(' '), /266\.00 days assigned against 159\.6 productive days/);
  assert.match(d.defects.messages['residual line above 0.48 day'][0], /residual line: 2\.00 days assigned against 0\.48 available/);
  assert.match(d.defects.messages['field days on the residual line'].join(' '), /field days on the residual line/);
  assert.match(d.defects.messages['household work charged twice'][0], /charged 212\.8 days, it is charged once at 106\.4/);
  assert.match(d.defects.messages['annual declared different from the quarters'][0], /declared annual total 100 differs/);
});

test('D-94A: labor counts in the quarter performed; late days credit nothing earlier; windows without a requirement never reduce support', () => {
  const [onTime, half, catchUp, allLate, plantLate] = d.lateCredit;
  assert.equal(onTime.supportedFraction, '1.000'); assert.equal(onTime.lateCreditDaysUnderAnnualRule, '0.00');
  assert.equal(half.supportedFraction, '0.500'); assert.equal(half.annualRuleFraction, '0.500');
  assert.equal(catchUp.supportedFraction, '0.500'); assert.equal(catchUp.annualRuleFraction, '0.698'); assert.equal(catchUp.lateCreditDaysUnderAnnualRule, '3.00');
  assert.equal(allLate.supportedFraction, '0.000'); assert.equal(allLate.annualRuleFraction, '1.000'); assert.ok(n(allLate.lateCreditDaysUnderAnnualRule) > 22);
  assert.equal(plantLate.supportedFraction, '0.000'); // planting done in autumn credits nothing to the spring requirement
  for (const c of d.lateCredit) assert.ok(n(c.supportedFraction) <= n(c.annualRuleFraction) + 1e-9, c.case);
  // independent window arithmetic: grain 7.0, potato 23.8, bean 14.8 field-days an acre, shares plant .30/.30/.30, tend .20/.30/.30, harvest .50/.40/.40 on the 60/20/20 ration split
  const w = onTime.windows;
  assert.equal(w.length, 4); // winter has no window
  for (const x of w) assert.ok(!x.quarters.includes(1));
  assert.deepEqual(w.map((x) => x.quarters), [[2], [2, 3], [3], [4]]);
  assert.equal(w.reduce((t, x) => t + n(x.required), 0).toFixed(1), '29.3');
  assert.equal(w[0].required, '8.80'); assert.equal(w[1].required, '7.67'); assert.equal(w[2].required, '5.61'); assert.equal(w[3].required, '7.24');
  for (const x of w) assert.equal(x.credited, x.required);
  assert.equal(d.seasonal.missing.length, 7);
  assert.equal(d.seasonal.missing[6].id, 'S7'); // tending allocation stays an unresolved RF-94 dependency
  assert.match(d.seasonal.decisions['D-94A'], /approved 2026-12-09 with qualifications and implemented/);
  assert.match(d.seasonal.decisions['D-94B'], /^NOT approved/);
  assert.match(d.seasonal.decisions['D-94C'], /^NOT approved as a convention/);
  assert.match(f20d, /## 16\. Seasonal labor decisions \(D-94A, D-94B, D-94C; 2026-12-09\)/);
  assert.match(f20d, /\*\*D-94B \(not approved, 2026-12-09\)\.\*\*/);
  assert.match(f20d, /\*\*RF-94 stays open and nonblocking\*\* until S1 to S7 are resolved/);
  for (const c of d.lateCredit) assert.ok(f20d.includes(`| ${c.case} | ${c.supportedFraction} | ${c.annualRuleFraction} | ${c.lateCreditDaysUnderAnnualRule} |`), c.case);
});

test('RF-70 effect is reported, RF-70 and RF-86 findings, and the written scenario table equals the tool', () => {
  assert.equal(d.rf70.equalDayRatioNet, '24.9');
  assert.equal(d.rf70.equalDayRatioTenant, '18.7');
  assert.match(d.rf70.effect, /disparity is unchanged; RF-70 was accepted 2026-12-09 as an economic design decision/);
  for (const s of S) assert.ok(f20d.includes(`| ${s.paidDays} | ${s.agriculturalDays} | ${s.otherProductiveDays} | ${s.totalAllocatedLabor} | ${s.availableAcres} / ${s.cultivatedAcres} | ${s.supportedProductionNet} | ${s.wageIncomeBVU} | ${s.foodRequired} | ${s.foodProduced} | ${s.foodPurchased} | ${s.surplusOrDeficit} |`), s.label);
  assert.match(f20d, /## 14\. Affordability on the shared labor budget \(RF-86 correction, 2026-12-09\)/);
  assert.match(f20d, /## 15\. Quarterly labor ledger \(RF-94, 2026-12-09\)/);
  assert.equal(d.inventory.filter((x) => x.corrected).length, 6);
  assert.equal(d.inventory.length, 9);
  const row = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} |`));
  assert.match(row('RF-70'), /Closed \(RF-70, 2026-12-09\)/);
});

test('RF-70 Option A and the RF-94 clarifications (2026-12-09): wording, no income claim, no unsupported split, statuses', () => {
  const f20a = readFileSync('Rules/World-Systems/F20A-Agricultural-Production-Procedure.md', 'utf8');
  const f20b = readFileSync('Rules/World-Systems/F20B-Dead-Zone-Subsistence-Economy-Intent.md', 'utf8');
  for (const t of [f20a.slice(f20a.indexOf('## 9a.'), f20a.indexOf('## 10.')), f20b]) {
    assert.match(t, /primarily supports (\*\*)?household subsistence(\*\*)?/);
    assert.match(t, /established settlement and GM procedures/);
    assert.match(t, /not automatically converted into cash income/);
    assert.match(t, /applicable existing wage and employment procedures/);
    assert.match(t, /production comparison, not an income comparison/);
    assert.match(t, /(does not guarantee profit|guarantee profit)/);
    assert.match(t, /cannot always be sold/);
    assert.match(t, /24\.9/); assert.match(t, /18\.7/);
  }
  // ratios keep their definition and the values are unchanged
  assert.equal(d.rf70.equalDayRatioNet, '24.9'); assert.equal(d.rf70.equalDayRatioTenant, '18.7');
  assert.equal(W, 2); assert.equal(d.authority.level1Wage, '2'); assert.equal(d.authority.tenantShare, '0.25'); assert.equal(d.authority.productiveDays, '159.6');
  assert.match(d.unchanged, /no wage, yield, price/);
  // no seasonal split was introduced; D-94B and D-94C are not approved; RF-94 stays open
  const dec = JSON.stringify(d.seasonal.decisions);
  assert.ok(!/equal halves|half in each|0\.5 each|equal split is/.test(dec));
  assert.match(f20d, /there is no 39\.9 convention/); assert.ok(!/ceiling for all productive days in a quarter/.test(f20d));
  assert.match(f20d, /none, 50\/50 or any other percentage, is introduced/);
  assert.match(f20d, /residual line/);
  for (const s of S) for (const r of s.ledgerRows.filter((x) => x.quarter === 'R')) assert.equal(n(r.field), 0);
  const row = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} |`));
  assert.match(row('RF-94'), /Nonblocking, deferred \|$/);
  assert.match(row('RF-94'), /S1 to S7/);
  for (const id of ['RF-58']) assert.match(row(id), /Closed \(D5/);
  for (const id of ['RF-62', 'RF-64']) assert.match(row(id), /Closed \(RF-6[24], 2026-12-09\)/);
  assert.match(row('RF-70'), /not income, cash earnings or realized profit/);
  assert.match(row('RF-70'), /capital depreciation, operating costs, risk frequency and surplus-sale procedures remain unresolved/);
});

test('tending is placed without a declared split: all of it that the quarter ceiling allows in spring, the rest in summer', () => {
  const s3 = d.scenarios['3 farming-only household'];
  const t = { 2: 0, 3: 0 };
  for (const r of s3.ledgerRows) if (r.quarter === 2 || r.quarter === 3) t[r.quarter] += n(r.activities.tend || 0);
  near(t[2], 7.67, 'tending in spring (all of the window; 7.67 + 8.80 planting is under 39.78)');
  assert.ok(t[3] < 0.005, 'no tending is moved to summer by a split');
  assert.ok(d.seasonal.implementedButNotInF20AText.some((x) => /not approved \(D-94B, S7\)/.test(x)));
});

test('D-94A text in F20D 16 and placement of other and paid days around field days (no overlap in a quarter)', () => {
  const sec16 = f20d.slice(f20d.indexOf('## 16. Seasonal labor decisions'));
  assert.match(sec16, /Labor completed in a later quarter does not satisfy an earlier requirement\./);
  const run = (code) => JSON.parse(execFileSync('python3', ['-c', `import sys, json; sys.path.insert(0, 'tools/integrity'); from decimal import Decimal as D; import labor_ledger as L; ${code}`], { encoding: 'utf8' }));
  // 30 field-days in the second quarter leave 9.78 there; 100 other days fill winter (39.78), then the rest of the second quarter, then the third
  const r = run("rows, un = L.place('A', {1: {}, 2: {'plant': D(30)}, 3: {}, 4: {}}, 100, 0); print(json.dumps({'tot': {str(x['quarter']): str(x['field'] + x['other'] + x['paid']) for x in rows}, 'other': {str(x['quarter']): str(x['other']) for x in rows}, 'un': {k: str(v) for k, v in un.items()}}))");
  near(r.other['1'], 39.78, 'winter filled');
  assert.ok(Math.abs(n(r.other['2']) - 9.78) < 0.005, `second quarter other days ${r.other['2']} must leave room for 30 field days`);
  for (const k of ['1', '2', '3', '4']) assert.ok(n(r.tot[k]) <= 39.78 + 0.005, `quarter ${k} total ${r.tot[k]}`);
  assert.ok(n(r.tot.R) <= 0.48 + 0.005);
  assert.ok(Math.abs(n(r.other['1']) + n(r.other['2']) + n(r.other['3']) + n(r.other['4']) + n(r.other.R) - 100) < 0.005);
});
