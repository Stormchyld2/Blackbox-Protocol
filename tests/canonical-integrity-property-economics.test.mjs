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
  assert.match(row('RF-95')[6], /^Closed \(G2, 2026-12-10\)$/);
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

test('RF-100: events resolve into recorded conditions by objective layer criteria, with no event table', () => {
  const d = m.damage;
  assert.equal(d['1 cosmetic damage'].condition, 'usable');
  assert.equal(d['2 usable to degraded'].condition, 'degraded');
  assert.equal(d['3 usable to unusable'].condition, 'unusable');
  assert.equal(d['4 usable to destroyed'].condition, 'destroyed');
  assert.equal(d['5a degraded, more enclosure damage'].condition, 'degraded');
  assert.equal(d['5b degraded, structure damaged'].condition, 'unusable');
  assert.equal(d['6a unusable, further enclosure damage'].condition, 'unusable');
  assert.equal(d['6b unusable, structure lost'].condition, 'destroyed');
  // the same source never fixes the outcome: a fire can leave a building usable, degraded, unusable or destroyed depending on the layers
  const out = (layers, cond) => py(`print(json.dumps(E.apply_event({}, {"damageSource": "fire", "layers": ${JSON.stringify(layers)}, "statedCondition": "${cond}", "evidence": ["inspection"]})["condition"]))`);
  assert.deepEqual([out({ finish: 'damaged' }, 'usable'), out({ services: 'damaged' }, 'degraded'), out({ structure: 'damaged' }, 'unusable'), out({ 'site and foundation': 'lost' }, 'destroyed')], ['usable', 'degraded', 'unusable', 'destroyed']);
  assert.equal(py('print(json.dumps(E.classify({})))'), 'usable');
  // a record that states the wrong condition, no source, or an unknown layer is rejected
  assert.ok(raises('E.apply_event({}, {"damageSource":"fire","layers":{"structure":"lost"},"statedCondition":"degraded","evidence":["x"]})'));
  assert.ok(raises('E.apply_event({}, {"layers":{"structure":"lost"},"statedCondition":"destroyed","evidence":["x"]})'));
  assert.ok(raises('E.apply_event({}, {"damageSource":"fire","layers":{"roof":"lost"},"statedCondition":"destroyed","evidence":["x"]})'));
  // a lost layer stays lost, and an event never improves condition
  assert.equal(py('print(json.dumps(E.apply_event({"open":{"structure":"lost"}}, {"damageSource":"storm","layers":{"structure":"damaged"},"statedCondition":"destroyed","evidence":["x"]})["condition"]))'), 'destroyed');
  assert.equal(py('print(json.dumps(E.worse("degraded","usable")))'), 'degraded');
});

test('RF-100: an event without evidence is unclassified and changes nothing', () => {
  const u = m.damage['7 no evidence'];
  assert.equal(u.status, 'unclassified');
  assert.equal(u.condition, 'usable');
  assert.deepEqual(u.state.open, {});
  assert.equal(u.repairProject, null);
});

test('RF-100: a documented GM ruling is sufficient evidence; an unclassified event waits for it', () => {
  const g = m.damage['7b GM-adjudicated classification'];
  assert.equal(g.status, 'recorded');
  assert.equal(g.condition, 'unusable');
  assert.deepEqual(g.evidence, ['documented GM adjudication']);
  assert.deepEqual(m.damage['7c unclassified until the GM establishes the outcome'], { before: 'unclassified', after: 'degraded' });
  assert.match(f22c, /A documented GM adjudication is sufficient; an inspection or a witnessed outcome may also support the classification/);
  assert.match(f22c, /No engineering expertise and no inspection roll is required for any event/);
  assert.match(f22c, /unclassified\*\*: it changes nothing and no repair project can be opened until the GM establishes the outcome/);
  assert.match(f22c, /## 6b\. Damage event record and classification \(RF-100, approved by the author 2026-12-09/);
  assert.match(f22c, /neither erases deterioration nor touches maintenance backlog/);
});

test('RF-100: repair and reconstruction execute from the recorded condition; backlog and deterioration are untouched', () => {
  const r8 = m.damage['8 destroyed requires reconstruction'];
  assert.equal(r8.repair, 'impossible');
  assert.equal(r8.reconstructionHours, '2000');
  assert.equal(r8.elapsedDays, '31.2');
  assert.equal(r8.scale, 8);
  assert.equal(r8.crewMax, 8);
  assert.match(r8.materials, /no recoverable materials awarded automatically/);
  const s12 = m.damage['12 repair leaves backlog and deterioration'];
  assert.equal(s12.repairBacklogChange, '0');
  assert.equal(s12.countsTowardRoutineHours, false);
  assert.equal(s12.conditionAfterRepair, 'degraded'); // restored only to the deterioration condition
  const open = py('print(json.dumps(E.repair_state({"deterioration":"usable","open":{"enclosure":"damaged"}}, "Core", "family house")[1]))');
  assert.deepEqual(open.open, {});
  assert.equal(py('print(json.dumps(E.repair_state({"deterioration":"usable","open":{"enclosure":"damaged"}}, "Core", "family house")[0]["repairHours"]))'), '205');
  assert.equal(py('print(json.dumps(E.repair_state({"deterioration":"usable","open":{"structure":"damaged"}}, "Core", "family house")[0]["repairHours"]))'), '410');
  assert.equal(py('print(json.dumps(E.repair_state({"deterioration":"usable","open":{"structure":"lost"}}, "Core", "family house")[0]["repair"]))'), 'impossible');
  assert.equal(m.damage['10 repair parts need recorded quantities'].partsValue, null);
  assert.deepEqual(m.damage['10 repair parts need recorded quantities'].partsUnvalued, ['no recorded parts list']);
});

test('RF-100: salvage is never automatic and never a percentage', () => {
  assert.deepEqual(m.damage['9 no automatic salvage'], { recovered: [], automatic: false });
  assert.equal(m.damage['9b salvage only by recorded items'].recovered[0].quantity, 40);
  assert.ok(raises('E.salvage_recovery([{"item":"timber","percent":50,"quantity":1,"condition":"usable"}])'));
  assert.ok(raises('E.salvage_recovery([{"item":"timber","quantity":0,"condition":"usable"}])'));
  assert.ok(raises('E.salvage_recovery([{"item":"timber","quantity":3}])'));
  for (const era of ['Core', 'Signal Lost', 'Dead Zone']) assert.equal(m.repair[era].destroyed.salvageAwarded, false);
});

test('RF-100 text: the procedure is written and the finding is closed with the path tested', () => {
  assert.match(f22c, /## 6b\. Damage event record and classification/);
  assert.match(f22c, /No damage source .* carries a fixed condition-step loss, and no event destroys a building automatically/);
  assert.match(f22c, /no structural hit points, damage dice or engineering simulation/i);
  assert.match(f22c, /A record with insufficient information to classify it is \*\*unclassified\*\*/);
  assert.match(f22c, /No automatic salvage yield exists/);
  assert.match(f22c, /Degraded to usable: \*\*25%\*\*/);
  assert.match(f22c, /Unusable to usable: \*\*50%\*\*/);
  assert.match(f22c, /Repair hours never count toward R and never reduce backlog/);
  assert.match(row('RF-100')[6], /^Closed \(RF-100, 2026-12-09\)$/);
});

test('RF-101: the exemption applies only while a household occupies; the owner funds R pro rata for the unoccupied period', () => {
  assert.deepEqual(['Core', 'Signal Lost', 'Dead Zone'].map((e) => m.vacantUpkeep[e].R), ['82', '140', '200']);
  for (const e of ['Core', 'Signal Lost', 'Dead Zone']) {
    const v = m.vacantUpkeep[e];
    assert.equal(Number(v.ownerFundedHours), Number(v.R)); // a fully vacant year owes the whole requirement
    assert.equal(v.householdAllowanceChargedToAbsentHousehold, false);
    assert.equal(v.newDeteriorationSchedule, false);
    assert.equal(v.fundedBy, 'owner or controlling organization');
    assert.equal(v.appliesSections, 'F22C 2 to 4');
  }
  assert.equal(m.vacantPartYear.ownerFundedHours, (200 * 146 / 365).toFixed(2)); // 80.00, exact pro rata
  assert.equal(Number(py('print(json.dumps(E.vacant_upkeep("Core","family house",0)["ownerFundedHours"]))')), 0); // occupied all year: exemption, nothing owed
  assert.match(f22c, /applies only for the period an eligible single household occupies the residence/);
  assert.match(f22c, /no household allowance is charged to an absent household/);
  assert.match(f22c, /Abandonment and title are unchanged/);
  assert.match(row('RF-101')[6], /^Closed \(RF-101, 2026-12-09\)$/);
});

test('RF-101: occupancy accounting is exact, has no minimum threshold, and handles repeated changes', () => {
  const o = m.occupancy;
  const exact = (R, days) => (R * days / 365).toFixed(2);
  assert.equal(o['13 Core vacant from day 183'].unoccupiedDays, 183);
  assert.equal(o['13 Core vacant from day 183'].ownerFundedHours, exact(82, 183)); // 41.11
  assert.equal(o['14 Signal Lost vacant one day'].unoccupiedDays, 1);
  assert.equal(o['14 Signal Lost vacant one day'].ownerFundedHours, exact(140, 1)); // 0.38: one day still owes something
  assert.ok(Number(o['14 Signal Lost vacant one day'].ownerFundedHours) > 0);
  const re = o['15 Dead Zone reoccupied day 121'];
  assert.equal(re.unoccupiedDays, 120);
  assert.equal(re.requiredHours, exact(200, 120)); // 65.75
  assert.equal(re.completion, '60.8%');
  assert.equal(re.deteriorationStep, false); // 50% to under 100%: shortfall carried, existing F22C 3
  assert.equal(re.backlogAfter, '25.75');
  const many = o['16 several changes'];
  assert.equal(many.unoccupiedDays, 365 - (100 + 70 + 125));
  assert.equal(many.requiredHours, exact(200, 70));
  assert.equal(py('print(json.dumps(E.unoccupied_days([(1,200),(150,365)])))'), 0); // overlapping occupancy counted once
  assert.ok(raises('E.unoccupied_days([(0, 10)])'));
  assert.equal(py('print(json.dumps(E.vacant_assessment("Dead Zone","family house",[],0)["deteriorationStep"]))'), true); // a fully vacant, unmaintained year takes a step (under 50%)
  for (const k of Object.keys(o)) assert.equal(o[k].householdAllowanceChargedToAbsentHousehold, false);
  assert.match(f22c, /no minimum threshold, grace period or rounding to whole hours/);
  assert.match(f22c, /a Signal Lost house empty for one day owes 0\.38 hour/);
});

test('register: counts computed from the rows, RF-58 to RF-60 untouched, RF-96 and RF-97 stay closed', () => {
  const rows = rf.split('\n').filter((l) => /^\| RF-\d{2,3} /.test(l)).map((l) => l.split('|').map((x) => x.trim()));
  assert.equal(rows.length, 106);
  assert.equal(rows.filter((r) => r[6].startsWith('Blocking')).length, 0);
  for (const id of ['RF-58', 'RF-59', 'RF-60']) assert.match(row(id)[6], /^Blocking \(property chapters\)|^Closed \(Block 2|^Closed \(D5/);
  assert.match(row('RF-96')[6], /^Closed \(N-1/);
  assert.match(row('RF-97')[6], /^Closed \(N-2/);
});
