import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const v = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/f22h_valuation_verification.py'], { encoding: 'utf8' }));
const doc = readFileSync('Development/Audits/F22H-HELD-VALUATION-VERIFICATION-2026-12-09.md', 'utf8');
const f22h = readFileSync('Mechanics/Crafting-and-Construction/F22H-Construction-Materials-and-Equipment.md', 'utf8');
const f22g = readFileSync('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md', 'utf8');

test('every held unit value and the takeoff recompute, and nothing is approved', () => {
  assert.equal(v.allUnitValuesRecompute, true);
  assert.equal(v.approvedLines, 0);
  assert.equal(v.lines.length, 14);
  // independent re-addition of quantity x held unit value
  const total = v.lines.reduce((s, r) => s + r.quantity * Number(r.unitBVUHeld), 0);
  assert.ok(Math.abs(total - Number(v.totals.takeoffTotal)) < 0.5);
  assert.equal(Number(v.totals.takeoffTotal).toFixed(0), '3300');
  assert.equal(Number(v.totals.withoutWire).toFixed(0), '1800');
  assert.match(f22h, /3300 BVU of materials, or 1800 BVU/);
  assert.match(f22h, /Held, not approved/);
});

test('the unsupported conversions and the floor-versus-takeoff implications are reproduced', () => {
  const w = v.lines.find((r) => r.id === 'MAT-095');
  assert.equal(w.extendedBVU, '1500.00');
  assert.equal(v.totals.wireShareOfTotal, '45.5%');
  assert.equal(v.glassPaneSensitivity['6 sq ft pane (2 ft x 3 ft)'].glassBVU, '50.00');
  assert.equal(v.glassPaneSensitivity['12 sq ft pane (3 ft x 4 ft)'].glassBVU, '25.00');
  assert.equal(80 / 6 * 3.75, 50);
  const rent = (m) => (1525 + m) * (1 / 40 + 0.02);
  assert.equal(rent(0).toFixed(0), '69');
  assert.equal(v.implications.withoutWire.costRentPerYear.slice(0, 5), rent(1800.25).toFixed(2).slice(0, 5));
  assert.equal(v.implications.complete.value, '4825');
  assert.equal(v.implications.complete.shareOfLevel1Earnings, '68.0%');
  assert.ok(v.notInTakeoff.length >= 10);
});

test('the report is noncanonical, changes no rent and F22G still reports the floor', () => {
  assert.match(doc, /noncanonical verification report/);
  assert.match(doc, /No price, quantity or rent has been activated by this report/);
  assert.match(doc, /neither complete nor a floor of materials/);
  assert.match(f22g, /F22H takeoff valuations stay held and are not activated/);
  assert.match(f22g, /\| family house \| 22024 \| 991 \| 1487 \| 1525 \| 69 \| 103 \|/); // rents unchanged
});
