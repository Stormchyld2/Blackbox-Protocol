import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/agri_model.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F20A-Agricultural-Production-Procedure.md', 'utf8');

test('F20A is proposed, not canonical, and documents its decisions', () => {
  assert.match(doc, /Status: \*\*Proposed \(P\), not canonical\.\*\*/);
  assert.match(doc, /Open decisions for the creator/);
  assert.match(doc, /must not be derived from dollars/);
  assert.match(doc, /120 ration units/);
});

test('procedure is executable: plot completes at 24 worker-days, no early harvest, stock conserved', () => {
  assert.equal(m.plotWorkerDays, 24);
  assert.equal(m.plotYield, 120);
  assert.equal(m.incompletePlotYield, 0);
  assert.equal(m.conserved, true);
  assert.equal(m.competenciesExist, true);
  assert.equal(m.equipmentExists, true);
});

test('spoilage and household feasibility are as documented, and the balance finding is pinned', () => {
  assert.equal(m.freshLosesHalf, 50);
  assert.equal(m.processedKeeps, 98);
  assert.equal(m.minPlotsHouseholdOf4, 13);
  assert.equal(m.household4Feasible, true);
  assert.equal(m.household4.laborWorkerDays, 364);
  assert.equal(m.singleWorkerCannotFeedFour, true);
  assert.equal(m.poorSeasonHouseholdShortfall, true);
  assert.equal(m.laborParityBVUPerRation, 0.6);
  assert.match(doc, /364 of its 365/);
});
