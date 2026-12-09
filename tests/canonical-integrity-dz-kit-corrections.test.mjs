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
  assert.deepEqual(Object.keys(full).sort(), ['O-080', 'O-222', 'O-225', 'O-247', 'O-335', 'O-342']);
  for (const v of Object.values(full)) assert.equal(v.approvedOption.length, 1);
});

test('approved corrections are applied exactly: shared access not carried, binoculars carried, no tools, no removal', () => {
  const ca = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/kit_corrections_apply.py'], { encoding: 'utf8' }));
  assert.deepEqual(ca.sharedAccess, { 'O-225': true, 'O-222': true, 'O-335': true });
  assert.deepEqual(ca.carried, { 'O-247': true });
  assert.deepEqual(ca.toolsInKits, []);
  assert.deepEqual(ca.noChangeItems, { 'O-342': 9 });
  assert.deepEqual(ca.bundledKit, { 'O-080': 1 });
  assert.deepEqual(ca.mdListsAccess, { 'O-225': true, 'O-222': true, 'O-335': true, 'O-247': true });
  assert.ok(!inv['O-225'].items.includes('EQ-125') && !inv['O-222'].items.includes('EQ-124') && !inv['O-335'].items.includes('EQ-124'));
  assert.equal(inv['O-342'].items.length, 9);
  assert.equal(inv['O-080'].items.length, 9);
  assert.deepEqual(ca.inspectorTotals, { weightOz: 234, weightKg: 6.634, referenceMinCents: 25300, referenceMaxCents: 78000 });
  for (const v of Object.values(full)) for (const r of v.options) assert.ok(r.kitDelta.weightOz >= 0 && r.kitDelta.minCents >= 0 && Number(r.kitDelta.bvu) >= 0);
});

test('numbers are pinned: shared-access options change nothing carried, kit options stay well below 100 BVU', () => {
  const o = full['O-225'].options;
  assert.deepEqual([o[0].kitDelta.weightOz, o[0].newKitBvu, o[1].kitDelta.weightOz, o[1].newKitBvu], [0, '43', 560, '63']);
  assert.equal(full['O-247'].options[0].newKitBvu, '82.5');
  assert.equal(Number(full['O-247'].currentKit.bvu), 70);
  assert.equal(full['O-247'].options[0].eraCodes.deadZone, 'R');
  for (const v of Object.values(full)) for (const r of v.options) assert.ok(Number(r.newKitBvu) < 100);
});
