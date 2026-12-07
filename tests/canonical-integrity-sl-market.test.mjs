import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const g = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/sl_market.py', '--examples'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F18B-Signal-Lost-Market-Procedure.md', 'utf8');
const f18 = readFileSync('Rules/World-Systems/F18-Economics-and-Trade.md', 'utf8');
const ex = Object.fromEntries(g.examples.map((e) => [e.id, e.result]));

test('factors sit inside the F18 Signal Lost ranges and the document states them', () => {
  assert.equal(g.withinF18Ranges, true);
  assert.deepEqual(g.factors, { Plentiful: '1', Short: '3', Scarce: '10' });
  assert.deepEqual(g.weeklyCap, { Plentiful: null, Short: 4, Scarce: 1 });
  assert.ok(doc.includes('| Short | ×3 | 4 |') && doc.includes('| Scarce | ×10 | 1 |') && doc.includes('| Plentiful | ×1 |'));
  assert.ok(f18.includes('F18B-Signal-Lost-Market-Procedure.md'));
});

test('state table: nine cells, every cell filled, document table equals the tool', () => {
  assert.equal(Object.keys(g.states).length, 9);
  const rows = { Open: 'Open', Disrupted: 'Disrupted', Cut: 'Cut' };
  for (const [r] of Object.entries(rows)) {
    const line = doc.split('\n').find((l) => l.startsWith(`| ${r} |`));
    const cells = line.split('|').map((c) => c.trim()).filter(Boolean).slice(1);
    ['Yes', 'Partial', 'None'].forEach((col, i) => assert.equal(cells[i], g.states[`${r}/${col}`], `${r}/${col}`));
  }
});

test('validation cases equal the generator and rounding happens once', () => {
  assert.deepEqual([ex.E1, ex.E2, ex.E3, ex.E4, ex.E5, ex.E6, ex.E7], [4999, 14997, 49990, 2001, 7311, 3, 'Unavailable']);
  for (const n of ['4,999', '14,997', '49,990', '2,001', '7,311']) assert.ok(doc.includes(n), n);
});

test('Signal Lost procedure is dollars only: no BVU, labor-day or Dead Zone economy terms', () => {
  assert.ok(!/BVU|labor day|ration/i.test(doc.replace(/Dead Zone's BVU economy \(D4\/D13\) is a separate system and never applies here/, '')));
});
