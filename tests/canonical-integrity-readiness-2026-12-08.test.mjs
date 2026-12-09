import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const pp = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/paper_play_eras.py'], { encoding: 'utf8' }));
const ca = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/comprehensive_audit.py'], { encoding: 'utf8' }));
const ra = readFileSync('Development/Audits/READINESS-ASSESSMENT-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');

test('paper play covers every area in every era and never reports a failure as a pass', () => {
  assert.deepEqual(pp.counts, { PASS: 8, FLAG: 2, FAIL: 0 });
  assert.deepEqual(pp.eras, ['All eras', 'Core', 'Dead Zone', 'Signal Lost']);
  assert.deepEqual(pp.areas, ['agricultural year', 'construction', 'crafting', 'economic transactions', 'property acquisition', 'settlement operations']);
  assert.equal(pp.scenarios.find((s) => s.id === 'E8').status, 'FLAG');
  assert.equal(pp.scenarios.find((s) => s.id === 'E10').status, 'FLAG');
  const e3 = pp.scenarios.find((s) => s.id === 'E3');
  assert.equal(e3.status, 'PASS');
  assert.match(e3.detail, /0.09 of a worker's 159.6 productive days, 0.05 of the 266 usable days/);
  assert.match(pp.humanPlaytest, /not conducted/);
});

test('the readiness assessment keeps six levels separate and declares nothing complete', () => {
  assert.match(ra, /the paper rules are not complete, and nothing here claims they are/);
  for (const l of ['1. Canonical mechanical completeness', '2. Cross-system consistency', '3. Structural and regression verification', '4. Human playtest readiness', '5. Human playtest validation', '6. Publication readiness']) assert.ok(ra.includes(l), l);
  assert.match(ra, /\*\*Not complete\*\*/);
  assert.match(ra, /5\. Human playtest validation \| \*\*Not started\*\*/);
  assert.match(ra, new RegExp(`${ca.classes.requires_author_approval} await author approval`));
  assert.match(ra, new RegExp(`${pp.counts.PASS} PASS, ${pp.counts.FLAG} FLAG, ${pp.counts.FAIL} FAIL`));
});

test('the remaining findings register lists every finding as open with a next step', () => {
  const rows = rf.split('\n').filter((l) => /^\| RF-\d{2,3} /.test(l));
  assert.equal(rows.length, 103);
  for (const r of rows) assert.equal(r.split('|').length, 8, r);
  assert.match(rf, /every finding stays open until the evidence closes it/);
});
