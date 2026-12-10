import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync, readdirSync } from 'node:fs';

const DIR = 'Development/Playtesting/HUMAN-PLAYTEST-PACKAGE';
const files = readdirSync(DIR).filter((f) => f.endsWith('.md')).sort();
const read = (p) => readFileSync(p, 'utf8');
const LABEL = 'NONCANONICAL — PLAYTEST ONLY';

test('package has the required materials (00 to 08)', () => {
  for (const n of ['00-README', '01-GM-GUIDE', '02-TRACK-A', '03-TRACK-B', '04-TRACK-C', '05-CROSS-ERA', '06-REFERENCE', '07-COVERAGE', '08-ERA-PREGENS', '09-SESSION-A1']) {
    assert.ok(files.some((f) => f.startsWith(n)), `missing ${n}`);
  }
  const gm = read(`${DIR}/01-GM-GUIDE-SETUP-AND-FORMS.md`);
  for (const t of [/feedback form/i, /observation form/i, /findings log/i, /Blocking mechanical defect/, /Rules ambiguity/, /Balance concern/, /Usability issue/, /Optional improvement/]) assert.match(gm, t);
  const ref = read(`${DIR}/06-REFERENCE-SHEETS.md`);
  assert.match(ref, /Signal Lost era start card/);
  assert.match(ref, /Dead Zone era start card/);
  assert.match(ref, /Days of food/);
});

test('every package file carries the noncanonical label', () => {
  for (const f of files) assert.ok(read(`${DIR}/${f}`).includes(LABEL), f);
});

test('every cited path exists and every cited heading appears in its file', () => {
  const pathRe = /`([A-Za-z0-9_.\/-]+\.(?:md|json|mjs|py|html))`/g;
  let cites = 0;
  for (const f of files) {
    const text = read(`${DIR}/${f}`);
    for (const row of text.split('\n')) {
      let last = null;
      const tokens = [...row.matchAll(/`([A-Za-z0-9_.\/-]+\.(?:md|json|mjs|py|html))`|§"([^"]+)"/g)];
      for (const t of tokens) {
        if (t[1]) {
          if (t[1].includes('/')) { assert.ok(existsSync(t[1]), `${f}: missing path ${t[1]}`); last = t[1]; cites++; }
        } else if (last && last.endsWith('.md')) {
          const heading = t[2].toLowerCase();
          const ok = read(last).split('\n').some((l) => /^#{1,6} /.test(l) && l.replace(/^#+\s*/, '').toLowerCase().includes(heading));
          assert.ok(ok, `${f}: heading "${t[2]}" not in ${last}`);
          cites++;
        }
      }
    }
  }
  assert.ok(cites > 100, `only ${cites} citations checked`);
});

test('generated pregen file equals fresh tool output and invariants hold', () => {
  const fresh = execFileSync('python3', ['-I', 'tools/integrity/playtest_pregens.py', '--markdown'], { encoding: 'utf8' });
  assert.equal(read(`${DIR}/08-ERA-PREGENS.generated.md`).trimEnd(), fresh.trimEnd());
  const p = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/playtest_pregens.py'], { encoding: 'utf8' }));
  assert.deepEqual(p.map((x) => x.id), ['B-1', 'B-2', 'B-3', 'C-1', 'C-2', 'C-3', 'C-4']);
  for (const x of p) {
    assert.equal(Object.values(x.attrs).reduce((a, b) => a + b, 0), 350);
    assert.ok(Math.max(...Object.values(x.skills)) <= 85);
    assert.ok(x.kit_oz <= x.carry_oz);
  }
});

test('Signal Lost track uses dollars only and Dead Zone track never prices in dollars', () => {
  const b = read(`${DIR}/03-TRACK-B-SIGNAL-LOST.md`);
  const c = read(`${DIR}/04-TRACK-C-DEAD-ZONE.md`);
  assert.match(b, /Do not use Dead Zone barter, BVU/);
  assert.doesNotMatch(b.replace(/BVU or Dead Zone merchant|Dead Zone barter, BVU/g, ''), /\d BVU/);
  assert.match(c, /no dollar price is ever converted to BVU/);
  assert.doesNotMatch(c.replace(/no dollar price is ever converted to BVU|Do not apply Signal Lost market states or dollars anywhere/g, ''), /\$\d/);
});

test('RF-103 and RF-104 limits are recorded and no mass is invented', () => {
  const c = read(`${DIR}/04-TRACK-C-DEAD-ZONE.md`);
  assert.match(c, /RF-103 limit/);
  assert.match(c, /RF-104/);
  assert.match(c, /does not estimate/);
  const reg = read('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
  assert.match(reg, /^\| RF-105 \|.*(Nonblocking, deferred|Closed \(RF-105, 2026-12-09\)) \|$/m);
});

test('no classified history terms appear in the package', () => {
  for (const f of files) assert.doesNotMatch(read(`${DIR}/${f}`), /Looking Glass|Blackbox Initiative|Continuity Zero/i, f);
});

test('the package states that no human playtest was conducted', () => {
  assert.match(read(`${DIR}/00-README-AND-SOURCE-AUTHORITY.md`), /no human playtest|not human-tested|has not been (?:played|human)/i);
});
