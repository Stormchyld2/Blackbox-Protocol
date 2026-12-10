import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const doc = readFileSync('Rules/World-Systems/F22C-Property-Maintenance-and-Deterioration.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/property_model.py'], { encoding: 'utf8' }));

test('approved worked examples still produce their approved results', () => {
  const a = m.proposedAnnualInterval;
  const steps = (k) => a.sequences[k].map((y) => y.step);
  assert.deepEqual(a.sequences.steady60.map((y) => y.backlogAfter), ['40.0', '80.0', '20.0', '60.0', '0.0']);
  assert.deepEqual(steps('steady60'), [false, false, true, false, true]);
  assert.deepEqual(steps('steady50'), [false, true, false, true]);
  assert.deepEqual(steps('steady45'), [true, true, true]);
  assert.equal(a.sequences.catchUp[3].backlogAfter, '20.0');
  assert.equal(a.halfDoneOutcome, 'carry');
  assert.equal(a.lessThanHalfOutcome, 'step down');
  assert.equal(a.fullOutcome, 'no step');
});

test('section 4 keeps its rules and the 50% threshold unchanged', () => {
  assert.match(doc, /Completed 100% or more: no step\. 50% to under 100%: add the shortfall \(R minus hours credited to this year\) to the backlog\. Under 50%: one deterioration step/);
  assert.match(doc, /At most one step is taken at an assessment/);
  assert.match(doc, /A lost condition step is restored by the restoration project of section 4b/);
});

test('section 4a keeps RF-29 open and records RF-30 and RF-31 as resolved by author decisions', () => {
  const g = doc.split('## 4a.')[1].split('## 4b.')[0];
  assert.match(g, /not complete\*\* for publication readiness|not complete for publication readiness/);
  assert.match(g, /50% completion cliff \(RF-29\)[^\n]*requires human playtesting/);
  assert.match(g, /Restoration labor \(RF-30\): resolved\*\* by section 4b/);
  assert.match(g, /Unusable property \(RF-31\): resolved\*\* by section 4c/);
});

test('registers record DR-05 and classify RF-29 to RF-31', () => {
  assert.match(reg, /DR-05[^\n]*Author decision: approved 2026-12-08, Option B/);
  assert.match(rf, /RF-29[^\n]*50% completion cliff[^\n]*Dependent on human playtest \|/);
  assert.match(rf, /RF-30[^\n]*undefined[^\n]*Closed \(G3, 2026-12-10\) \|/);
  assert.match(rf, /RF-31[^\n]*unusable[^\n]*Closed \(G3, 2026-12-10\) \|/);
  for (const n of ['29', '30', '31']) assert.match(rf, new RegExp(`RF-${n}[^\\n]*unresolved for publication readiness`));
});
