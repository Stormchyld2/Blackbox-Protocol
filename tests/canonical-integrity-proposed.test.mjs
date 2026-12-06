// CICA Block 6: the proposed-documents approval register must be current, every disposition is a
// recommendation, and the creator decision briefs file keeps its decision status and recommendations labelled.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';

test('approval register is current (regenerate with tools/integrity/proposed_register.py)', () => {
  const out = execFileSync('python3', ['-I', 'tools/integrity/proposed_register.py', '--check']).toString();
  assert.match(out, /register current/);
});

test('register says dispositions are recommendations, not approvals, and has no unclassified rows', () => {
  const t = fs.readFileSync('Development/Audits/PROPOSED-DOCUMENTS-APPROVAL-REGISTER-2026-12-06.md', 'utf8');
  assert.match(t, /recommendations from path rules, not approvals/);
  assert.ok(!t.includes('| Unclassified |'));
  assert.ok((t.match(/^\| `/gm) || []).length >= 40);
});

test('decision briefs: eleven open items plus recorded decisions, all marked as requiring a creator decision', () => {
  const t = fs.readFileSync('Development/Audits/CREATOR-DECISION-BRIEFS-2026-12-06.md', 'utf8');
  const open = t.split('## Open decisions')[1].split('## Not decided here')[0];
  const heads = open.match(/^### /gm) || [];
  assert.equal(heads.length, 11);
  assert.match(t, /REQUIRES CREATOR DECISION/);
  const recs = open.match(/\*\*Recommendation[^*]*\*\*/g) || [];
  assert.equal(recs.length, 11, 'every open decision needs a labelled recommendation');
  assert.match(t, /nothing here is approved canon/i);
});
