// CICA Block 5: R01-R06 owner document must match the DESIGN-NOTES provenance copy exactly,
// and the reader-facing mirrors must state the same ladder, degrees and clamp.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';

const owner = fs.readFileSync('Rules/Foundation/R01-R06-CORE-RESOLUTION.md', 'utf8');
const notes = fs.readFileSync('Development/DESIGN-NOTES.md', 'utf8');
const HEAD = '## Core resolution specification — audit items 2.1–2.6';
const block = (t) => {
  const lines = t.split('\n'); const i = lines.findIndex((l) => l.startsWith(HEAD));
  assert.ok(i >= 0, 'section heading missing');
  let j = i + 1; while (j < lines.length && !lines[j].startsWith('## ')) j++;
  return lines.slice(i, j).join('\n').trim();
};

test('owner document and DESIGN-NOTES hold identical R01-R06 text', () => {
  assert.equal(block(owner), block(notes));
});

test('owner document contains all six procedures and the probability table', () => {
  for (const h of ['### R01 Direct attribute checks', '### R02 Assistance, retries and extended checks', '### R03 Difficulty and modifier handling', '### R04 Circumstance D20', '### R05 Psychological pressure', '### R06 Probability reference'])
    assert.ok(owner.includes(h), h);
  assert.ok(/\| 40 \| 1 \| 7 \| 12 \| 20 \| 59 \| 1 \|/.test(owner));
});

test('negative control: a changed ladder in the owner document would differ from DESIGN-NOTES', () => {
  assert.notEqual(block(owner.replace('-30 severe', '-35 severe')), block(notes));
});
