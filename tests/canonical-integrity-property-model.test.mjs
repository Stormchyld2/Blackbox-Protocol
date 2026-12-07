import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/property_model.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F22B-Property-Acquisition-and-Operating-Costs.md', 'utf8');
const notes = readFileSync('Development/DESIGN-NOTES.md', 'utf8');
const f22a = readFileSync('Rules/World-Systems/F22A-Property-and-Headquarters.md', 'utf8');

test('F22B is proposed, adds no second economy, and keeps its decisions open', () => {
  assert.match(doc, /Status: \*\*Proposed \(P\), not canonical\.\*\*/);
  assert.match(doc, /no second economy/);
  assert.match(doc, /Open decisions for the creator/);
  assert.match(doc, /Signal Lost values stay in dollars only/);
  assert.match(doc, /No price is converted between systems/);
});

test('the model reproduces approved mechanics and their sources agree', () => {
  assert.equal(m.clinicExample, 4);
  assert.deepEqual(m.ratings, [6, 5, 4, 3, 2, 1, 0]);
  assert.deepEqual(m.decay, ['usable', 'degraded', 'unusable', 'unusable']);
  assert.deepEqual(m.decayCapacity, [10, 5, 0, 0]);
  assert.equal(m.expectedDemandMultiplier, '1.00');
  assert.equal(m.fullTimeWorkdaysPerWeek, 5);
  assert.equal(m.upkeepHours, '40.00');
  assert.equal(m.smallHasNoUpkeep, '0');
  assert.match(notes, /10% of their construction labor hours per month/);
  assert.match(notes, /default 40 for a full-time worker/);
  assert.match(f22a, /expected multiplier is 1\.0/);
});

test('proposed cost formulas use the approved BVU wages and condition factors, and unresolved facility data stays open', () => {
  assert.deepEqual(m.wagesBVU, { 1: '2', 2: '3', 3: '5', 4: '8', 5: '12' });
  assert.deepEqual(m.conditionFactors, ['1.00', '0.85', '0.65', '0.40', '0.20']);
  assert.equal(m.illustrativeReplacementBVU, '250');
  assert.equal(m.illustrativePurchaseWorn, '162.50');
  assert.equal(m.leaseMonths, 120);
  assert.equal(m.facilityConstructionHoursDefined, false);
});
