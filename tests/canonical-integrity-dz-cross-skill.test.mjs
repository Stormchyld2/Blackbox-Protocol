import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const s = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/dz_cross_skill.py'], { encoding: 'utf8' }));
const rec = JSON.parse(readFileSync('Development/Audits/DZ-CROSS-SKILL-KIT-VALIDATION-2026-12-07.json', 'utf8'));
const inv = readFileSync('World/Equipment-and-Commerce/STARTING-INVENTORIES.md', 'utf8');

const full = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/dz_cross_skill.py', '--full'], { encoding: 'utf8' }));

test('record kits equal a fresh validation', () => assert.deepEqual(rec.kits, full));

test('all 53 cross-skill kits are validated individually and the record is current', () => {
  assert.equal(s.kitsValidated, 53);
  assert.deepEqual(rec.summary, s);
  assert.equal(Object.keys(rec.kits).length, 53);
  assert.equal(s.crossSkillItems, 160);
});

test('no cross-skill item is unjustified, none is removed, no kit is edited by the review', () => {
  assert.equal(s.justification.unjustified, undefined);
  assert.equal(s.itemsRemoved, 0);
  assert.equal(s.kitsEditedByReview, 0);
  for (const k of Object.values(rec.kits)) {
    assert.equal(k.ownershipConfersCompetency, false);
    assert.equal(k.references.allCanonical, true);
    assert.deepEqual(k.era.unavailableItems, []);
  }
});

test('the six originally deficient kits carry the creator decisions: four corrected, two accepted unchanged, ownership clarification exists', () => {
  assert.deepEqual(s.deficientKits, []);
  assert.deepEqual(s.acceptedNoChangeKits, ['O-080', 'O-342']);
  assert.equal(s.validated, 51);
  for (const o of ['O-080', 'O-222', 'O-225', 'O-247', 'O-335', 'O-342']) { assert.ok(rec.kits[o].proposedCorrection.why.length > 20, o); assert.match(rec.kits[o].creatorDecision, /^approved/, o); }
  assert.match(inv, /Ownership confers no competency/);
});
