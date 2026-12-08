import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/agri_reconcile.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F20A-Agricultural-Production-Procedure.md', 'utf8');

test('shortage link matches the store model and uses no new hunger system', () => {
  assert.equal(m.shortageLink.unmetRationsPoorYear, '409');
  assert.equal(m.shortageLink.needRations, '1460');
  assert.equal(m.shortageLink.ifSpreadEvenly.critical, '75');
  assert.equal(m.deprivationSteady['0.25'].critical, '84');
  assert.equal(m.deprivationSteady['0.25'].fullDaysToClearCriticalCounter, '84');
  assert.equal(m.shortageLink.ifSpreadEvenly.fullDaysToClearCriticalCounter, '84');
  assert.match(doc, /No new hunger or deprivation subsystem is authorized/);
  assert.match(doc, /never negative inventory, never debt and never a repayment obligation/);
});

test('conversions keep sale units apart from complete rations', () => {
  assert.equal(m.conversions['Grain'].rationEquivalentsPerUnit, '0.750');
  assert.equal(m.conversions['Grain'].completeRation, false);
  assert.equal(m.conversions['Potatoes'].bvuPerRationEquivalent, '4.29');
  assert.ok(m.unconvertedFoodItems.includes('Honey'));
  assert.match(doc, /A sale unit is \*\*not\*\* assumed to be a complete ration/);
  assert.match(m.anchor, /standard adult daily food ration/);
});

test('livestock defaults cover feed, water, care, mortality and underfeeding', () => {
  for (const a of ['draft animal', 'dairy cow', 'goat', 'sheep', 'laying hen']) {
    const v = m.livestock[a];
    assert.ok(v, a);
    for (const k of ['careWorkerDaysYear', 'waterUnitsYear', 'mortality', 'forageAcres']) assert.ok(k in v, a + k);
  }
  assert.equal(m.livestock['dairy cow'].calorieNetPositive, false);
  assert.equal(m.livestock['goat'].calorieNetPositive, true);
  assert.equal(m.fedEffects.belowHalf.mortalityFactor, 'x2');
  assert.match(doc, /approved by the author on 2026-12-07/);
  assert.doesNotMatch(doc, /anchor does not exist/);
});
