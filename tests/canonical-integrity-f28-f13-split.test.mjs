import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const r = (p) => readFileSync(new URL('../' + p, import.meta.url), 'utf8');
const F28 = r('Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md');
const manifest = JSON.parse(r('Rules/Optional-and-Configuration/F28-module-manifest.v1.json'));
const rec = manifest.subsystemSettings.find((x) => x.id.endsWith(':034-f13-recovery-and-stamina'));
const fall = manifest.subsystemSettings.find((x) => x.id.endsWith(':034c-f13-falls-environmental-harm-poison-illness'));
const SAME = { quickStart: 'Guided if relevant', casual: 'Compact', standard: 'Core', advanced: 'Detailed care/rest records', simulation: 'Provider, supply and time ledger', custom: 'Core outcomes; compatible detail' };

test('F13 recovery/stamina and falls/exposure are separate rows with their own status', () => {
  assert.ok(rec && fall);
  assert.equal(rec.approvalStatus, 'owner-governed');
  assert.equal(fall.approvalStatus, 'owner-governed');
  assert.ok(!manifest.subsystemSettings.some((x) => /exposure-falls-recovery-stamina/.test(x.id)));
});
test('preset values are exactly the pre-split values in both rows (no behavior change)', () => {
  assert.deepEqual(rec.presetValues, SAME);
  assert.deepEqual(fall.presetValues, SAME);
});
test('F28 markdown carries both rows with Core in Standard and cites the approved baseline', () => {
  assert.match(F28, /\| F13 recovery and stamina \(approved baseline: DESIGN-NOTES 3 and 4\.3\) \| Guided if relevant \| Compact \| Core \|/);
  assert.match(F28, /\| F13 falls, environmental harm, poison and illness resistance \(owner-governed; author decision 2026-12-10[^|]*\| Guided if relevant \| Compact \| Core \|/);
});
test('decision record states the Option A author decision', () => {
  assert.match(r('Development/Audits/F28-F13-ROW-SPLIT-2026-12-10.md'), /Author decision recorded \(Jason, 2026-12-10\): Option A approved/);
});
