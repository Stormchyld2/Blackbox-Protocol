import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const full = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/dz_local_candidates.py', '--full'], { encoding: 'utf8' }));
const out = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/dz_local_candidates.py'], { encoding: 'utf8' }));
const committed = JSON.parse(readFileSync('World/Equipment-and-Commerce/DZ-LOCAL-CANDIDATE-ASSESSMENT.proposed.json', 'utf8'));
const doc = readFileSync('Rules/World-Systems/F17C-Dead-Zone-Local-Candidates.md', 'utf8');
const cat = readFileSync('data/dead-zone/DEAD-ZONE-CATALOGUE.json', 'utf8');
const ch = readFileSync('data/dead-zone/commerce-channels.proposed.json', 'utf8');

test('the 173 candidates stay a distinct class with no R11 defaults and the placeholder is replaced', () => {
  assert.equal(out.placeholderItems, 173);
  assert.deepEqual(out.candidateClasses, { local_production_candidate: 114, salvage_or_repair: 28, seasonal_local_candidate: 9, specialist_gm_review: 4, specified_lot_gm_review: 18 });
  assert.equal(out.r11DefaultsApplied, false);
  assert.equal(cat.includes('remain GM-established'), false);
  assert.equal(ch.includes('remain GM-established'), false);
  assert.equal(cat.split('documented assessment and activation procedure (F17C)').length - 1, 173);
  assert.equal(ch.split('documented assessment and activation procedure (F17C)').length - 1, 173);
  assert.match(doc, /Core and Signal Lost R11 availability defaults are \*\*not\*\* applied/);
});

test('classification is separate from availability and historical eligibility stays unresolved', () => {
  assert.equal(committed.items.length, 173);
  for (const i of committed.items) {
    assert.equal(i.defaultAvailability, 'unassessed');
    assert.match(i.historicalEligibility, /^unresolved/);
  }
  assert.equal(out.factors.length, 7);
  assert.deepEqual(out.states, ['active candidate', 'latent', 'not shown', 'unresolved', 'excluded']);
  assert.deepEqual(out.unresolvedBasisItems, ['Repair materials', 'Wash basins']);
  assert.match(doc, /Activation never creates stock, price or date/);
});

test('the reference run is reproducible, excludes unfounded settlements and the file equals fresh output', () => {
  assert.equal(out.settlements, 78);
  assert.equal(out.settlementsWithFoundingYear, 78);
  assert.equal(out.statesBySettlementItemPairs['2046'].excluded, 8650);
  assert.equal(out.statesBySettlementItemPairs['2051'].excluded, undefined);
  assert.equal(out.statesBySettlementItemPairs['2051']['active candidate'], 2636);
  assert.deepEqual(committed, full);
  assert.match(doc, /The GM cannot mark an item Active with no evidence/);
  assert.match(doc, /within canon/);
});
