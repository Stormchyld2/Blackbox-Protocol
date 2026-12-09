import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/lease_validation.py'], { encoding: 'utf8' }));
const doc = readFileSync('Development/Audits/F22B-LEASE-VALIDATION-2026-12-07.md', 'utf8');
const f22b = readFileSync('Rules/World-Systems/F22B-Property-Acquisition-and-Operating-Costs.md', 'utf8');

test('lease validation: four examples, constant 20% annual share, upkeep half of lease, no anchors created', () => {
  const e = m.examples;
  assert.deepEqual(Object.keys(e), ['residential', 'commercial', 'agricultural', 'industrial']);
  assert.equal(e.residential.monthlyLeaseNewBVU, '50.00');
  assert.equal(e.commercial.monthlyLeaseNewBVU, '90.00');
  assert.equal(e.agricultural.monthlyLeaseNewBVU, '75.00');
  assert.equal(e.industrial.monthlyLeaseNewBVU, '450.00');
  for (const v of Object.values(e)) { assert.equal(v.annualLeaseShareOfReplacement, '0.200'); assert.equal(v.upkeepShareOfLease, '0.50'); }
  assert.equal(e.residential.tenantShareOfUsableDays, '0.45');
  // RF-86: 50 BVU a month at the level 3 wage 5 is 10 days; a month has 266/12 usable and 266 x 0.6 / 12 productive days
  assert.equal(e.residential.tenantShareOfProductiveDays, (10 / (266 * 0.6 / 12)).toFixed(2));
  assert.equal(e.residential.tenantShareOfProductiveDays, '0.75');
  assert.equal(m.priceAnchorsCreated, 0);
  assert.equal(m.checks.materialsPriced, false);
  assert.equal(m.checks.landPriced, false);
  assert.equal(m.checks.coreAndSignalLostComputable, false);
});

test('the report keeps the formula unapproved and every document number matches the tool', () => {
  assert.match(doc, /its lease formula is NOT approved/);
  assert.match(doc, /F22B lease formula: \*\*not approved, open\*\*/);
  for (const n of ['3,000', '5,400', '4,500', '27,000', '50.00', '90.00', '75.00', '450.00', '41.25', '371.25']) assert.ok(doc.includes(n), n);
  assert.match(f22b, /Status: \*\*Proposed \(P\), not canonical\.\*\*/);
  assert.match(doc, /Core and Signal Lost cannot be validated/);
  assert.match(doc, /options for the author \(none chosen\)/i);
});
