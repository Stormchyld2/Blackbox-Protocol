import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/agri_reconcile.py'], { encoding: 'utf8' }));
const sc = m.shortageScenarios;
const doc = readFileSync('Rules/World-Systems/F20A-Agricultural-Production-Procedure.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');

test('full ration availability leaves both counters at zero', () => {
  for (const mode of ['standard', 'advanced']) {
    assert.equal(sc.fullRation[mode].finalCounter, '0');
    assert.equal(sc.fullRation[mode].dayReached.deprived, null);
  }
});

test('partial daily consumption: Standard does not count it, Advanced does (thresholds unchanged)', () => {
  const p = sc['partialDaily0.60For30Days'];
  assert.equal(p.standard.finalCounter, '0');
  assert.equal(p.advanced.finalCounter, '12');
  assert.equal(p.advanced.dayReached.deprived, 10);
  assert.equal(p.advanced.dayReached.severelyDeprived, 18);
  assert.equal(p.advanced.dayReached.critical, null);
  const below = sc['belowHalfEveryDay0.40For30Days'];
  assert.equal(below.standard.finalCounter, '30');
  assert.deepEqual(below.standard.dayReached, { deprived: 4, severelyDeprived: 7, critical: 21 });
});

test('an even agricultural shortage can leave the Standard counter at zero but not the Advanced counter, and the deficit remains', () => {
  const e = sc['evenShortage0.72For365Days'];
  assert.equal(e.standard.finalCounter, '0');
  assert.equal(e.standard.peakCounter, '0');
  assert.deepEqual(e.advanced.dayReached, { deprived: 15, severelyDeprived: 25, critical: 75 });
  assert.equal(e.advanced.finalCounter, '102.2');
  assert.equal(m.shortageLink.unmetRationsPoorYear, '409');
  assert.equal(sc.consecutivePoorYears.unmetEachYear[0], '409');
});

test('consecutive poor years: each year is separate, no debt carried', () => {
  assert.deepEqual(sc.consecutivePoorYears.unmetEachYear, ['409', '409']);
  assert.ok(sc.consecutivePoorYears.years.every((y) => y.storeAfter === '0'));
  assert.match(sc.consecutivePoorYears.eachYearIsSeparate, /not increased by the first/);
});

test('recovery uses existing reserves and legitimate acquisition at the unchanged recovery rates', () => {
  const r = sc.eightUnsuppliedDaysThen32FullDays;
  assert.equal(r.standard.peakCounter, '8');
  assert.equal(r.standard.finalCounter, '0');
  assert.equal(r.advanced.finalCounter, '0');
  assert.equal(sc.eightUnsuppliedDaysThen16FullDays.standard.finalCounter, '4');
  assert.equal(sc.eightUnsuppliedDaysThen16FullDays.advanced.finalCounter, '4');
  assert.equal(sc.criticalThen84FullDays.advanced.peakCounter, '21');
  assert.equal(sc.criticalThen84FullDays.advanced.finalCounter, '0');
  assert.equal(sc.reservesBridgePoorYear.unmet, '0');
  assert.equal(sc.reservesBridgePoorYear.closingStore, '351.9');
  assert.equal(sc.legitimateAcquisitionBridgePoorYear.unmet, '0');
  assert.equal(sc.legitimateAcquisitionBridgePoorYear.closingStore, '0');
});

test('zero-stock boundary, no negative inventory and no artificial food', () => {
  assert.equal(sc.zeroStock.available, '0');
  assert.equal(sc.zeroStock.consumed, '0');
  assert.equal(sc.zeroStock.unmet, '1460');
  assert.equal(sc.zeroStock.closingStore, '0');
  assert.equal(sc.zeroStockPartialAcquisition.consumed, '500');
  assert.equal(sc.zeroStockPartialAcquisition.unmet, '960');
  assert.equal(sc.surplusYear.closingStore, '262.8');
  for (const k of ['reservesBridgePoorYear', 'legitimateAcquisitionBridgePoorYear', 'zeroStock', 'zeroStockPartialAcquisition', 'surplusYear']) {
    for (const [name, ok] of Object.entries(sc[k].invariants)) assert.equal(ok, true, `${k} ${name}`);
  }
});

test('the rule text states the mode clarification, the separate measurements and the register records DR-02', () => {
  assert.match(doc, /\*\*In every complexity mode\*\* unmet production rations are \*\*recorded shortages\*\*/);
  assert.match(doc, /are \*\*separate measurements\*\*/);
  assert.match(doc, /An evenly distributed agricultural shortage may therefore produce no increase in the deprivation counter/);
  assert.match(doc, /This does not remove the production deficit and does not create any food/);
  assert.match(doc, /\*\*Standard mode:\*\* the approved whole-day and half-ration lookup applies/);
  assert.match(doc, /\*\*Advanced and Simulation modes:\*\* the approved fractional counter applies/);
  assert.match(reg, /DR-02[^\n]*approved 2026-12-08, Option B/);
});
