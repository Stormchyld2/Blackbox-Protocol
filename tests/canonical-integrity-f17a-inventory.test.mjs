import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';

const d = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/f17a_inventory.py'], { encoding: 'utf8' }));
const stored = JSON.parse(readFileSync('Development/Audits/F17A-REFERENCE-INVENTORY-2026-12-09.json', 'utf8'));
const matrix = readFileSync('Development/Audits/DR-14-25-DECISION-MATRIX-2026-12-09.md', 'utf8');
const CARRY = 'Mechanics/Equipment-and-Economy/F17A-Carry-Capacity-and-Encumbrance.md';
const AVAIL = 'Rules/World-Systems/F17D-Availability-Codes-and-Era-Access.md';
const SKIPRE = /F17A-REFERENCE-INVENTORY|f17a_inventory|canonical-integrity-f17a-inventory|canonical-integrity-final-audit|DR-14-25-DECISION-MATRIX|FINAL-COMPREHENSIVE-AUDIT|RF-87-RF-90|tools\/integrity\/mutations.json/;
const tracked = execFileSync('git', ['ls-files'], { encoding: 'utf8' }).split('\n').filter((f) => f && !f.startsWith('node_modules') && !SKIPRE.test(f));
const text = (f) => { try { return readFileSync(f, 'utf8'); } catch { return null; } };
const HIST = (f) => f.startsWith('Development/') || f === 'tools/integrity/readiness_baseline.py' || f.startsWith('tests/canonical-integrity-housekeeping');

test('identifier uniqueness: two distinct documents, F17D is the availability document, no old path remains', () => {
  assert.ok(existsSync(CARRY));
  assert.ok(existsSync(AVAIL));
  assert.ok(!existsSync('Rules/World-Systems/F17A-Availability-Codes-and-Era-Access.md'));
  assert.match(readFileSync(CARRY, 'utf8').split('\n')[0], /^# F17A: Carry capacity/);
  assert.match(readFileSync(AVAIL, 'utf8').split('\n')[0], /^# F17D Availability codes and era access$/);
  const ids = [];
  for (const dir of ['Rules/World-Systems', 'Mechanics/Equipment-and-Economy', 'Mechanics/Crafting-and-Construction']) for (const f of readdirSync(dir)) { const m = f.match(/^(F\d+[A-Z]?)-/); if (m) ids.push(m[1]); }
  assert.equal(new Set(ids).size, ids.length);
  assert.equal(ids.filter((i) => i === 'F17A').length, 1);
  assert.equal(ids.filter((i) => i === 'F17D').length, 1);
  assert.deepEqual(d.errors, []);
  assert.equal(d.f17dInCarryFiles, 0);
});

test('the full inventory of 141 references reconciles to the resolved assignments', () => {
  assert.deepEqual(d.baseline, { total: 141, carry: 70, availability: 47, historicalOrRegister: 19, unresolved: 5 });
  // carry: the 70 carry references, the four unresolved ones assigned to carry capacity, and the glossary line that now names F17A twice
  assert.equal(d.f17aCarry, 70 + 4 + 2);
  // availability: the 47 availability references, less the historical baseline generator, plus the glossary's F17D
  assert.equal(d.f17dAvailability, 47 - 1 + 1);
  assert.equal(stored.f17aCarry, d.f17aCarry);
  assert.equal(stored.f17dAvailability, d.f17dAvailability);
  assert.ok(stored.references.length > 0);
  // independent count of the literal identifiers outside historical records
  let a = 0, dd = 0;
  for (const f of tracked) { const t = text(f); if (t === null || HIST(f)) continue; a += (t.match(/F17A/g) || []).length; dd += (t.match(/F17D/g) || []).length; }
  assert.equal(a, d.f17aCarry);
  assert.equal(dd, d.f17dAvailability);
});

test('availability documents never cite F17A and carry documents never cite F17D', () => {
  for (const f of tracked) {
    const t = text(f); if (t === null || HIST(f) || f === 'Rules/GLOSSARY-AND-RULES-INDEX.md') continue;
    if (/^(Rules\/World-Systems\/F17[BCD]|Rules\/World-Systems\/F18C|data\/dead-zone\/|World\/Equipment-and-Commerce\/)/.test(f)) assert.ok(!t.includes('F17A'), `${f} cites F17A`);
    if (/^(Mechanics\/Equipment-and-Economy\/F17A|Rules\/Optional-and-Configuration\/F28|Publications\/|Resources\/|tools\/sheets\/)/.test(f)) assert.ok(!t.includes('F17D'), `${f} cites F17D`);
  }
});

test('the five formerly unresolved references were read in context and assigned', () => {
  const f28 = readFileSync('Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md', 'utf8');
  assert.ok(!f28.includes('F17D'));
  assert.match(f28, /F17A\/F18A\/F18B in Mechanics\/Equipment-and-Economy/); // F28 defines F17A as the Mechanics document
  assert.ok(!/Availability-Codes|era access/i.test(f28));                      // and never cites the availability document
  assert.match(f28, /F17, F17A, F18, F18A and F18B remain their own authorities/);
  assert.match(f28, /complete F36 playtesting of F17A\/F18A\/economic assumptions/);
  assert.match(f28, /complete F17A\/F18A economic and workload playtests/);
  assert.match(readFileSync('Publications/Players-Handbook/CORE-RULEBOOK.md', 'utf8'), /F17A: seven attributes\/350 points[^\n]*pound\/ounce capacity including Athletics adjustment/);
  assert.equal(d.glossaryNamesBoth, true);
  assert.match(readFileSync('Rules/GLOSSARY-AND-RULES-INDEX.md', 'utf8'), /Carry capacity and encumbrance: F17A\. Availability codes and era access: F17D \(numbered F17A before 2026-12-09\)\./);
});

test('every link or path naming an F17A or F17D document resolves', () => {
  let n = 0;
  for (const f of tracked) {
    const t = text(f); if (t === null || HIST(f) || f === 'tools/c5-path-map.json' || /\.json$/.test(f) && f.startsWith('tests/fixtures')) continue;
    for (const m of t.matchAll(/(?:\.\.\/|\.\/)*(?:[\w.-]+\/)*F17[AD]-[A-Za-z-]+\.md/g)) {
      const p = m[0];
      if (t[m.index - 1] === '[') continue; // a link label, not a path
      const ok = existsSync(p.startsWith('..') || p.startsWith('.') ? resolve(dirname(f), p) : p) || existsSync(resolve(dirname(f), p));
      assert.ok(ok, `${f}: ${p}`);
      n++;
    }
  }
  assert.ok(n >= 8);
});

test('matrix and registers record the final decision; RF-70 is closed and RF-86 is closed', () => {
  const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
  const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8').split('\n');
  assert.match(reg, /\*\*Final decision 2026-12-09:\*\* the five references were read in context/);
  assert.match(rf.find((l) => l.startsWith('| RF-02 ')), /Closed \(DR-25 decision, 2026-12-09\)/);
  assert.match(rf.find((l) => l.startsWith('| RF-70 ')), /Closed \(RF-70, 2026-12-09\)/);
  assert.match(rf.find((l) => l.startsWith('| RF-86 ')), /Closed \(RF-86, 2026-12-09\)/);
  assert.match(rf.find((l) => l.startsWith('| RF-94 ')), /Nonblocking, deferred/);
  assert.match(matrix, /DR-25/);
});

test('token classes are enforced: F17D in carry files, F17A in availability files and unassigned tokens are errors', () => {
  const run = (kind, token, f) => JSON.parse(execFileSync('python3', ['-c', `import sys, json; sys.path.insert(0, 'tools/integrity'); import f17a_inventory as m; print(json.dumps(m.token_errors(${JSON.stringify(kind)}, ${JSON.stringify(token)}, ${JSON.stringify(f)})))`], { encoding: 'utf8' }));
  assert.deepEqual(run('carry', 'F17D', 'Rules/World-Systems/F28-Complexity.md'), ['F17D in a carry-capacity file']);
  assert.deepEqual(run('carry', 'F17D', 'Rules/GLOSSARY-AND-RULES-INDEX.md'), []); // the glossary names both documents
  assert.deepEqual(run('availability', 'F17A', 'Rules/World-Systems/F17D-Availability-Codes-and-Era-Access.md'), ['F17A in an availability file']);
  assert.deepEqual(run('unassigned', 'F17A', 'x.md'), ['F17A not assigned']);
  assert.deepEqual(run('carry', 'F17A', 'x.md'), []);
  assert.deepEqual(run('availability', 'F17D', 'x.md'), []);
});

test('historical statements in the DR-14..25 matrix and the O-080 report are kept as written and each is followed by the later decision', () => {
  const mx = readFileSync('Development/Audits/DR-14-25-DECISION-MATRIX-2026-12-09.md', 'utf8');
  const lines = mx.split('\n');
  const row25 = lines.find((l) => l.startsWith('| 25 | Duplicate identifier F17A'));
  assert.ok(row25, 'matrix row 25');
  assert.match(row25, /no rename until approved/);
  const status = lines.find((l) => l.startsWith('DR-14 forms, units and packages approved'));
  assert.ok(status, 'decision status paragraph');
  assert.match(status, /\*\*5 unresolved\*\*\), so the rename is \*\*not applied\*\* and DR-25 stays pending/);
  assert.match(lines.find((l) => l.includes('Identifier F17D:**')), /Identifier F17D:\*\* unassigned/);
  const finalAt = lines.findIndex((l) => l.startsWith('## Final decision on DR-25'));
  assert.ok(finalAt > lines.indexOf(row25), 'the final decision section follows the pending row');
  assert.match(lines[finalAt + 1], /The availability document is now F17D/);
  assert.ok(!lines.some((l) => l.startsWith('| 25x |')));
  // O-080 report: the verification finding stands and the implementation addendum records what was then applied
  const ver = readFileSync('Development/Audits/O080-KIT-VERIFICATION-2026-12-09.md', 'utf8');
  const vl = ver.split('\n');
  assert.match(vl[2], /Status: audit finding document\. \*\*Nothing is applied\.\*\*/);
  assert.match(ver, /cannot be applied as approved/);
  assert.ok(ver.indexOf('## Implementation addendum') > ver.indexOf('cannot be applied as approved'));
  assert.match(ver, /EQ-146 Veterinary field kit\*\* was added to the catalogue/);
  assert.ok(!/\*\*The kit is applied\.\*\*/.test(vl[2]));
});
