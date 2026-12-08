import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/construction_crew.py'], { encoding: 'utf8' }));
const doc = readFileSync('Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md', 'utf8');
const notes = readFileSync('Development/DESIGN-NOTES.md', 'utf8');

test('mixed-crew valuation is below the all-specialist bound and uses the approved wage scale', () => {
  assert.deepEqual(m.crewShares, { lead: '0.15', skilled: '0.35', labor: '0.50' });
  assert.equal(m.blendedWagePerDay['5'], '6.10');
  assert.equal(m.blendedWagePerDay['1'], '2.50');
  assert.equal(m.familyHouseDeadZone.mixedCrewBVU, '1525');
  assert.equal(m.familyHouseSpecialistUpperBound, '3000');
  for (const f of Object.values(m.facilities)) assert.ok(Number(f.blendedWagePerDay) < 12);
});

test('era mechanization scales hours and scale is read from era-adjusted hours', () => {
  assert.deepEqual(m.eraFactor, { Core: '0.41', 'Signal Lost': '0.70', 'Dead Zone': '1.00' });
  const h = m.facilities['family house'];
  assert.equal(h['Dead Zone'].hours, '2000');
  assert.equal(h['Core'].hours, '820');
  assert.equal(h['Signal Lost'].hours, '1400');
  assert.equal(h['Dead Zone'].scale, 8);
  assert.equal(h['Core'].scale, 7);
  assert.equal(m.facilities['industrial hall']['Dead Zone'].scale, 10);
});

test('infrastructure has its own labor basis and elapsed time keeps curing separate', () => {
  assert.equal(Object.keys(m.infrastructure).length, 8);
  assert.equal(m.infrastructure['hand-dug well, lined'].exampleHoursDeadZone, '400');
  assert.equal(m.infrastructure['post-and-rail fence'].exampleHoursDeadZone, '300');
  assert.equal(m.curingDays.concrete, 28);
  assert.deepEqual(m.site, { easy: '0.90', ordinary: '1.00', difficult: '1.25', severe: '1.50' });
  assert.equal(m.facilities['industrial hall']['Dead Zone'].elapsedDaysAtMaxCrew, '140.5');
  assert.ok(m.separatedQuantities.includes('elapsed time'));
  assert.match(doc, /Five things kept apart/);
  assert.match(doc, /The ladder scale is read from the \*\*era-adjusted\*\* hours\./);
  assert.match(doc, /approved by the author on 2026-12-07 as adjustable defaults/);
});

test('DESIGN-NOTES 7.4 carries the extension pointer and leaves the approved ladder', () => {
  assert.match(notes, /Extension pointer \(2026-12-07, author decision\)/);
  assert.match(notes, /\| 7 \| precision instrument, production line \| 1,200 \| 6 \| V \|/);
  assert.match(notes, /No approved row above is changed\./);
  assert.match(notes, /a clinic is scale 9, 4,500 hours at the Dead Zone base/);
});
