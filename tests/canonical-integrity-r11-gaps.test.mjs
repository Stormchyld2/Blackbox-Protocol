import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const g = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/r11_gaps.py'], { encoding: 'utf8' }));
const doc = readFileSync('Development/Audits/R11-CATALOGUE-RECONCILIATION-2026-12-07.md', 'utf8');

test('unknown availability and stock counts are pinned and no EQ archetype is missing a code', () => {
  assert.equal(g.products, 2274);
  assert.equal(g.listings, 2360);
  assert.equal(g.expansionProducts, 1329);
  assert.equal(g.expansionProposedAvailability, 1244);
  assert.equal(g.nullAvailabilityProducts, 0);
  assert.equal(g.nullAvailabilityListings, 0);
  assert.equal(g.nullAvailabilityWithEqArchetype, 0);
  assert.equal(g.nullStockProducts, 1329);
  assert.equal(g.nullStockListings, 1415);
});

test('expansion products carry a proposed availability, none has stock set by this block', () => {
  assert.equal(g.nullAvailabilityExpansionWithStock, 0);
});

test('report quotes the generator figures', () => {
  for (const n of [g.products, g.listings, g.expansionProducts, g.nullStockProducts, g.nullStockListings]) {
    assert.ok(doc.includes(n.toLocaleString('en-US')), String(n));
  }
  assert.ok(doc.includes('do not adopt') && doc.includes('discard'));
});
