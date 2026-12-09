import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync, readdirSync } from 'node:fs';

const read = (p) => readFileSync(p, 'utf8');
const cls = JSON.parse(read('Development/Audits/PROPOSED-DOCUMENT-CLASSIFICATION-2026-12-07.json'));

test('identifiers are unique: F18B is financing and the Signal Lost market procedure is F18C', () => {
  assert.ok(existsSync('Rules/World-Systems/F18C-Signal-Lost-Market-Procedure.md'));
  assert.ok(!existsSync('Rules/World-Systems/F18B-Signal-Lost-Market-Procedure.md'));
  assert.ok(existsSync('Mechanics/Equipment-and-Economy/F18B-Cindrix-Financial-and-Purchase-Financing.md'));
  assert.match(read('Rules/World-Systems/F18C-Signal-Lost-Market-Procedure.md'), /^# F18C Signal Lost market procedure/);
  const ids = [];
  for (const d of ['Rules/World-Systems', 'Mechanics/Equipment-and-Economy', 'Mechanics/Crafting-and-Construction']) {
    for (const f of readdirSync(d)) { const m = f.match(/^(F\d+[A-Z]?)-/); if (m) ids.push(m[1]); }
  }
  const dup = [...new Set(ids.filter((i, n) => ids.indexOf(i) !== n))];
  assert.deepEqual(dup, [], 'no duplicate rule identifier remains (F17A carry capacity, F17D availability)');
  assert.ok(ids.includes('F17A') && ids.includes('F17D'));
});

test('stale recipe header and rule index are corrected', () => {
  assert.match(JSON.parse(read('Mechanics/Crafting-and-Construction/CRAFTING-RECIPES-CORE.json')).status, /^proposed Core recipe draft; 50 proposed/);
  const idx = read('Rules/GLOSSARY-AND-RULES-INDEX.md');
  assert.match(idx, /the rules apply in every era/);
  assert.match(idx, /\| F22H \| Construction materials, trade units, equipment \| Proposed \|/);
  assert.match(idx, /\| F22 \| Construction and settlements \| Approved \|/);
  for (const id of ['F17C', 'F18C', 'F22A', 'F22B', 'F22C', 'F22D', 'F22E', 'F22F', 'F22G', 'F22H']) assert.ok(idx.includes('| ' + id + ' |'), id);
});

test('every document awaiting author approval is reviewed individually and the review is current', () => {
  const fresh = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/approval_review.py'], { encoding: 'utf8' }));
  const committed = JSON.parse(read('Development/Audits/AUTHOR-APPROVAL-DOCUMENT-REVIEW-2026-12-08.json'));
  assert.deepEqual(committed, fresh);
  const waiting = Object.entries(cls.documents).filter(([, v]) => v.class === 'requires_author_approval').map(([k]) => k).sort();
  assert.deepEqual(fresh.documents.map((d) => d.path), waiting);
  for (const d of fresh.documents) { assert.ok(d.decides && d.dependsOn && d.recommendation, d.path); }
  assert.match(read('Development/Audits/AUTHOR-APPROVAL-DOCUMENT-REVIEW-2026-12-08.md'), /nothing is approved, promoted or changed/);
});

test('the playtest register never reports a playtest as done and the decision register is complete', () => {
  const pt = read('Development/Audits/HUMAN-PLAYTEST-REGISTER-2026-12-08.md');
  assert.match(pt, /no human playtest has been conducted/);
  const rows = pt.split('\n').filter((l) => /^\| (C5b|C9a|S3c|P-0\d) /.test(l));
  assert.equal(rows.length, 8);
  for (const r of rows) assert.match(r, /\| No \| none \|$/);
  const dr = read('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md');
  const items = dr.split('\n').filter((l) => /^\| DR-\d\d /.test(l));
  assert.equal(items.length, 26);
  for (const r of items) assert.equal(r.split('|').length, 8, r);
  assert.match(dr, /nothing here is approved/);
});
