// CICA Block 4: constants concordance. A constant that several canonical documents state
// must match in each and must not be contradicted anywhere in scope.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';

const register = JSON.parse(fs.readFileSync('tests/fixtures/constants-register.json', 'utf8'));
const tracked = execFileSync('git', ['ls-files', '-z']).toString().split('\0').filter(Boolean);
const read = (p) => fs.readFileSync(p, 'utf8');

test('register is not vacuous', () => {
  assert.ok(register.constants.length >= 9);
  assert.ok(register.constants.reduce((n, c) => n + c.required.length, 0) >= 50);
});

for (const c of register.constants) {
  test(`constant "${c.id}": every required statement is present`, () => {
    const missing = [];
    for (const r of c.required) {
      if (!fs.existsSync(r.path)) { missing.push(`${r.path}: file missing`); continue; }
      if (!new RegExp(r.pattern, r.flags || '').test(read(r.path))) missing.push(`${r.path}: ${r.pattern}`);
    }
    assert.deepEqual(missing, []);
  });
  test(`constant "${c.id}": no contradictory statement in scope`, () => {
    const hits = [];
    for (const f of c.forbidden || []) {
      const rx = new RegExp(f.pattern, 'gi');
      for (const file of tracked) {
        if (!file.endsWith('.md') || !f.scope.some((s) => file.startsWith(s))) continue;
        const m = read(file).match(rx);
        if (m) hits.push(`${file}: ${f.note}: "${m[0].slice(0, 80)}"`);
      }
    }
    assert.deepEqual(hits, []);
  });
}

test('negative controls: contradictory text is detected', () => {
  const funds = register.constants.find((c) => c.id === 'starting-funds').forbidden[0];
  assert.ok(new RegExp(funds.pattern, 'i').test('character begins with $3,000 total accessible funds'));
  assert.ok(!new RegExp(funds.pattern, 'i').test('character begins with $2,500 total accessible funds'));
  const era = register.constants.find((c) => c.id === 'era-dates').forbidden[0];
  assert.ok(new RegExp(era.pattern, 'i').test('Signal Lost 2031–2040'));
  assert.ok(!new RegExp(era.pattern, 'i').test('Signal Lost 2031–2045'));
});
