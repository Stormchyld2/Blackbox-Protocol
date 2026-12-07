import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const run = (...a) => JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/dz_history.py', ...a], { encoding: 'utf8' }));
const rule = readFileSync('Rules/World-Systems/F17B-Dead-Zone-Campaign-Date-Applicability.md', 'utf8');
const gaps = readFileSync('Development/Audits/DZ-CHRONOLOGY-GAPS-2026-12-07.md', 'utf8');
const s = run();

test('all 78 settlement founding years are established, labelled consistently, and none is after the 2051 baseline', () => {
  assert.equal(s.settlementsWithEstablishedDate, 78);
  assert.equal(s.settlements, 78);
  assert.deepEqual(s.eraLabelMismatches, []);
  assert.equal(s.foundedAfterBaseline, 0);
  assert.equal(s.foundedBeforeEra + s.foundedInEra, 78);
  assert.deepEqual(s.foundedByYear, { 2046: 21, 2047: 18, 2048: 12, 2049: 9, 2050: 7, 2051: 4 });
});

test('exact historical boundaries: a settlement is absent the year before its founding year and present in it', () => {
  assert.deepEqual(s.boundaryViolations, []);
  const by = Object.fromEntries(s.byCampaignYear.map((y) => [y.year, y]));
  assert.deepEqual([2046, 2047, 2048, 2049, 2050, 2051].map((y) => by[y].settlementsExisting), [28, 46, 58, 67, 74, 78]);
  assert.deepEqual([2046, 2047, 2048, 2049, 2050, 2051].map((y) => by[y].branchesEligible), [113, 181, 221, 250, 271, 283]);
  assert.equal(by[2051].branchesEligible, 283);
  assert.equal(by[2051].branchesIneligible, 0);
  assert.ok(by[2046].branchesEligible < by[2051].branchesEligible);
  for (let y = 2046; y < 2051; y++) assert.ok(by[y + 1].branchesEligible >= by[y].branchesEligible, `monotone ${y}`);
  for (const y of [2046, 2047, 2048, 2049, 2050, 2051]) assert.equal(by[y].branchesEligible + by[y].branchesIneligible, 283);
});

test('no date is invented: gaps are counted and registered, and the rule keeps owned equipment', () => {
  assert.deepEqual(s.chronologyGaps, { chainFoundingDates: 15, localItemProductionStart: 176, productClassTransitionDates: 3, archetypeEligibilityDates: 9 });
  assert.match(gaps, /No date was invented/);
  assert.ok(gaps.includes('| Supplier chain founding dates | 15 |') && gaps.includes('| Local item production start | 176 |'));
  assert.match(rule, /never makes every product, manufacturer, supplier or settlement retroactively available/);
  assert.match(rule, /Historical restrictions govern \*\*acquisition and provenance\*\*, never confiscation/);
  assert.match(rule, /Actual local inventory and access/);
});

test('nine omitted archetypes: unresolved eligibility blocks ordinary acquisition in every year, ownership continues, no supplier or stock', () => {
  const a = s.archetypes;
  assert.equal(a.count, 9);
  for (const y of ['2046', '2047', '2048', '2049', '2050', '2051']) {
    assert.deepEqual(a.ordinaryMarketplaceByYear[y], [], `ordinary acquisition ${y}`);
    assert.equal(a.ownedKeptByYear[y], true, `ownership ${y}`);
  }
  assert.deepEqual(a.inAnySupplierInventory, []);
  assert.deepEqual(a.withStockOrSupplier, []);
  assert.equal(s.branches, 283); // supplier boundaries unchanged by the archetypes
  assert.match(rule, /unresolved eligibility \*\*never permits ordinary marketplace acquisition\*\*/);
  assert.match(rule, /lower bound for that settlement's operations, not proof that a product was available from that date/);
  assert.ok(gaps.includes('| Archetype post-collapse availability and manufacture dates | 9 |'));
});
