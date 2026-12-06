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

test('valuation: ranges, no kit reaches the 100 BVU funds, doc figures equal the generator', () => {
  const s = run();
  assert.equal(s.kitsAtOrAboveFundsTotal, 0);
  assert.ok(Number(s.maxTotalBVU) < 100);
  for (const k of ['minCatalogueOnlyBVU', 'maxCatalogueOnlyBVU', 'minTotalBVU', 'medianTotalBVU', 'maxTotalBVU']) assert.ok(doc.includes(s[k]), `${k} ${s[k]}`);
  assert.equal(s.maxCatalogueOnlyBVU, '84.50'); // matches the D13 anchor sensitivity table at K = 4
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
