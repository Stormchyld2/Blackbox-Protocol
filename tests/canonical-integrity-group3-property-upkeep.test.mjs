import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
const py = (code) => JSON.parse(execFileSync('python3', ['-I', '-c', `import sys, json; sys.path.insert(0, "tools/integrity"); import property_economics as E, facility_capacity as FC\n${code}`], { encoding: 'utf8' }));
const rd = (p) => readFileSync(p, 'utf8');
const f22c = rd('Rules/World-Systems/F22C-Property-Maintenance-and-Deterioration.md');
const f22g = rd('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md');
const f22f = rd('Rules/World-Systems/F22F-Facility-Service-Capacity.md');
const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
const cls = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} |`)).split('|').map((x) => x.trim()).at(-2);
const ERAS = ['Core', 'Signal Lost', 'Dead Zone'];

test('restoration is 25% (degraded) or 50% (unusable) of era-adjusted construction hours in every era', () => {
  for (const era of ERAS) {
    const base = py(`print(json.dumps(E.repair("${era}","family house","degraded")))`);
    const total = Number(base.constructionHours);
    const d = py(`print(json.dumps(E.restore_deterioration("${era}","family house","degraded")))`);
    const u = py(`print(json.dumps(E.restore_deterioration("${era}","family house","unusable")))`);
    assert.equal(Number(d.repairHours), Math.round(total * 0.25), era);
    assert.equal(Number(u.repairHours), Math.round(total * 0.5), era);
    assert.equal(d.repairShare, '0.25'); assert.equal(u.repairShare, '0.50');
    assert.equal(d.resultingCondition, 'usable');
  }
});
test('restoration uses the existing ladder, parts and competency; never counts toward R and leaves backlog unchanged', () => {
  const u = py('print(json.dumps(E.restore_deterioration("Dead Zone","family house","unusable",parts=[{"quantity":10,"unitValue":None}])))');
  assert.equal(u.repairHours, '1000');
  assert.equal(u.scale, 7); assert.equal(u.crewMax, 6); assert.equal(u.requiredLevel, 'V');
  assert.deepEqual(u.partsUnvalued, ['part 1']); assert.equal(u.partsValue, null);
  assert.equal(u.countsTowardRoutineHours, false); assert.equal(u.backlogChange, '0');
});
test('both causes: one project at the worse share, never added', () => {
  const both = py('print(json.dumps(E.restore_deterioration("Core","family house","degraded",open_event="unusable")))');
  const unusableOnly = py('print(json.dumps(E.restore_deterioration("Core","family house","unusable")))');
  assert.equal(both.repairHours, unusableOnly.repairHours);
  assert.deepEqual(both.clears, ['deterioration', 'open event damage']);
});
test('unusable property: capacity 0, upkeep continues, exemption lapses, valuation factor 0.20 is not capacity', () => {
  const c = py('print(json.dumps(E.unusable_consequences()))');
  assert.equal(c.functionalCapacityFactor, '0'); assert.equal(c.valuationConditionFactor, '0.20');
  assert.equal(c.householdHomeExemption, 'lapses'); assert.equal(c.upkeepScheduleContinues, true);
  assert.equal(c.existingObligationsEnforceable, true); assert.equal(c.newObligationsUsingFunctions, false);
  assert.equal(c.closureStatus, null); assert.equal(c.occupancyTracker, null);
  const cap = py('print(json.dumps(str(FC.operational(FC.D(10), FC.D(99), FC.D(99), condition="unusable"))))');
  assert.equal(cap, '0');
});
test('canonical text: F22C 4b and 4c, F22G 0.20 for unusable, F22F distinguishes valuation from capacity', () => {
  assert.match(f22c, /## 4b\. Restoration of lost condition \(author decision A1, 2026-12-10\)/);
  assert.match(f22c, /Degraded to usable: \*\*25%\*\*/);
  assert.match(f22c, /Unusable to usable: \*\*50%\*\*, one figure, never 25% plus 50%/);
  assert.match(f22c, /Restoration does not reduce or erase backlog/);
  assert.match(f22c, /\*\*Functional capacity is zero\*\*/);
  assert.match(f22c, /\*\*Existing obligations remain enforceable\.\*\*/);
  assert.match(f22c, /\*\*The normal upkeep schedule continues\.\*\*/);
  assert.match(f22c, /\*\*The household-home exemption lapses only for the days the property is unusable\.\*\*[^\n]*R × unusable days ÷ days in the maintenance year/);
  assert.match(f22c, /clears both; the percentages are never added across the two causes, and labor and materials are never counted twice/);
  const rec = rd('Development/Audits/GROUP3-DECISION-RECORD-2026-12-10.md');
  assert.match(rec, /one restoration project at the \*\*higher\*\* applicable repair percentage/);
  assert.match(rec, /lapses \*\*only for the days the property is unusable\*\*/);
  assert.match(f22c, /no closure status and no occupancy tracker/);
  assert.match(f22g, /\*\*Unusable property \(F22C\) uses the 0\.20 factor\*\*[^\n]*valuation factor only, never functional capacity/);
  assert.match(f22f, /unusable 0 \(F22C 4c\)\. The F22G 0\.20 condition factor for unusable property is a valuation factor, not capacity/);
  assert.match(f22g, /1\.00, 0\.85, 0\.65, 0\.40, 0\.20 \(F18 factors\)/);
});
test('register: RF-30 and RF-31 closed by G3; RF-29, RF-103, RF-104 unchanged', () => {
  assert.equal(cls('RF-30'), 'Closed (G3, 2026-12-10)'); assert.equal(cls('RF-31'), 'Closed (G3, 2026-12-10)');
  assert.match(cls('RF-29'), /^Dependent on human playtest/);
  assert.equal(cls('RF-103'), 'Nonblocking, deferred'); assert.equal(cls('RF-104'), 'Nonblocking, deferred');
});
