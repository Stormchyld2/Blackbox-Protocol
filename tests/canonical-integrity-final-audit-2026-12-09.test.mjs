import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync, readdirSync } from 'node:fs';

const a = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/comprehensive_audit.py'], { encoding: 'utf8' }));
const doc = readFileSync('Development/Audits/FINAL-COMPREHENSIVE-AUDIT-2026-12-09.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const rows = rf.split('\n').filter((l) => /^\| RF-\d{2,3} /.test(l)).map((l) => l.split('|').map((x) => x.trim()));
const cls = (c) => rows.filter((r) => r[6].startsWith(c)).length;

test('the final audit report matches the machine facts and declares nothing complete', () => {
  assert.match(doc, /\*\*declares nothing complete\*\*/);
  assert.match(doc, new RegExp(`${a.classes.documents} Proposed or audit-owned documents, ${a.classes.approved_canonical} approved canonical, ${a.classes.requires_reconciliation} require reconciliation, ${a.classes.requires_author_approval} await author approval, ${a.classes.superseded} superseded, ${a.classes.reference_only} reference-only, ${a.classes.unclassified.length} unclassified`));
  assert.match(doc, new RegExp(`${a.scenarios.PASS} PASS, ${a.scenarios.FLAG} FLAG, ${a.scenarios.BLOCKED} BLOCKED, ${a.scenarios.FAIL} FAIL`));
  assert.match(doc, new RegExp(`${a.counts.realMutations} real mutations`));
  // The report records the scan taken at audit time. The live scan may cover more files as historical records are added (History/), so the count is a
  // floor, not an equality: coverage may grow but never shrink below the audited baseline, and leak detection stays exact (zero path leaks now and recorded).
  const rec = doc.match(/\((\d+) files scanned, (\d+) path leaks/);
  assert.ok(rec, 'the report records the scan');
  assert.ok(a.disclosure.filesScanned >= Number(rec[1]), `live scan covers ${a.disclosure.filesScanned} files, fewer than the ${rec[1]} audited`);
  assert.equal(Number(rec[2]), 0);
  assert.equal(a.disclosure.pathLeaks.length, 0);
  assert.equal(a.scenarios.FAIL, 0);
  assert.deepEqual(a.disclosure.pathLeaks, []);
});

test('finding counts in the report equal the register and RF-70 and RF-86 are closed', () => {
  assert.match(doc, new RegExp(`${rows.length} rows; ${cls('Blocking')} blocking, ${cls('Nonblocking')} nonblocking deferred, ${cls('Dependent')} dependent on human playtest, ${cls('Closed')} closed by decision`));
  assert.match(doc, new RegExp(`${cls('Blocking')} blocking findings`));
  for (const r of rows.filter((x) => x[6].startsWith('Blocking'))) assert.ok(doc.includes(r[1]), `${r[1]} missing from the report`);
  assert.ok(rows.find((r) => r[1] === 'RF-70')[6].startsWith('Closed (RF-70'));
  assert.ok(rows.find((r) => r[1] === 'RF-86')[6].startsWith('Closed (RF-86'));
  assert.match(doc, /RF-70 was blocking when this report was written and was closed on 2026-12-09 as an accepted economic design decision \(Option A\)\. RF-86 was blocking when this report was written and was closed on 2026-12-09/);
});

test('the report records the DR-25 and DR-17 outcomes (DR-25 later applied by addendum)', () => {
  assert.match(doc, /141 references reconciled individually \(70 carry, 47 availability, 19 historical or register, 5 unresolved\)/);
  // section 5 records the state at audit time; the addendum below it says that state was superseded (checked separately so one cannot mask the other)
  const sec5 = doc.split('\n').find((l) => l.startsWith('- Duplicate identifier F17A'));
  assert.match(sec5, /the F17D rename is not applied/);
  assert.match(doc, /Section 5 above records the state before that decision, in which the F17D rename is not applied/);
  assert.match(doc, /cannot be reproduced without duplicating EQ-057, EQ-058 and EQ-045/);
  assert.ok(!readdirSync('Rules/World-Systems').includes('F17A-Availability-Codes-and-Era-Access.md'));
  assert.match(doc, /## Addendum, after the author's DR-25 decision/);
  assert.match(doc, /availability document was renamed F17D/);
  assert.ok(readdirSync('Rules/World-Systems').some((f) => f.startsWith('F17D')));
});
