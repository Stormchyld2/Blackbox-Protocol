import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const full = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/dz_kit_corrections.py', '--full'], { encoding: 'utf8' }));
const rec = JSON.parse(readFileSync('Development/Audits/DZ-KIT-CORRECTION-DECISIONS-2026-12-07.json', 'utf8')).kits;
const inv = JSON.parse(readFileSync('World/Equipment-and-Commerce/STARTING-INVENTORIES.json', 'utf8')).byOccupation;
const base = JSON.parse(readFileSync('Development/Audits/DZ-CROSS-SKILL-KIT-VALIDATION-2026-12-07.json', 'utf8')).summary;

test('decision table covers exactly the six deficient kits and matches a fresh computation', () => {
  assert.deepEqual(rec, full);
  assert.deepEqual(Object.keys(full).sort(), base.deficientKits);
});

test('the kit records are untouched: the proposed items are not in the kits and no option removes anything', () => {
  assert.ok(!inv['O-225'].items.includes('EQ-125'));
  assert.ok(!inv['O-222'].items.includes('EQ-124'));
  assert.ok(!inv['O-247'].items.includes('EQ-082') && !inv['O-247'].items.includes('EQ-137'));
  for (const v of Object.values(full)) for (const r of v.options) assert.ok(r.kitDelta.weightOz >= 0 && r.kitDelta.minCents >= 0 && Number(r.kitDelta.bvu) >= 0);
});

test('numbers are pinned: shared-access options change nothing carried, kit options stay well below 100 BVU', () => {
  const o = full['O-225'].options;
  assert.deepEqual([o[0].kitDelta.weightOz, o[0].newKitBvu, o[1].kitDelta.weightOz, o[1].newKitBvu], [0, '43', 560, '63']);
  assert.equal(full['O-247'].options[0].newKitBvu, '82.5');
  assert.equal(full['O-247'].options[0].eraCodes.deadZone, 'R');
  for (const v of Object.values(full)) for (const r of v.options) assert.ok(Number(r.newKitBvu) < 100);
});
