import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const MATRIX = 'History/Shared/CORPORATE-CONTINUITY-MATRIX.md';
const register = JSON.parse(readFileSync('data/visibility/h05-source-register.proposed.json', 'utf8'));
const classes = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/proposed_classes.py', '--full'], { encoding: 'utf8' }));

test('the corporate continuity matrix is registered as restricted GM material, never raw-exportable', () => {
  const recs = register.records.filter(r => r.path === MATRIX);
  assert.equal(recs.length, 1);
  assert.equal(recs[0].classification, 'gm_only');
  assert.equal(recs[0].rawPublicExport, false);
  assert.equal(recs[0].earliestYear, null);
});

test('no History markdown file lacks a source-register record', () => {
  const files = execFileSync('git', ['ls-files', 'History'], { encoding: 'utf8' }).split('\n').filter(f => f.endsWith('.md'));
  const reg = new Set(register.records.map(r => r.path));
  assert.deepEqual(files.filter(f => !reg.has(f)), []);
});

test('the matrix is classified approved_canonical (creator) with its header approval and unresolved items kept open', () => {
  const row = classes.documents[MATRIX];
  assert.equal(row.class, 'approved_canonical');
  assert.equal(row.decisionOwner, 'creator');
  assert.match(row.headerEvidence, /Creator-approved/);
  assert.match(row.rationale, /not player-facing/);
  assert.match(row.rationale, /not a mechanical rule/);
  const doc = readFileSync(MATRIX, 'utf8');
  assert.match(doc, /remain pending/);
  assert.match(doc, /do not publish this cross-era planning document wholesale/i);
});

test('the matrix is absent from every player-facing projection source', () => {
  for (const f of ['data/visibility/player-facing-disclosure-baseline.proposed.json', 'data/visibility/h05-economic-projection.proposed.json', 'data/visibility/h05-cross-application-contract.proposed.json']) {
    assert.ok(!readFileSync(f, 'utf8').includes('CORPORATE-CONTINUITY-MATRIX'), f);
  }
});
