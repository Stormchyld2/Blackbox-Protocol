import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const full = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/proposed_classes.py', '--full'], { encoding: 'utf8' }));
const rec = JSON.parse(readFileSync('Development/Audits/PROPOSED-DOCUMENT-CLASSIFICATION-2026-12-07.json', 'utf8'));
const CLASSES = ['approved_canonical', 'requires_reconciliation', 'requires_author_approval', 'superseded', 'rejected', 'reference_only'];

test('every proposed document is classified exactly once, into one of the six classes, and the record is current', () => {
  assert.deepEqual(rec.documents, full.documents);
  assert.deepEqual(rec.summary, full.summary);
  assert.deepEqual(full.summary.unclassified, []);
  assert.deepEqual(full.summary.classifiedButNotProposed, []);
  assert.ok(full.summary.documents >= 68);
  for (const [p, v] of Object.entries(full.documents)) { assert.ok(CLASSES.includes(v.class), p); assert.ok(v.rationale.length > 20 && v.decisionOwner, p); }
});

test('nothing is promoted without authority: approved canonical needs an approval recorded in the document itself', () => {
  const ac = Object.entries(full.documents).filter(([, v]) => v.class === 'approved_canonical');
  assert.equal(ac.length, 10);
  for (const [p, v] of ac) assert.match(v.headerEvidence, /approved|decisions below are approved/i, p);
  for (const [p, v] of Object.entries(full.documents)) if (/Proposed \(P\)/.test(v.headerEvidence)) assert.notEqual(v.class, 'approved_canonical', p);
});

test('rejections need a creator ruling (none), superseded needs the authority index, and the pinned counts hold', () => {
  const s = full.summary;
  assert.equal(s.rejected, 0);
  assert.deepEqual([s.approved_canonical, s.requires_reconciliation, s.requires_author_approval, s.superseded, s.reference_only], [10, 4, 61, 3, 5]);
  assert.equal(full.documents['History/Reference/DZ-INF-MECHANICAL-REQUIREMENTS.md'].class, 'reference_only');
  const idx = readFileSync('World/Equipment-and-Commerce/CATALOGUE-AUTHORITY-INDEX.md', 'utf8');
  for (const [p, v] of Object.entries(full.documents)) if (v.class === 'superseded') assert.ok(idx.includes(p.split('/').pop()), p);
});
