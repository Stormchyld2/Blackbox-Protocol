import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync, readdirSync } from 'node:fs';

const a = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/comprehensive_audit.py'], { encoding: 'utf8' }));
const doc = readFileSync('Development/Audits/COMPREHENSIVE-AUDIT-2026-12-07.md', 'utf8');

test('the audit report states the machine facts and does not declare completeness', () => {
  assert.ok(a.classes.documents >= 71); // report text is as of its date; the audit is re-run in the final block
  assert.equal(a.classes.approved_canonical, 10); // live count; the dated report text keeps its snapshot of 9
  assert.ok(a.classes.requires_author_approval >= 49);
  assert.deepEqual(a.classes.unclassified, []);
  assert.equal(a.scenarios.FAIL, 0);
  assert.equal(a.scenarios.BLOCKED, 0);
  assert.deepEqual(a.scenarios.flags, ['C5b', 'C9a', 'S3c']);
  assert.deepEqual(a.disclosure.pathLeaks, []);
  assert.equal(a.disclosure.gmReferencesMatchPinned, true);
  assert.equal(a.disclosure.underReview.length, 10);
  assert.match(doc, /the paper rules are not complete/);
  assert.match(doc, /declares nothing complete/);
  assert.match(doc, /71 Proposed or audit-owned documents/);
  assert.match(doc, /9 approved canonical, 6 require reconciliation, 49 require author approval/);
  assert.match(doc, /16 PASS, 3 FLAG, 0 BLOCKED, 0 FAIL/);
  assert.match(doc, /no human tabletop playtest has been run/);
});

test('remaining GM-authority wording and mutation counts match the report', () => {
  assert.equal(a.authorityPlaceholders['Rules/World-Systems/F22A-Property-and-Headquarters.md'], 0); // 1 at report time; replaced by the RF-01 starting-asset procedure (author decision 2026-12-09)
  assert.equal(a.authorityPlaceholders['data/dead-zone/DEAD-ZONE-CATALOGUE.json'], 0); // resolved after the report: replaced by the F17C assessment reference
  assert.equal(a.authorityPlaceholders['data/dead-zone/DEAD-ZONE-CATALOGUE.json assessment reference'], 173);
  assert.match(doc, /173 Dead Zone local catalogue candidates/);
  assert.ok(a.counts.mutationEntries >= 122, 'the audit report states the count at audit time; the suite only grows');
  assert.ok(a.counts.realMutations >= 120);
  assert.match(doc, /122 entries: 120 real mutations/);
  assert.ok(a.counts.testFiles >= readdirSync('tests').filter((f) => f.endsWith('.test.mjs')).length - 0);
});
