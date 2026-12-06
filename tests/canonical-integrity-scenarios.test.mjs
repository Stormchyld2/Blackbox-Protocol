// CICA Block 7: paper-game scenarios run from the repository's own rules and data.
// FAIL fails CI. BLOCKED is a recorded missing creator decision and must match the documented list exactly,
// so a blocker cannot silently appear or disappear.
import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';

const r = spawnSync('python3', ['-I', 'tools/integrity/paper_scenarios.py', '--json'], { encoding: 'utf8' });
const results = r.stdout ? JSON.parse(r.stdout) : [];

test('scenario runner produced results for S1-S6', () => {
  assert.ok(['S1', 'S2', 'S3a', 'S3b', 'S4', 'S5', 'S6'].every((id) => results.some((x) => x.id === id)), r.stderr);
});
test('no scenario FAILs', () => {
  assert.deepEqual(results.filter((x) => x.status === 'FAIL').map((x) => `${x.id}: ${x.detail}`), []);
});
test('blocked scenarios match the documented missing creator decisions exactly', () => {
  assert.deepEqual(results.filter((x) => x.status === 'BLOCKED').map((x) => x.id).sort(), ['S3b', 'S4']);
});
test('crafting blocker counts are as documented (23 runnable, 26 need a candidate tool, 1 blocked)', () => {
  const s4 = results.find((x) => x.id === 'S4');
  assert.deepEqual([s4.runnable, s4.needTool, s4.blocked], [23, 26, 1]);
});
