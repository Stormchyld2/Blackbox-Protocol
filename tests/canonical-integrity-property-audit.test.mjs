import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const run = () => JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/property_audit.py'], { encoding: 'utf8' }));
const report = readFileSync('Development/Audits/PROPERTY-AUDIT-2026-12-07.md', 'utf8');

test('property audit evidence: ladder cap, upkeep consequence and missing building materials', () => {
  const a = run();
  assert.equal(a.constructionLadderMaxHours, 1200);
  assert.equal(a.upkeep['7'].upkeepHoursPerMonth, '120.00');
  assert.equal(a.upkeep['7'].upkeepPerYearVsBuild, '1.20');
  assert.equal(a.upkeep['7'].upkeepShareOfLease, '0.92');
  for (const [term, n] of Object.entries(a.buildingMaterialProductHits)) {
    if (['lumber', 'plywood', 'nail', 'concrete', 'shingle', 'insulation'].includes(term)) assert.equal(n, 0, term);
  }
  assert.equal(a.f22FileExists, true);
  assert.equal(a.f22bUsesUndefinedFacilityHours, false); // resolved: F22B now points to F22D hours
});

test('property audit report states findings P1-P11 and introduces no anchor or resolution', () => {
  for (let i = 1; i <= 11; i += 1) assert.match(report, new RegExp(`\\| P${i} \\|`));
  assert.match(report, /No rule text is changed, no economic anchor is introduced/);
  assert.match(report, /does not resolve|not resolved here/);
  assert.match(report, /Not declared complete/);
});
