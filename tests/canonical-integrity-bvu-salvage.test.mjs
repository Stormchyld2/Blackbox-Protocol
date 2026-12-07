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

test('the check decides extraction, damage and quantity; undamaged components keep their verified condition', () => {
  const ex = Object.fromEntries(run('--examples').map((e) => [e.id, e]));
  assert.equal(ex['S-critical-failure'].exact, '0');
  assert.equal(ex['S-failure'].exact, '3.2500'); // half of the robust wire at Fair; fragile battery destroyed; bolts rounded down to 0
  assert.equal(ex['S-standard'].exact, '10.5500'); // battery loses one step (Good to Fair); no automatic degrade of the others
  assert.equal(ex['S-strong'].exact, '11.5500'); // battery keeps verified Good
  assert.equal(ex['S-exceptional'].exact, ex['S-strong'].exact); // the check never adds contents
  const v = ['S-failure', 'S-standard', 'S-strong'].map((k) => Number(ex[k].exact));
  assert.deepEqual(v, [...v].sort((a, b) => a - b));
  assert.equal(ex['S-keeps-condition'].exact, '20.0000'); // New functioning component from a beyond-repair item, not suppressed
  assert.equal(ex['S-standard'].merchantPaysAtNormal, '8.00');
  for (const t of ['| Failure | fails |', '| Standard success | succeeds |', 'keep their verified condition', 'never sets a condition', 'One dismantling per item', 'never exceeds the whole item\'s own reference BVU at New condition']) assert.ok(doc.includes(t), t);
});

test('exploit bounds: cap at the item at New, dismantle never beats intact, no second dismantling, running total binds', () => {
  const x = run('--exploits');
  assert.equal(x.inflatedComponentsCappedAtItem, '10.00');
  assert.ok(Number(x.dismantleVsIntactCritical.dismantled) <= Number(x.dismantleVsIntactCritical.intact));
  assert.equal(x.secondDismantleRefused, true);
  assert.equal(x.functioningComponentFromWreck, '20.0000');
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
