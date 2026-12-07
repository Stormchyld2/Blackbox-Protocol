import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const b = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/crafting_s4.py'], { encoding: 'utf8' }));
const rec = JSON.parse(readFileSync('Development/Audits/S4-DEPENDENCY-RESOLUTION-2026-12-07.json', 'utf8'));

const full = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/crafting_s4.py', '--full'], { encoding: 'utf8' }));

test('generated record matches the tool', () => assert.deepEqual(rec, full));

test('S4 blockers are identified exactly and the record is current', () => {
  assert.equal(b.recipes, 50);
  assert.equal(b.runnable, 23);
  assert.equal(b.recipesBlockedByTool, 26);
  assert.equal(b.specialistToolsUsed, 12);
  assert.deepEqual(rec.blockedByCompetency.map((x) => x.recipe), ['CR-BP-045']);
  assert.equal(rec.recipes, b.recipes);
  assert.equal(rec.tools.length, 12);
});

test('resolution is proposed only: S4 still BLOCKED, no GM-established placeholder is proposed, nothing invented', () => {
  assert.match(rec.status, /S4 stays BLOCKED/);
  assert.equal(b.toolsWithPlaceholderAvailability, 12);
  for (const t of rec.tools) {
    assert.match(t.proposedAvailability, /^[CR]\/(C|Ra)$/);
    assert.doesNotMatch(t.proposedAvailability, /GM/);
  }
  const by = Object.fromEntries(rec.tools.map((t) => [t.id, t.proposedAvailability]));
  assert.equal(by['CT-016'], 'R/Ra');
  assert.equal(by['CT-003'], 'C/Ra');
  assert.equal(rec.tools.filter((t) => t.proposedAvailability === 'C/C').length, 10);
  assert.equal(b.toolsWithAdequateSubstitute, 1);
  const out = execFileSync('python3', ['-I', 'tools/integrity/paper_scenarios.py'], { encoding: 'utf8' });
  assert.match(out, /S4\s+BLOCKED/);
  assert.match(out, /S4-DEPENDENCY-RESOLUTION/);
});
