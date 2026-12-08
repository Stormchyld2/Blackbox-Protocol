import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/agri_model.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F20A-Agricultural-Production-Procedure.md', 'utf8');
const rep = readFileSync('Development/Audits/F20A-REVISION-FOR-APPROVAL-2026-12-07.md', 'utf8');

test('F20A conversions and livestock stay Proposed, reference parameters approved, and distinguishes worker-days from calendar days', () => {
  assert.match(doc, /Proposed \(P\) for the food values in 5a and 5c and for the biological figures in section 6\. Approved 2026-12-08/);
  assert.match(doc, /A worker-day is not a calendar day/);
  assert.match(doc, /Open decisions for the creator/);
  assert.match(doc, /must not be derived from dollars/);
  assert.match(rep, /ASSUMPTION/);
  assert.match(rep, /SOURCE/);
});

test('annual labor assumptions and per-crop tables match the documented numbers', () => {
  assert.equal(m.usableDaysPerWorkerYear, '266');
  assert.equal(m.productiveDaysPerWorkerYear, '160');
  assert.equal(m.fieldDaysPerWorkerQuarter, '39.8');
  assert.deepEqual(m.netRationsPerAcre, { grain: '547', potatoes: '756', beans: '482' });
  assert.deepEqual(m.fieldDaysPerAcreHuman, { grain: '7.0', potatoes: '23.8', beans: '14.8' });
  assert.deepEqual(m.methodLaborMultipliers, { human: '1.00', animal: '0.65', machine: '0.33' });
  assert.deepEqual(m.conditions, { favorable: '1.25', normal: '1.00', unfavorable: '0.60', failure: '0.20' });
  assert.match(doc, /\| Grain \(wheat-type staple\) \| 547 \| 7\.0 \|/);
});

test('the six scenarios behave as documented: feasible labor, no trivial survival, recovery takes time', () => {
  const s1 = m.s1_individual, s2 = m.s2_household4, s3 = m.s3_cooperative, s4 = m.s4_commercial;
  for (const s of [s1, s2, s3, s4]) { assert.equal(s.peakFits, 'True'); assert.ok(Number(s.balance) >= 0); assert.ok(Number(s.spareDaysYear) > 0); }
  assert.equal(s1.balance, '0');
  assert.equal(s2.production, '1752');
  assert.equal(s2.fieldShareOfProductive, '0.11');
  assert.equal(Number(s3.draftAnimals), 2);
  assert.equal(s4.marketableSurplusRations, '21900');
  assert.equal(m.s5_poor.allUnfavorableBalance, '-409');
  assert.equal(m.s5_poor.potatoFailureBalance, '12');
  assert.equal(m.s6_recovery.normalYearsToCoverRepeatPoorYear, '2');
  assert.equal(m.s6_recovery.repeatPoorAfterOneNormalYearShortfall, '146');
  assert.equal(m.s6_recovery.shortfallAfterPoorYear, '409');
  assert.equal(m.dairyAnimal.calorieNetPositive, false);
});

test('assumption table: gross vs usable, consecutive years and sensitivity match fresh tool output', () => {
  const full = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/agri_model.py', '--full'], { encoding: 'utf8' }));
  const g = full.grossVsUsable;
  assert.equal(g.grain.grossRationsPerAcre, '675');
  assert.equal(g.grain.usableRationsPerAcre, '547');
  assert.equal(g.potatoes.storageSpoilageLoss, '133');
  assert.equal(full.sequences.NNPP.totalShortfallRations, '328');
  assert.equal(full.sequences.PP.totalShortfallRations, '818');
  assert.equal(full.sequences.NPNP.totalShortfallRations, '292');
  assert.equal(full.sensitivity.unfavorableMultiplier.low.poorYearBalance, '-672');
  assert.equal(full.sensitivity.unfavorableMultiplier.high.NNPPshortfall, '0');
  const doc = readFileSync('Development/Audits/F20A-ASSUMPTION-TABLE-2026-12-07.md', 'utf8');
  for (const needle of ['| Grain | 675 | 68 | 30 | 30 | 547 | 81% |', '409, 409', 'Most sensitive parameter', 'ASSUMPTION', 'SOURCE', '818', '146']) assert.ok(doc.includes(needle), needle);
});
