import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const rd = (p) => readFileSync(p, 'utf8');
const gm09 = rd('Resources/GM-Support/GM-09-SURVIVAL-AND-RESOURCES-REFERENCE.md');
const f28 = rd('Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md');
const manifest = JSON.parse(rd('Rules/Optional-and-Configuration/F28-module-manifest.v1.json'));

test('RF-105: Standard deprivation wording is the whole-day lookup, not ticks (GM-09 and F28)', () => {
  assert.match(gm09, /Standard uses the whole-day lookup \(a category's counted days; half a ration or more counts as supplied; DESIGN-NOTES 7\.3\)/);
  assert.doesNotMatch(gm09, /integer half-day ticks|two ticks per shortage day/);
  assert.match(f28, /\| Whole-day shortage lookup \|/);
  assert.match(f28, /Standard uses abstract ration units and the whole-day shortage lookup \(half a ration or more counts as supplied\)/);
  assert.match(f28, /the whole-day lookup \(DESIGN-NOTES 7\.3\) and protected stamina rules govern/);
  assert.doesNotMatch(f28, /Integer shortage ticks|integer shortage ticks|current shortage ticks/);
});

test('RF-105: the manifest Standard value matches and Advanced and Simulation are unchanged', () => {
  const s = manifest.subsystemSettings.find((x) => x.ownerRuleIds.includes('F20') && /daily food\/water demand and shortage/.test(x.ownerLabel));
  assert.equal(s.presetValues.standard, 'Whole-day shortage lookup');
  assert.equal(s.presetValues.advanced, 'Fractional accounting');
  assert.equal(s.presetValues.simulation, 'Fractional accounting');
  assert.equal(s.presetValues.custom, 'Compatible accounting mode');
});

test('RF-105: approved thresholds and stamina text are preserved', () => {
  assert.match(gm09, /every four consecutive fully supplied days remove one counted day; thresholds water 2\/3\/5 days and food 4\/7\/21 days; flat 5 stamina per unmet category per day/);
  assert.match(gm09, /fully met day subtracts 0\.25 from that category/);
});
