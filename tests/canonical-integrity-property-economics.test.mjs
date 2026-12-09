import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const py = (code) => JSON.parse(execFileSync('python3', ['-I', '-c', `import sys, json; sys.path.insert(0, "tools/integrity"); import property_economics as E\n${code}`], { encoding: 'utf8' }));
const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/property_economics.py'], { encoding: 'utf8' }));
const rd = (p) => readFileSync(p, 'utf8');
const f22c = rd('Rules/World-Systems/F22C-Property-Maintenance-and-Deterioration.md');
const f22g = rd('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md');
const f18a = rd('Mechanics/Equipment-and-Economy/F18A-Lifestyle-and-Income-Calibration.md');
const notes = rd('Development/DESIGN-NOTES.md');
const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
const row = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} |`)).split('|').map((x) => x.trim());
const raises = (code) => { try { execFileSync('python3', ['-I', '-c', `import sys; sys.path.insert(0, "tools/integrity"); import property_economics as E\n${code}`], { stdio: 'pipe' }); return false; } catch { return true; } };

// the ladder, written independently: scale -> [hours ceiling, crew maximum, level]
const LADDER = { 1: [2, 1, 'none'], 2: [6, 1, 'I'], 3: [16, 2, 'II'], 4: [40, 2, 'III'], 5: [120, 3, 'III'], 6: [400, 4, 'IV'], 7: [1200, 6, 'V'], 8: [3000, 8, 'V'], 9: [8000, 12, 'V'], 10: [20000, 20, 'V'] };
const scaleOf = (h) => Number(Object.keys(LADDER).find((s) => h <= LADDER[s][0]));

test('RF-57: a building without a material list or unit value is a labor-only floor, never zero and never a default ratio', () => {
  const noList = m.buildingValue.noList;
  assert.deepEqual(['Core', 'Signal Lost', 'Dead Zone'].map((e) => noList[e].floor), ['22024', '37602', '1525']);
  for (const e of Object.values(noList)) {
    assert.equal(e.valuation, 'labor-only floor');
    assert.equal(e.replacementValue, null);
    assert.equal(e.materialsValue, null); // unknown is not zero
    assert.notEqual(Number(e.laborValue) * 1.5, Number(e.floor)); // no 50% default added
    assert.ok(e.materialsUnavailable.length > 0);
  }
  const unvalued = m.buildingValue.withUnvaluedLine;
  assert.equal(unvalued.valuation, 'labor-only floor');
  assert.match(unvalued.materialsUnavailable[0], /line 2/);
  assert.equal(m.buildingValue.withApprovedLine.replacementValue, String(1525 + 100 * 2));
  assert.equal(m.buildingValue.withApprovedLine.valuation, 'replacement value');
});

test('RF-57: the written rule scopes 7.4 to items, labels the sensitivity and keeps F22H held', () => {
  assert.match(notes, /prices crafted \*\*items\*\* that have a reference price and is not applied to buildings/);
  assert.match(f22g, /Missing materials are never treated as zero cost, and no default ratio of labor is substituted/);
  assert.match(f22g, /illustration, never a default/);
  assert.match(f22g, /F22H takeoff valuations stay held and are not activated/);
  assert.match(row('RF-57')[6], /^Closed \(RF-57, 2026-12-09\)$/);
  assert.match(row('RF-98')[6], /^Closed \(RF-98, linked to RF-57/);
  const closedLinked = rf.split('\n').filter((l) => /^\| RF-\d{2,3} /.test(l) && l.includes('Closed (RF-98')).length;
  assert.equal(closedLinked, 1); // RF-98 counted once
  assert.match(row('RF-07')[6], /^Nonblocking, deferred$/); // the Core price deficiency stays separate
});

test('RF-99: ordinary Core rent is never a second charge; Signal Lost and Dead Zone have no fixed lifestyle', () => {
  assert.equal(m.coreTenant.remainder, '900.00'); // 3800 - 2600 - 300, the same as with no lease
  assert.equal(m.coreTenantQuotedRent.remainder, '900.00');
  assert.equal(m.coreTenant.ordinaryRentCharged, '0');
  assert.equal(3800 - 2600 - 1200 - 300, -300); // what charging it twice would give
  assert.equal(m.coreExceptional.remainder, '500.00'); // an exceptional obligation not included is charged once
  assert.equal(m.signalLostNoLifestyle.remainder, null);
  assert.equal(m.signalLostNoLifestyle.fixedLifestyle, false);
  assert.equal(m.deadZoneNoLifestyle.fixedLifestyle, false);
  assert.match(f18a, /ordinary housing, rent and utilities are inside the lifestyle/);
  assert.match(f18a, /No housing percentage is defined/);
  assert.match(f18a, /illustrative scheduled debt payment above the lifestyle/);
  assert.match(f22g, /does \*\*not\*\* become an additional lifestyle expense/);
  assert.match(f22g, /no mortgage or property-financing mechanic is added/);
  assert.match(row('RF-99')[6], /^Closed \(RF-99, 2026-12-09\)$/);
  assert.match(row('RF-95')[6], /^Nonblocking, deferred$/);
});

test('RF-100: repair fractions, project placement, parts and the maintenance boundary', () => {
  for (const era of ['Core', 'Signal Lost', 'Dead Zone']) {
    const d = m.repair[era].degraded, u = m.repair[era].unusable, x = m.repair[era].destroyed;
    const H = Number(d.constructionHours);
    assert.equal(Number(d.repairHours), Math.round(H * 0.25));
    assert.equal(Number(u.repairHours), Math.round(H * 0.5));
    for (const r of [d, u]) {
      const s = scaleOf(Number(r.repairHours));
      assert.equal(r.scale, s);
      assert.equal(r.crewMax, LADDER[s][1]);
      assert.equal(r.requiredLevel, LADDER[s][2]);
      assert.ok(Math.abs(Number(r.elapsedDays) - Number(r.repairHours) / (LADDER[s][1] * 8)) <= 0.051);
      assert.equal(r.countsTowardRoutineHours, false);
      assert.equal(r.backlogChange, '0');
      assert.equal(r.salvageAwarded, false);
      assert.equal(r.resultingCondition, 'usable');
    }
    assert.equal(x.repair, 'impossible');
    assert.equal(x.reconstructionHours, String(H));
    assert.equal(x.salvageAwarded, false);
    assert.match(x.materials, /no recoverable materials awarded automatically/);
  }
  assert.deepEqual([m.repair.Core.degraded.elapsedDays, m.repair.Core.unusable.elapsedDays, m.repair['Dead Zone'].degraded.elapsedDays, m.repair['Dead Zone'].unusable.elapsedDays], ['6.4', '8.5', '10.4', '20.8']);
  assert.deepEqual([m.repair.Core.destroyed.elapsedDays, m.repair['Signal Lost'].destroyed.elapsedDays, m.repair['Dead Zone'].destroyed.elapsedDays], ['17.1', '21.9', '31.2']);
  // parts: unvalued parts are reported, never zero, and are not a share of the whole takeoff
  const p = py('print(json.dumps(E.repair("Dead Zone","family house","degraded",parts=[{"quantity":10,"unitValue":None}])))');
  assert.equal(p.partsValue, null);
  assert.deepEqual(p.partsUnvalued, ['part 1']);
  const q = py('print(json.dumps(E.repair("Dead Zone","family house","degraded",parts=[{"quantity":10,"unitValue":3}])))');
  assert.equal(q.partsValue, '30.00');
});

test('RF-100: every damage event must state a condition and can never improve it', () => {
  assert.equal(py('print(json.dumps(E.event_condition("usable","degraded")))'), 'degraded');
  assert.equal(py('print(json.dumps(E.event_condition("usable","unusable")))'), 'unusable');
  assert.equal(py('print(json.dumps(E.event_condition("degraded","unusable")))'), 'unusable'); // further damage to a degraded building
  assert.equal(py('print(json.dumps(E.event_condition("unusable","destroyed")))'), 'destroyed');
  assert.ok(raises('E.event_condition("usable", None)'));
  assert.ok(raises('E.event_condition("usable", "scratched")'));
  assert.ok(raises('E.event_condition("unusable", "degraded")'));
  // degraded then unusable is repaired at the single half figure, never a quarter plus a half
  assert.equal(m.repair.Core.unusable.repairHours, '410');
});

test('RF-100 text: implemented part is written, the event-to-condition decision stays open, the finding stays blocking', () => {
  assert.match(f22c, /## 6a\. Building repair by condition step/);
  assert.match(f22c, /Degraded to usable: \*\*25%\*\*/);
  assert.match(f22c, /Unusable to usable: \*\*50%\*\*/);
  assert.match(f22c, /not\*\* 25% or 50% of the whole building's material takeoff/);
  assert.match(f22c, /Repair hours never count toward R and never reduce backlog/);
  assert.match(f22c, /No recoverable materials are awarded automatically/);
  assert.match(f22c, /no event-to-condition table exists/i);
  assert.match(row('RF-100')[6], /^Blocking \(property chapters\)/);
  assert.match(row('RF-100')[5], /no rule says how a damage event arrives at the condition it states/);
});

test('RF-101: the exemption applies only while a household occupies; the owner funds R pro rata for the unoccupied period', () => {
  assert.deepEqual(['Core', 'Signal Lost', 'Dead Zone'].map((e) => m.vacantUpkeep[e].R), ['82', '140', '200']);
  for (const e of ['Core', 'Signal Lost', 'Dead Zone']) {
    const v = m.vacantUpkeep[e];
    assert.equal(v.ownerFundedHours, v.R); // a fully vacant year owes the whole requirement
    assert.equal(v.householdAllowanceChargedToAbsentHousehold, false);
    assert.equal(v.newDeteriorationSchedule, false);
    assert.equal(v.fundedBy, 'owner or controlling organization');
    assert.equal(v.appliesSections, 'F22C 2 to 4');
  }
  assert.equal(m.vacantPartYear.ownerFundedHours, String(Math.round(200 * 146 / 365))); // 80
  assert.equal(py('print(json.dumps(E.vacant_upkeep("Core","family house",0)["ownerFundedHours"]))'), '0'); // occupied all year: exemption, nothing owed
  assert.match(f22c, /applies only for the period an eligible single household occupies the residence/);
  assert.match(f22c, /no household allowance is charged to an absent household/);
  assert.match(f22c, /Abandonment and title are unchanged/);
  assert.match(row('RF-101')[6], /^Closed \(RF-101, 2026-12-09\)$/);
});

test('register: counts computed from the rows, RF-58 to RF-60 untouched, RF-96 and RF-97 stay closed', () => {
  const rows = rf.split('\n').filter((l) => /^\| RF-\d{2,3} /.test(l)).map((l) => l.split('|').map((x) => x.trim()));
  assert.equal(rows.length, 101);
  assert.equal(rows.filter((r) => r[6].startsWith('Blocking')).length, 13);
  for (const id of ['RF-58', 'RF-59', 'RF-60']) assert.match(row(id)[6], /^Blocking \(property chapters\)/);
  assert.match(row('RF-96')[6], /^Closed \(N-1/);
  assert.match(row('RF-97')[6], /^Closed \(N-2/);
});
