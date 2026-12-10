import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const py = (f) => JSON.parse(execFileSync('python3', ['-I', `tools/integrity/${f}`], { encoding: 'utf8' }));
const c = py('construction_crew.py');
const pv = py('property_valuation.py');
const rd = (p) => readFileSync(p, 'utf8');
const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
const f22g = rd('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md');
const f22c = rd('Rules/World-Systems/F22C-Property-Maintenance-and-Deterioration.md');
const f22b = rd('Rules/World-Systems/F22B-Property-Acquisition-and-Operating-Costs.md');
const f22d = rd('Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md');
const notes = rd('Development/DESIGN-NOTES.md');

// the approved and proposed ladder, written independently of the tool: scale -> [hours ceiling, crew maximum]
const LADDER = { 1: [2, 1], 2: [6, 1], 3: [16, 2], 4: [40, 2], 5: [120, 3], 6: [400, 4], 7: [1200, 6], 8: [3000, 8], 9: [8000, 12], 10: [20000, 20] };
const scaleFor = (h) => Number(Object.keys(LADDER).find((s) => h <= LADDER[s][0]) ?? 10);
const CURE = { 'timber frame': 0, 'masonry or mortar': 7, earthen: 14, concrete: 28 };
const row = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} |`)).split('|').map((x) => x.trim());

test('N-1: every elapsed figure uses the crew maximum of the scale read from the era-adjusted hours', () => {
  let n = 0;
  for (const [name, fac] of Object.entries(c.facilities)) {
    for (const era of ['Core', 'Signal Lost', 'Dead Zone']) {
      const e = fac[era];
      const h = Number(e.hours);
      const s = scaleFor(h);
      assert.equal(e.scale, s, `${name} ${era} scale`);
      assert.equal(e.crewMaxAtScale, LADDER[s][1], `${name} ${era} crew`);
      const expect = h / (LADDER[s][1] * 8) + CURE[fac.curing];
      assert.ok(Math.abs(Number(e.elapsedDaysAtMaxCrew) - expect) <= 0.051, `${name} ${era} days`); // the tool rounds halves to even
      n += 1;
    }
  }
  assert.equal(n, 42);
});

test('N-1: the Core family house, a hut and a large structure are recalculated; the era scale changes the crew', () => {
  const h = c.facilities['family house'];
  assert.equal(h.Core.hours, '820');
  assert.equal(h.Core.scale, 7);
  assert.equal(h.Core.crewMaxAtScale, 6);
  assert.equal(h.Core.elapsedDaysAtMaxCrew, '17.1'); // 820 / 48; it was 12.8 at the base-scale crew of 8
  assert.equal(h['Dead Zone'].crewMaxAtScale, 8);
  assert.equal(h['Dead Zone'].elapsedDaysAtMaxCrew, '31.2');
  assert.notEqual(h.Core.crewMaxAtScale, h['Dead Zone'].crewMaxAtScale);
  const hut = c.facilities['shelter hut'];
  assert.equal(hut.Core.elapsedDaysAtMaxCrew, '3.8'); // 92 h at crew 3, not 2.9 at crew 4
  assert.equal(hut['Dead Zone'].elapsedDaysAtMaxCrew, '7.0');
  const hall = c.facilities['industrial hall'];
  assert.equal(hall.Core.crewMaxAtScale, LADDER[hall.Core.scale][1]);
  assert.equal(hall.Core.elapsedDaysAtMaxCrew, '104.9');
  const fixes = c.n1Corrections;
  assert.equal(fixes.length, 17);
  assert.ok(fixes.every((x) => x.era !== 'Dead Zone'));
  const fh = fixes.find((x) => x.facility === 'family house' && x.era === 'Core');
  assert.equal(fh.previousElapsedDays, '12.8');
  assert.equal(fh.elapsedDays, '17.1');
});

test('N-1: curing is part of elapsed time and never of labor hours', () => {
  assert.deepEqual(c.curingDays, CURE);
  for (const [name, fac] of Object.entries(c.facilities)) {
    for (const era of ['Core', 'Signal Lost', 'Dead Zone']) {
      const e = fac[era];
      const work = Number(e.hours) / (e.crewMaxAtScale * 8);
      assert.ok(Number(e.elapsedDaysAtMaxCrew) - work >= CURE[fac.curing] - 0.06, `${name} ${era}`);
    }
  }
  assert.match(f22d, /### 6\.3b N-1/);
  assert.match(f22d, /The crew maximum is that scale's own/);
});

test('N-2: a qualifying residence carries no upkeep term and is not charged twice; every other facility keeps it', () => {
  for (const era of ['Core', 'Dead Zone']) assert.equal(pv.examples.residential[era].annualUpkeepF22C, '0');
  for (const k of ['commercial', 'agricultural', 'industrial', 'workshop']) {
    const ex = pv.examples[k] ?? pv.examples['small workshop'];
    assert.ok(Number(ex['Dead Zone'].annualUpkeepF22C) > 0, k);
  }
  const dz = pv.examples.residential['Dead Zone'];
  assert.equal(dz.costRentPerYear, '69');
  assert.equal(Math.round(Number(dz.replacementLaborOnly) * (1 / 40 + 0.02) * 100) / 100, 68.63); // value x (depreciation + owner return)
  assert.equal(pv.examples.residential.Core.costRentPerYear, '991');
  assert.equal(pv.ownerReturn, '0.02');
});

test('N-2: the pre-N-2 figures are reproducible only through the audit flag and the cause is recorded', () => {
  const out = execFileSync('python3', ['-I', '-c', [
    'import sys; sys.path.insert(0,"tools/integrity")', 'import property_valuation as P',
    'print(P.rent("Dead Zone","family house",charge_residence_upkeep=True)["costRentPerYear"], P.rent("Core","family house",charge_residence_upkeep=True)["costRentPerYear"])'].join('\n')], { encoding: 'utf8' }).trim();
  assert.equal(out, '221 3193');
  assert.match(f22g, /## 12\. N-2: residential upkeep and the household maintenance allowance/);
  assert.match(f22g, /68\.63 \+ 152 = 220\.6, reported 221; now 1525 × 0\.045 = 68\.625, reported 69/);
});

test('N-2: the household maintenance exemption stays in F22B, F22C and DESIGN-NOTES, and F22G agrees with it', () => {
  assert.match(f22c, /needs no separate F22C ledger \*\*while an eligible single household occupies it as its home\*\*/);
  assert.match(f22c, /Its routine upkeep is met by the household maintenance allowance already used in F20A \(60 worker-days/);
  assert.match(f22b, /small properties and residences: none beyond access and condition/);
  assert.match(notes, /household maintenance/i);
  assert.match(f22g, /zero\*\* for a qualifying single-household residence|upkeep term is now \*\*zero\*\*/);
  assert.match(f22g, /carries no separate upkeep term \(section 12\)/);
  assert.match(f22g, /owner \(lessor\)\*\* is responsible for routine maintenance by default/);
  assert.match(f22g, /Depreciation stays separate/);
  assert.match(f22c, /owner or lessor is responsible for its routine maintenance unless the lease records that the tenant supplies the maintenance labor/);
  assert.match(f22c, /never added to the rent/);
  assert.doesNotMatch(f22g, /Upkeep:\*\* F22C, 10% of construction labor hours a year, labor only\.\n/);
});

test('N-2: the material-cost basis of the rent is unchanged by the upkeep correction', () => {
  assert.equal(pv.examples.residential['Dead Zone'].replacementLaborOnly, '1525');
  const m = py('rent_reference_review.py').materials;
  assert.deepEqual([m.labor, m.sensitivityShare, m.f22hMaterialsWithoutWiring, m.f22hMaterialsTotal], ['1525', '0.5', '1800', '3300']);
  assert.deepEqual([m.laborOnlyCostRent, m.sensitivity50.costRent, m.f22hWithoutWiring.costRent, m.f22hTotal.costRent], ['69', '103', '150', '217']);
});

test('register: N-1 to N-6 are registered individually, N-1 and N-2 closed, the rest keep their classes', () => {
  assert.match(row('RF-96')[6], /^Closed \(N-1, 2026-12-09\)$/);
  assert.match(row('RF-97')[6], /^Closed \(N-2, 2026-12-09\)$/);
  assert.match(row('RF-98')[6], /^Closed \(RF-98, linked to RF-57/); // closed with RF-57 by #151, never counted separately
  assert.match(row('RF-99')[6], /^Closed \(RF-99/); // Option B, #151
  assert.match(row('RF-100')[6], /^Closed \(RF-100/); // closed by #152 once the event-to-condition path was executable and tested
  assert.match(row('RF-101')[6], /^Closed \(RF-101/); // boundary stated and tested, #151
  for (const [id, re] of [['RF-96', /N-1/], ['RF-97', /N-2/], ['RF-98', /N-3/], ['RF-99', /N-4/], ['RF-100', /N-5/], ['RF-101', /N-6/]]) assert.match(row(id)[2], re);
  // findings that were not in scope keep their status
  for (const id of ['RF-58', 'RF-59', 'RF-60']) assert.match(row(id)[6], /^Blocking \(property chapters\)|^Closed \(Block 2|^Closed \(D5/);
  assert.equal(row('RF-95')[6], 'Closed (G2, 2026-12-10)');
  const blocking = rf.split('\n').filter((l) => /^\| RF-\d{2,3} /.test(l) && l.split('|').map((x) => x.trim())[6].startsWith('Blocking')).length;
  assert.equal(blocking, 0); // 12 after #152 closed RF-100; before that 13: 13 after #151: RF-57 and RF-99 closed, RF-98 closed with RF-57, RF-100 still blocking
});

test('register: RF-59 and RF-60 carry the recomputed baseline and are not closed', () => {
  assert.match(row('RF-59')[5], /21\.6% of level 1 earnings of 319\.2 BVU/);
  assert.match(row('RF-59')[5], /the finding is not resolved/); // history kept; closed later by Block 2
  assert.match(row('RF-60')[5], /174\.1% of earnings/);
  assert.match(row('RF-60')[5], /631\.5%/);
  assert.match(row('RF-60')[5], /the finding is not resolved/);
});
