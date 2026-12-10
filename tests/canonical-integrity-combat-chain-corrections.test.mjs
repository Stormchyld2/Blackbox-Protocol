import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const r = (p) => readFileSync(new URL('../' + p, import.meta.url), 'utf8');
const F13 = r('Mechanics/Combat-and-Health/F13-Damage-Injuries-and-Recovery.md');
const GM01 = r('Resources/GM-Support/GM-01-DIFFICULTY-AND-CHECKS-REFERENCE.md');
const GM02 = r('Resources/GM-Support/GM-02-COMBAT-AND-ENCOUNTER-REFERENCE.md');
const GM03 = r('Resources/GM-Support/GM-03-INJURY-AND-RECOVERY-REFERENCE.md');
const GM15 = r('Resources/GM-Support/GM-15-RESOLUTION-DESK-REFERENCE-AND-EXAMPLE-OF-PLAY.md');
const F07 = r('Rules/Characters/F07.1-Character-Creation-Sequence.md');
const F28 = r('Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md');

test('A-7: injury penalty ends only when HP is maximum and minimum rest has elapsed', () => {
  assert.match(F13, /ends only when \*\*both\*\* conditions hold: \(1\) current HP has returned to maximum, and \(2\) the minimum eligible rest period/);
  assert.match(GM03, /Injury penalty ends only when both\*\* current HP is at maximum \*\*and\*\* the minimum eligible rest/);
  assert.match(F13, /minor1, moderate3, severe7, critical14 days/);
});

test('stabilization has one authoritative statement; GM-02 and GM-03 point to it', () => {
  assert.equal((F13.match(/success stabilizes/g) || []).length, 1);
  assert.match(F13, /Authoritative stabilization procedure/);
  assert.match(GM03, /F13 "Saving a fallen teammate"/);
  assert.doesNotMatch(GM03, /Stabilization failure \|/);
  assert.match(GM02, /authoritative text is F13/);
  assert.doesNotMatch(GM02, /Three boxes means death/);
});

test('competency bonus values appear in GM-01 and GM-15 and match B(L)', () => {
  assert.match(GM01, /\| Bonus to the D100 target \| \+0 \| \+0 \| \+5 \| \+10 \| \+15 \| \+20 \|/);
  assert.match(GM15, /II \+5, III \+10, IV \+15, V \+20/);
});

test('F07.1 stage table maps all 14 stages to sections; validation is stage 13 = 7.1.14', () => {
  assert.match(F07, /\| 13 \| 7\.1\.14 \| Character validation/);
  assert.match(F07, /\| 14 \| 7\.1\.16 \| Character finalization/);
  assert.match(F07, /\| 09 \| 7\.1\.11 \|/);
  assert.match(F07, /\| 10 \| 7\.1\.11 \|/);
});

test('A-9: delay/ready split from surprise and joiners; Standard is Off for delay/ready', () => {
  assert.match(F28, /\| F11 surprise and joiners; F11A proposed additions \| Provisional only/);
  assert.match(F28, /\| F11 delay and ready \(4\.3; F11A Ready\/Delay entries\) \| Off \| Off \| Off; optional add-on \|/);
  const m = JSON.parse(r('Rules/Optional-and-Configuration/F28-module-manifest.v1.json'));
  const rows = JSON.stringify(m);
  assert.ok(rows.includes('024b-f11-delay-and-ready'));
});

const F12B = r('Rules/Combat-and-Health/F12B-Conditions-Area-Effects-and-Vehicles.md');
test('penalty cap: -30 combined, difficulty separate, feasibility judged first on raw sum', () => {
  assert.match(F12B, /\(1\) \*\*Feasibility first\.\*\*[^]*raw, uncapped[^]*never converts an infeasible situation/);
  assert.match(F12B, /\(2\) \*\*Cap\.\*\*[^]*cannot be worse than \*\*−30\*\*/);
  assert.match(F12B, /\(3\) \*\*Difficulty\.\*\*[^]*separately, not counted toward the −30/);
  assert.ok(F12B.indexOf('Feasibility first') < F12B.indexOf('**Cap.**') && F12B.indexOf('**Cap.**') < F12B.indexOf('**Difficulty.**'));
  assert.match(GM01, /Raw −60 is infeasible, not a capped roll/);
  assert.match(F13, /combined modifier is capped at −30/);
});
test('A-8: one trauma kit consumed per stabilization attempt; first aid kit daily care only', () => {
  assert.match(F13, /consumes \*\*one\*\* kit, whether the attempt succeeds or fails/);
  assert.match(F13, /first aid kit \(EQ-055\) stays limited to its daily-care function/);
  assert.match(GM02, /up one trauma kit \(EQ-056\), success or failure/);
  assert.match(GM03, /one trauma kit EQ-056 consumed per attempt/);
});

const F14 = r('Mechanics/Combat-and-Health/F14-Psychological-Mechanics.md');
test('penalty cap applies to Quick Start, Casual and Standard everywhere it is stated, and F28 row matches', () => {
  assert.match(F12B, /Quick Start, Casual and Standard presets\)\.\*\* Advanced and Simulation keep the existing cumulative penalties with no −30 cap/);
  assert.match(F13, /\*\*Quick Start, Casual and Standard presets\*\*, injury, stress and condition penalties/);
  assert.match(F14, /\*\*Quick Start, Casual and Standard presets\*\*, stress-band, injury and condition penalties/);
  assert.match(GM01, /Quick Start, Casual and Standard\)/);
  assert.match(GM03, /in the Quick Start, Casual and Standard presets, injury, stress and condition/);
  assert.match(F28, /\| F13\/F14\/F12B stacked injury, stress and condition penalties \| Cumulative, combined cap −30; feasibility on raw sum first \| Cumulative, combined cap −30; feasibility on raw sum first \| Cumulative, combined cap −30; feasibility on raw sum first \| Cumulative, no cap \| Cumulative, no cap \| Follows selected modules \|/);
  const row = JSON.parse(r('Rules/Optional-and-Configuration/F28-module-manifest.v1.json')).subsystemSettings.find((x) => x.id.includes('034b-stacked'));
  assert.match(row.presetValues.quickStart, /cap −30/);
  assert.match(row.presetValues.casual, /cap −30/);
  assert.equal(row.presetValues.custom, 'Follows selected modules');
  assert.equal(row.presetValues.advanced, 'Cumulative, no cap');
  assert.equal(row.presetValues.simulation, 'Cumulative, no cap');
  assert.match(row.presetValues.standard, /cap −30/);
});
