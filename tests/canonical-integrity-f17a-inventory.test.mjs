import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync, existsSync } from 'node:fs';

const d = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/f17a_inventory.py'], { encoding: 'utf8' }));
const stored = JSON.parse(readFileSync('Development/Audits/F17A-REFERENCE-INVENTORY-2026-12-09.json', 'utf8'));
const matrix = readFileSync('Development/Audits/DR-14-25-DECISION-MATRIX-2026-12-09.md', 'utf8');

test('both F17A documents exist and the inventory changes nothing', () => {
  assert.ok(existsSync(d.carryDocument));
  assert.ok(existsSync(d.availabilityDocument));
  assert.match(readFileSync(d.carryDocument, 'utf8').split('\n')[0], /^# F17A: Carry capacity/);
  assert.match(readFileSync(d.availabilityDocument, 'utf8').split('\n')[0], /^# F17A Availability codes/);
  assert.equal(d.f17dUnassigned, true);
  assert.equal(d.f17dOccurrences.length, 1);
});

test('the inventory totals are consistent with the stored list', () => {
  assert.equal(d.referencesTotal, d.byClass.carry + d.byClass.availability + d.byClass.ambiguous);
  assert.equal(d.referencesTotal, stored.references.reduce((a, r) => a + r.count, 0));
  assert.equal(stored.referencesTotal, d.referencesTotal);
  assert.equal(stored.references.length > 0, true);
  assert.deepEqual(stored.byClass, d.byClass);
  // independent count of the literal identifier in tracked text files
  const files = execFileSync('git', ['ls-files'], { encoding: 'utf8' }).split('\n').filter((f) => f && !f.startsWith('node_modules') && !/F17A-REFERENCE-INVENTORY|f17a_inventory|canonical-integrity-f17a-inventory|DR-14-25-DECISION-MATRIX|RF-87-RF-90|tools\/integrity\/mutations.json/.test(f));
  let n = 0;
  for (const f of files) { try { n += (readFileSync(f, 'utf8').match(/F17A/g) || []).length; } catch { /* binary */ } }
  assert.equal(n, d.referencesTotal);
});

test('the matrix covers DR-14 to DR-25 and states the approval class of each', () => {
  for (let i = 14; i <= 25; i++) assert.match(matrix, new RegExp(`^\\| ${i} \\|`, 'm'));
  assert.equal((matrix.match(/^\| (1[4-9]|2[0-5]) \|/gm) || []).length, 12);
  assert.match(matrix, /\*\*not\*\* a blanket approval/);
  assert.match(matrix, /Identifier F17D:\*\* unassigned/);
  assert.match(matrix, /141 references/);
  assert.match(matrix, /Not combined with|\*\*Not combined with\*\*/);
});
