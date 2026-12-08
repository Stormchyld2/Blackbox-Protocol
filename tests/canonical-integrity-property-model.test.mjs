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
  assert.match(notes, /10% of their construction labor hours per maintenance year/);
  assert.match(notes, /the 2026-11-25 text said 10% per month/);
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

test('F22C proposes an annual 10% interval, seasonal distribution never multiplies it, and the five cost kinds stay distinct', () => {
  const c = readFileSync('Rules/World-Systems/F22C-Property-Maintenance-and-Deterioration.md', 'utf8');
  assert.match(c, /Status: \*\*PROPOSED \(P\) in part\. Annual interval approved \(2026-12-07\); backlog model \(section 4\) approved 2026-12-08 \(DR-05, Option B\)/);
  assert.match(c, /10% of the facility's construction labor hours per maintenance year/);
  assert.match(c, /labor only, never a share of material value or purchase price/);
  assert.match(c, /never multiplies the requirement/);
  assert.match(c, /Backlog belongs to the facility, not the holder or the year/);
  assert.match(c, /A major renovation restarts the maintenance year but leaves backlog unchanged/);
  assert.match(c, /household maintenance allowance already used in F20A \(60 worker-days/);
  for (const k of ['Routine maintenance', 'Consumables', 'Deterioration', 'Event damage', 'Major renovation']) assert.ok(c.includes(k), k);
  const a = m.proposedAnnualInterval;
  assert.equal(a.annualUpkeepHours400, '40.00');
  assert.equal(a.seasonalSumEqualsAnnual, true);
  assert.equal(a.reductionFactor, '12');
  assert.equal(a.halfDoneOutcome, 'carry');
  assert.equal(a.lessThanHalfOutcome, 'step down');
  assert.equal(a.fullOutcome, 'no step');
  const steps = (k) => a.sequences[k].map((y) => y.step);
  assert.deepEqual(steps('steady60'), [false, false, true, false, true]);
  assert.deepEqual(a.sequences.steady60.map((y) => y.backlogAfter), ['40.0', '80.0', '20.0', '60.0', '0.0']);
  assert.deepEqual(steps('steady50'), [false, true, false, true]);
  assert.deepEqual(steps('steady45'), [true, true, true]);
  assert.deepEqual(steps('full'), [false, false, false]);
  assert.deepEqual(steps('catchUp'), [false, false, false, false]);
  assert.equal(a.sequences.catchUp[3].backlogAfter, '20.0');
  assert.equal(a.sequences.renovationKeepsBacklog, '40');
  assert.equal(a.smallPropertyNoUpkeep, '0');
  assert.equal(a.leaseApprovedMonthlyLabor, '17.08');
  assert.equal(a.leaseAnnualInterval, '3.33');
  assert.doesNotMatch(notes, /need 10% of their construction labor hours per month as a B2/, 'monthly wording is reconciled');
  assert.match(readFileSync('Mechanics/Crafting-and-Construction/F22-Construction-and-Settlements.md', 'utf8'), /Maintenance interval pointer/);
  assert.match(doc, /annual under F22C, approved/);
});

test('F22E ownership procedure is proposed, covers each era, stays minimal and adds no numbers, dice or classified history', () => {
  const o = readFileSync('Rules/World-Systems/F22E-Ownership-and-Claims.md', 'utf8');
  assert.match(o, /Status: \*\*Bases of holding and era procedures approved by the author \(2026-12-07\)/);
  for (const k of ['Core', 'Signal Lost', 'Dead Zone', 'title', 'access', 'use', 'Abandonment', 'Dead Zone claim ladder', 'Agreement', 'Settlement ruling', 'GM adjudication']) assert.ok(o.includes(k), k);
  assert.match(o, /one full maintenance year without contact, occupation or maintenance \(F22C\) gives \*\*grounds for an abandonment claim\*\*/);
  assert.match(o, /does not extinguish ownership automatically/);
  assert.match(o, /imprisonment, medical circumstances/);
  assert.match(o, /recognition is \*\*required\*\*/);
  assert.match(o, /documented possession and witnessed agreements may establish a legitimate claim/);
  assert.match(o, /never converted from dollars/);
  assert.match(o, /no dice, no new prices and no new numbers/);
  assert.match(o, /No title-search, deed, tax or insurance mechanics/);
  assert.doesNotMatch(o, /Looking Glass|Blackbox Initiative|Continuity Zero/);
  assert.match(o, /F22C/);
  assert.match(readFileSync('Rules/World-Systems/F22A-Property-and-Headquarters.md', 'utf8'), /no automatic confiscation or transfer on era transition/);
});
