import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const s = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/dz_archetypes.py'], { encoding: 'utf8' }));
const cat = JSON.parse(readFileSync('data/dead-zone/DEAD-ZONE-CATALOGUE.json', 'utf8'));
const res = JSON.parse(readFileSync('Development/Audits/D13-DZ-KIT-ARCHETYPE-RESOLUTION-2026-12-06.json', 'utf8')).archetypes;

test('the nine archetypes are in the definitive catalogue once each, match the verified record, and leave products untouched', () => {
  assert.equal(s.count, 9);
  assert.equal(s.matchesBuild, true);
  assert.deepEqual(s.duplicatesInProducts, []);
  assert.equal(s.duplicateRecords, 0);
  assert.equal(s.products, 631);
  assert.equal(s.localItems, 176);
  assert.deepEqual(cat.referenceArchetypes.map((r) => r.archetype).sort(), Object.keys(res).sort());
});

test('each record keeps identity, valuation, eligibility, stock and authorization apart, with no invented date', () => {
  for (const r of cat.referenceArchetypes) {
    for (const k of ['identity', 'referenceValuation', 'historicalEligibility', 'localStock', 'supplierAssignments', 'acquisitionAuthorization', 'accessCode']) assert.ok(k in r, `${r.archetype} ${k}`);
    assert.equal(r.localStock, null);
    assert.deepEqual(r.supplierAssignments, []);
    assert.equal(r.acquisitionAuthorization.ordinaryMarketplaceAcquisition, false);
    assert.match(r.historicalEligibility.status, /unresolved/);
    assert.equal(r.historicalEligibility.preCollapseExistence.established, true);
    assert.equal(r.historicalEligibility.settlementFoundingYearsAreOnlyALowerBound, true);
    const { preCollapseExistence, ...rest } = r.historicalEligibility;
    assert.doesNotMatch(JSON.stringify(rest), /\b20\d\d\b/, `${r.archetype}: no invented year`);
    assert.match(r.referenceValuation.status, /anchor only; not an equipment substitution/);
    assert.equal(r.referenceValuation.equivalentArchetype, res[r.archetype].equivalent);
    assert.equal(r.referenceValuation.basePoints, res[r.archetype].points);
    assert.ok(r.accessCode.deadZone && r.identity.weight_oz > 0 && r.identity.saleUnit);
  }
});
