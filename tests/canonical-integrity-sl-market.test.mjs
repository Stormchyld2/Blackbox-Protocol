import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const g = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/sl_market.py', '--examples'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F18B-Signal-Lost-Market-Procedure.md', 'utf8');
const f18 = readFileSync('Rules/World-Systems/F18-Economics-and-Trade.md', 'utf8');
const ex = Object.fromEntries(g.examples.map((e) => [e.id, e.result]));

test('five approved state factors, crisis options kept apart, document agrees', () => {
  assert.deepEqual(g.factors, { Surplus: '0.75', Normal: '1.00', Limited: '1.25', Shortage: '1.50', Critical: '2.00' });
  assert.deepEqual(g.crisis, ['3', '10']);
  for (const row of ['| Surplus | ×0.75 |', '| Normal | ×1.00 |', '| Limited | ×1.25 |', '| Shortage | ×1.50 |', '| Critical | ×2.00 |', '| Unavailable | no ordinary purchase |']) assert.ok(doc.includes(row), row);
  assert.ok(doc.includes('not market states'));
  assert.equal(g.crisisRejected, true);
  assert.ok(f18.includes('F18B-Signal-Lost-Market-Procedure.md') && f18.includes('Surplus ×0.75') && f18.includes('Critical ×2.00'));
  for (const s of Object.values(g.states)) assert.ok(s === 'Unavailable' || g.factors[s], s);
  assert.ok(!Object.values(g.states).includes('Crisis'));
});

test('state matrix: sixteen cells, monotone, document table equals the tool, all six outcomes reachable', () => {
  assert.equal(Object.keys(g.states).length, 16);
  assert.equal(g.monotonic, true);
  assert.deepEqual([...new Set(Object.values(g.states))].sort(), ['Critical', 'Limited', 'Normal', 'Shortage', 'Surplus', 'Unavailable']);
  const cols = ['Abundant', 'Adequate', 'Partial', 'None'];
  for (const r of ['Open', 'Strained', 'Disrupted', 'Cut']) {
    const line = doc.split('\n').find((l) => l.startsWith(`| ${r} |`));
    const cells = line.split('|').map((c) => c.trim()).filter(Boolean).slice(1);
    cols.forEach((col, i) => assert.equal(cells[i], g.states[`${r}/${col}`], `${r}/${col}`));
  }
});

test('universal weekly per-item limits of four and one are gone; limits are category specific', () => {
  assert.ok(!/\| Short \| ×3 \| 4 \|/.test(doc) && !/4 units per item/.test(doc));
  for (const c of ['Essential household consumption', 'Medical supplies', 'Fuel and power', 'Durable equipment', 'Vehicles and major assets', 'Institutional and faction allocations']) assert.ok(doc.includes(`| ${c}`), c);
  assert.deepEqual(g.householdDays, { Surplus: null, Normal: null, Limited: 14, Shortage: 7, Critical: 3 });
  assert.ok(doc.includes('never exceeds actual seller stock and never creates it'));
});

test('validation cases equal the generator and rounding happens once', () => {
  assert.deepEqual([ex.E1, ex.E2, ex.E3, ex.E4, ex.E5, ex.E6, ex.E7, ex.E8, ex.E9, ex.E10, ex.E11], [3749, 4999, 6249, 7499, 9998, 1001, 3046, 3, 'Unavailable', 14997, 56]);
  for (const n of ['3,749', '6,249', '7,499', '9,998', '1,001', '3,046', '14,997']) assert.ok(doc.includes(n), n);
});

test('merchant rate is an adjustable 75% baseline with demand, funds and anti-exploit bounds', () => {
  assert.equal(g.merchantBuy, '0.75');
  for (const t of ['adjustable baseline', 'Actual demand', 'Available funds', 'No reflux', 'Anti-resale']) assert.ok(doc.includes(t), t);
});

test('Signal Lost procedure is dollars only: no BVU, labor-day, Dead Zone capacity terms', () => {
  assert.ok(!/BVU|labor day|ration\b/i.test(doc));
  assert.ok(doc.includes('Dead Zone\'s separate economy'));
});
