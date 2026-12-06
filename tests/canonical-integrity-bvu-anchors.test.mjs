import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const run = (f) => execFileSync('python3', ['-I', 'tools/integrity/bvu_anchors.py', f], { encoding: 'utf8' });
const doc = readFileSync('Development/Audits/D13-BVU-ANCHOR-PROPOSAL-2026-12-06.md', 'utf8');

test('the anchor table in the proposal is exactly the generator output (31 anchors)', () => {
  const md = run('--md').trim();
  assert.ok(doc.includes(md));
  assert.equal(md.split('\n').length - 2, 31);
});

test('anchor values are consistent: points / 4 to the quarter BVU, ration-class staples at 1 BVU', () => {
  const rows = JSON.parse(run(''));
  for (const r of rows) {
    const q = Math.round((r.points / 4) / 0.25 + 1e-9) * 0.25;
    assert.equal(Number(r.bvu), q, r.item);
  }
  const by = Object.fromEntries(rows.map((r) => [r.item, Number(r.bvu)]));
  assert.equal(by['Hard bread'], 1);
  assert.equal(by['Cornmeal'], 1);
});

test('sensitivity table matches the arithmetic', () => {
  const s = JSON.parse(run('--sensitivity'));
  for (const r of s) {
    const line = `| ${r.K} | ${r.kitsPriced} | ${r.cheapestKitBVU} | ${r.costliestKitBVU} | ${r.handgunBVU} | ${r.rationStapleBVU} |`;
    assert.ok(doc.includes(line), line);
  }
  assert.ok(Number(s.find((r) => r.K === 4).costliestKitBVU) < 100);
  assert.ok(Number(s.find((r) => r.K === 3).costliestKitBVU) > 100);
});

test('arbitrage bound is stated and matches', () => {
  const a = JSON.parse(run('--arbitrage'));
  assert.equal(a.maxGainPerMerchantWeekBVU, '20.00');
  assert.ok(doc.includes('20.00 BVU per week'));
});

test('proposal is marked proposed and avoids a dollar basis', () => {
  assert.match(doc, /K = 4 is approved as the baseline reference scale/);
  assert.match(doc, /weight-based salvage rule is \*\*rejected\*\*/);
  assert.match(doc, /consumes the entire allowance/);
  assert.match(doc, /Scope: Dead Zone only/);
  assert.match(doc, /Dollar prices are not used/);
  assert.doesNotMatch(doc, /\$\d/);
});
