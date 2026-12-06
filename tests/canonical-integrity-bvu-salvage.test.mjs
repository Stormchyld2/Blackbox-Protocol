import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const run = (f) => JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/bvu_salvage.py', f], { encoding: 'utf8' }));
const doc = readFileSync('Development/Audits/D13-BVU-ANCHOR-PROPOSAL-2026-12-06.md', 'utf8');
const f18 = readFileSync('Rules/World-Systems/F18-Economics-and-Trade.md', 'utf8');
const py = readFileSync('tools/integrity/bvu_salvage.py', 'utf8');

test('no weight-based salvage anywhere: no per-pound scrap value, unidentified scrap is 0.00', () => {
  assert.doesNotMatch(py, /weight_oz|per_lb|\bper pound\b|\blb\b/);
  assert.match(doc, /Salvage never converts weight into value/);
  assert.doesNotMatch(doc, /times the lowest materials rate/);
  const ex = Object.fromEntries(run('--examples').map((e) => [e.id, e]));
  assert.equal(ex['S-unident'].merchantPaysAtNormal, '0.00');
  assert.equal(ex['S-mixed'].exact, '0');
  assert.equal(ex['S-hazard-unsafe'].exact, '0');
});

test('degree of the dismantling check scales recovery with existing D4 grades only', () => {
  const ex = Object.fromEntries(run('--examples').map((e) => [e.id, e]));
  assert.equal(ex['S-critical-failure'].exact, '0');
  const v = ['S-failure', 'S-standard', 'S-strong', 'S-exceptional'].map((k) => Number(ex[k].exact));
  assert.deepEqual(v, [...v].sort((a, b) => a - b));
  assert.ok(v[0] > 0);
  assert.equal(ex['S-standard'].exact, '6.8000'); // (10*1 + 2*1 + 5*1) x 0.40
  assert.equal(ex['S-standard'].merchantPaysAtNormal, '5.00');
});

test('exploit bounds: cap at the item, dismantle never beats intact, repeats never increase, running total binds', () => {
  const x = run('--exploits');
  assert.equal(x.inflatedComponentsCappedAtItem, '8.5000');
  assert.ok(Number(x.dismantleVsIntactCritical.dismantled) <= Number(x.dismantleVsIntactCritical.intact));
  assert.equal(x.repeatedProcessingNeverIncreases, true);
  assert.equal(x.splitSalesCappedByRunningTotal, '40.00');
  assert.equal(x.oneBigSaleCapped, '40.00');
  assert.equal(x.afterCapacityNoFurtherPurchase, '0.00');
  assert.equal(x.afterRefresh, '5.00');
});

test('capacity defaults, administration and DZ-only scope are recorded', () => {
  for (const t of ['**Independent operator 40; specialist 80; chain branch 120.**', 'weekly purchasing expenditure capacity', 'Capacity belongs to the proprietor', 'One running total per active merchant', 'Scope: Dead Zone only', 'Signal Lost keeps its era-specific dollar economy']) assert.ok(doc.includes(t), t);
});

test('F18 states the approved unspent-BVU accounting representation and keeps Signal Lost in dollars', () => {
  assert.match(f18, /Unspent BVU \(creator-approved accounting representation, 2026-12-06\)/);
  assert.match(f18, /not a physical currency/);
  const sl = f18.slice(f18.indexOf('Signal Lost:'), f18.indexOf('Dead Zone: **100 BVU**'));
  assert.match(sl, /\$1,500/);
  assert.doesNotMatch(sl, /BVU/);
});
