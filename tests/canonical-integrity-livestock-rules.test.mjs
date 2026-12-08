import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/agri_reconcile.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F20A-Agricultural-Production-Procedure.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const fe = m.fedEffects;

test('the tool follows the written step rule at every boundary', () => {
  assert.equal(fe.full.outputFactor, '1.00');
  assert.equal(fe.threeQuarters.outputFactor, '1.00');          // three quarters exactly is full
  assert.equal(fe.justBelowThreeQuarters.outputFactor, '0.75');
  assert.equal(fe.half.outputFactor, '0.75');                    // one half exactly is 75%
  assert.equal(fe.half.reproduction, 'normal');
  assert.equal(fe.half.mortalityFactor, 'x1');
  assert.equal(fe.justBelowHalf.outputFactor, '0.40');
  assert.equal(fe.justBelowHalf.reproduction, 'none this year');
  assert.equal(fe.justBelowHalf.mortalityFactor, 'x2');
  assert.equal(fe.belowHalf.outputFactor, '0.40');
});

test('the written rule states the same step rule the tool applies', () => {
  assert.match(doc, /fed at least three quarters \(three quarters exactly counts\): full output\. Below half: output 40%, no births that year, mortality doubled\. From one half up to three quarters \(one half exactly counts\): output 75%\./);
  assert.match(doc, /The calculation tool applies exactly this step rule\./);
});

test('hen feed-to-output imbalance is computed and documented', () => {
  assert.deepEqual(m.henImbalance, { feedRationsYear: '60', usableRationsYear: '6', netRationsYear: '-54', feedToOutputRatio: '10.0', calorieNetPositive: false });
  assert.match(doc, /a net loss of 54 rations, a feed-to-output ratio of about 10 to 1/);
  assert.match(doc, /Keeping hens is not justified by energy/);
});

test('draft-animal forage and carrying-capacity limits are computed and documented without a new number', () => {
  assert.equal(m.draftForage.eightAcres.draftAnimals, 1);
  assert.equal(m.draftForage.eightAcres.forageAcres, '1');
  assert.equal(m.draftForage.eightAcres.cultivatedShareOfTotal, '0.889');
  assert.equal(m.draftForage.nineAcres.draftAnimals, 2);
  assert.equal(m.draftForage.cooperativeFarm.draftAnimals, 2);
  assert.equal(m.draftForage.cooperativeFarm.forageAcres, '2');
  assert.equal(m.draftForage.cooperativeFarm.cultivatedAcres, '15.56');
  assert.equal(m.draftForage.cooperativeFarm.cultivatedShareOfTotal, '0.886');
  assert.match(doc, /needs 1 acre of forage in addition to the cultivated acres it serves/);
  assert.match(doc, /fertile non-irrigated land/);
  assert.match(doc, /the procedure gives no figure for it/);
  assert.match(doc, /This is a limit on the model, not a new number: section 4 is unchanged\./);
});

test('biological figures stay Proposed, are not rebalanced, and DR-03 is recorded', () => {
  assert.match(doc, /stays \*\*Proposed\*\* pending further validation\. None may be rebalanced without approval\./);
  assert.equal(m.livestock['dairy cow'].mortality, '0.03');
  assert.equal(m.livestock['goat'].mortality, '0.05');
  assert.equal(m.livestock['laying hen'].mortality, '0.20');
  assert.equal(m.livestock['goat'].weanedOffspringPerFemaleYear, '1.20');
  assert.equal(m.livestock['dairy cow'].usableRationsYear, '691');
  assert.equal(m.livestock['laying hen'].usableRationsYear, '6');
  assert.match(reg, /DR-03[^\n]*Author decision: approved 2026-12-08, Option B/);
});
