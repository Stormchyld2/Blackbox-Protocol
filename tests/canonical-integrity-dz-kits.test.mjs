import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const run = (f) => JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/dz_kits.py', ...(f ? [f] : [])], { encoding: 'utf8' }));
const doc = readFileSync('Development/Audits/D13-DZ-KIT-RESOLUTION-2026-12-06.md', 'utf8');
const res = JSON.parse(readFileSync('Development/Audits/D13-DZ-KIT-ARCHETYPE-RESOLUTION-2026-12-06.json', 'utf8'));

test('coverage: 121 kits, 64 catalogue-only, 57 use the nine omitted archetypes, no unknown items, no duplicates', () => {
  const s = run();
  assert.equal(s.kits, 121);
  assert.equal(s.fullyCataloguePriced, 64);
  assert.equal(s.needProposedArchetype, 57);
  assert.equal(s.unknownItems, 0);
  assert.equal(s.duplicatesInKit, 0);
  assert.equal(s.eraUnavailableListed, 0);
  assert.equal(Object.keys(res.archetypes).length, 9);
});

test('valuation: ranges, kits at the funds are reported not hidden, doc figures equal the generator', () => {
  const s = run();
  assert.equal(s.kitsAtOrAboveFundsTotal, 2);
  assert.deepEqual(s.kitsAtOrAboveFunds, ['Intelligence Gatherer', 'Technology Restoration Specialist']);
  assert.equal(s.maxTotalBVU, '101.00');
  assert.equal(s.kitsAtOrAboveFundsCatalogueOnly, 0);
  for (const k of ['minCatalogueOnlyBVU', 'maxCatalogueOnlyBVU', 'minTotalBVU', 'medianTotalBVU', 'maxTotalBVU']) assert.ok(doc.includes(s[k]), `${k} ${s[k]}`);
  assert.equal(s.minCatalogueOnlyBVU, '32.00'); // the 64 catalogue-priced kits only, matching the K = 4 row of the anchor sensitivity table
  assert.equal(s.maxCatalogueOnlyBVU, '84.50');
  const anchor = readFileSync('Development/Audits/D13-BVU-ANCHOR-PROPOSAL-2026-12-06.md', 'utf8');
  assert.ok(anchor.includes('| 4 | 64 | 32.00 | 84.50 |'));
});

test('each of the nine mappings carries a verification verdict; unsuitable ones were re-anchored with the previous value kept', () => {
  const v = Object.entries(res.archetypes);
  assert.equal(v.length, 9);
  for (const [k, r] of v) { assert.ok(r.verification && r.verification.verdict && r.verification.reasoning.length > 40, k); assert.ok(doc.includes(`| ${k} | ${r.verification.verdict} |`), k); }
  const re = v.filter(([, r]) => r.verification.verdict === 're-anchored').map(([k]) => k).sort();
  assert.deepEqual(re, ['EQ-064', 'EQ-132', 'EQ-133']);
  for (const k of re) assert.ok(res.archetypes[k].previous && res.archetypes[k].previous.equivalent !== res.archetypes[k].equivalent, k);
  assert.match(doc, /not mechanical equipment substitutions/);
  assert.match(doc, /not to be removed automatically/);
});

test('every equivalent is an already-priced Dead Zone archetype, uses its exact points, and the table matches the generator', () => {
  const dz = JSON.parse(readFileSync('data/dead-zone/DEAD-ZONE-CATALOGUE.json', 'utf8'));
  const pts = {};
  for (const p of dz.products) pts[p.archetype] = Math.min(pts[p.archetype] ?? 1e9, p.pricing.basePoints);
  for (const r of run('--nine')) {
    assert.equal(pts[r.equivalent], r.points, r.archetype);
    assert.ok(!(r.archetype in pts), `${r.archetype} must be omitted from the Dead Zone product set`);
    assert.ok(doc.includes(`| ${r.archetype} | ${r.package} | ${r.coreAvailability} | ${r.weightOz} | ${r.equivalent} | ${r.points} | ${r.bvu} | ${r.kitsAffected} |`), r.archetype);
  }
});

test('record is marked proposed and avoids placeholder or dollar prices', () => {
  assert.match(res.status, /PROPOSED/);
  assert.match(doc, /No placeholder prices, no dollar prices and no silent substitution/);
  assert.match(doc, /Kits are free and never deducted/);
  assert.doesNotMatch(doc, /\$\d/);
});
