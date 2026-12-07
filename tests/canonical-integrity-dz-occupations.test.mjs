import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const s = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/dz_occupations.py'], { encoding: 'utf8' }));
const rec = JSON.parse(readFileSync('Development/Audits/DZ-OCCUPATION-KIT-REVIEW-2026-12-07.json', 'utf8'));
const kits = JSON.parse(readFileSync('World/Equipment-and-Commerce/STARTING-INVENTORIES.json', 'utf8')).byOccupation;
const dz = Object.entries(kits).filter(([, v]) => v.setting === 'Dead Zone');

test('review covers all 121 kits and the generated record is current', () => {
  assert.equal(s.kits, 121);
  assert.deepEqual(rec.summary, s);
  assert.equal(Object.keys(rec.kits).length, 121);
});

test('creator figures are reproduced: 76 rare, 121 restricted, 27 laptops, two kits at or above 100 BVU', () => {
  assert.equal(s.kitsWithRare, 76);
  assert.equal(s.kitsWithRestricted, 121);
  assert.equal(s.kitsWithLaptop, 27);
  assert.deepEqual(s.kitsAtOrAboveFunds.sort(), ['Intelligence Gatherer', 'Technology Restoration Specialist']);
});

test('nothing is removed: every kit item is reviewed exactly as listed, and the review removes zero items', () => {
  assert.equal(s.itemsRemovedByReview, 0);
  for (const [o, v] of dz) assert.deepEqual(rec.kits[o].items.map((x) => x.id), v.items, o);
  assert.equal(s.unavailableItemsInKits, 0);
});

test('findings are pinned: baseline items, cross-skill and external-power counts', () => {
  assert.deepEqual(s.universalBaselineItems, ['EQ-026', 'EQ-072', 'EQ-087']);
  assert.equal(s.flagCounts['cross-skill-items'], 53);
  assert.equal(s.flagCounts['electric-items-external-power'], 44);
  assert.equal(s.kitsCoherent, 40);
  assert.equal(s.kitsWithoutBaselineCompetencies, 3);
});
