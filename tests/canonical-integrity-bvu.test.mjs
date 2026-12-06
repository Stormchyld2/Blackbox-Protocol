import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const run = (flag) => JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/bvu.py', flag], { encoding: 'utf8' }));
const doc = readFileSync('Development/Audits/D4-DEAD-ZONE-BVU-ECONOMY-2026-12-06.md', 'utf8');

test('BVU worked examples are pinned', () => {
  const r = Object.fromEntries(run('--examples').map((e) => [e.id, e.result]));
  assert.deepEqual(r, { E1: '12.00', E2: '18.00', E3: '24.00', E4: '9.00', E5: '1.75', E6: '0.50', E7: '0.25', E8: '0.00', E9: '0.00' });
});

test('every pinned example appears in the D4 document', () => {
  for (const row of ['| 12 daily rations, Normal | 12 | 12.00 |', '| 12 rations, Critical Shortage | 24 | 24.00 |', '1.828125 | 1.75', '| Halfway 0.375 | 0.375 | 0.50 |', '| Positive 0.05 (worthless) | 0.05 | 0.00 |']) {
    assert.ok(doc.includes(row), row);
  }
});

test('approved multipliers and condition factors are stated in the document', () => {
  for (const s of ['Surplus ×0.75', 'Normal ×1.00', 'Limited Supply ×1.25', 'Shortage ×1.50', 'Critical Shortage ×2.00', 'New 100%, Good 85%, Fair 65%, Poor 40%, Damaged but Repairable 20%']) {
    assert.ok(doc.includes(s), s);
  }
});

test('exploit findings match the arithmetic', () => {
  const x = run('--exploits');
  assert.deepEqual(x.splitting, { individually: '0.00', bundle: '0.50' });
  assert.deepEqual(x.crossMarketMargin, { cost: '7.50', sale: '15.00', marginPercent: '100' });
  assert.ok(x.roundTripZeroLoss.every((w) => Number(w.ref) <= 0.5 && Number(w.paid) <= 0.5));
  assert.ok(x.roundTripZeroLoss.every((w) => Number(w.sellback) <= Number(w.paid)), 'no profit on a same-market round trip');
});

test('D13 supplement: bundles round once and worthless goods have no minimum', () => {
  assert.match(doc, /no minimum/i);
  assert.match(doc, /bundle/i);
  assert.match(doc, /dollar prices (must not|are not)/i);
});

test('document states pending status and assigns no prices', () => {
  assert.match(doc, /Implementation and verification are \*\*pending\*\*/);
  assert.match(doc, /none are assigned/);
  assert.doesNotMatch(doc, /dollar-to-BVU rate|1 BVU = \$/);
});
