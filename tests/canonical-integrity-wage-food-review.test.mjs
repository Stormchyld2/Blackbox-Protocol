import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const d = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/wage_food_review.py'], { encoding: 'utf8' }));
const intent = readFileSync('Rules/World-Systems/F20B-Dead-Zone-Subsistence-Economy-Intent.md', 'utf8');
const prop = readFileSync('Rules/World-Systems/F20C-Dead-Zone-Supplemental-Subsistence-Proposals.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const f22g = readFileSync('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md', 'utf8');
const f23a = readFileSync('Rules/World-Systems/F23A-Followers-Allies-and-Hirelings.md', 'utf8');

// independent arithmetic: wage 2 BVU, at most 266 x 0.60 = 159.6 paid days (RF-86: paid days share the 266-day budget with household work), 365 eating days, grain 4/3 BVU a ration
const DAYS = 266 * 0.6, earn = Math.round(2 * DAYS * 100) / 100, grain = 4 / 3;

test('reproduced affordability results follow from independent arithmetic', () => {
  const r = d.reproduced;
  assert.equal(Number(r.onePerson.earnings), earn);
  assert.equal(Math.round(365 * grain * 100) / 100, Number(r.onePerson.grain));
  assert.equal(r.onePerson.share, (Math.round(365 * grain / earn * 1000) / 10).toFixed(1));
  assert.equal(r.onePerson.share, '152.5');
  assert.equal(Math.round(4 * 365 * grain * 100) / 100, Number(r.fourPersons.grain));
  assert.equal(r.fourPersons.multipleOfLevel1Earnings, (4 * 365 * grain / earn).toFixed(2));
  assert.equal(r.fourPersons.multipleOfLevel1Earnings, '6.10');
  assert.equal(r.farmReturnOverAnnualLevel1Wage, '14.5');
  assert.equal(r.tenantAfterShare, '10.9');
  assert.equal(r.shareIndependent, true);
  for (const [l, w] of Object.entries({ 1: 2, 2: 3, 3: 5, 4: 8, 5: 12 })) assert.equal(r.levelsHouseholdOfFour[l], (w * DAYS / (4 * 365 * grain) * 100).toFixed(1), `level ${l}`);
  assert.equal(r.levelsHouseholdOfFour['1'], '16.4');
  assert.equal(r.levelsHouseholdOfFour['4'], '65.6');
  assert.equal(r.wageNeededAtAnchorForFour, (4 * 365 / DAYS).toFixed(2));
  assert.equal(r.wageNeededAtAnchorForFour, '9.15');
  assert.equal(r.wageNeededPerWorkingDayForFour, '12.20');
  assert.equal(r.units.usablePaidDays, '159.6');
  assert.equal(r.units.bvuPerRationAnchor, '1');
});

test('the DR-11 housing example is a five-person house against one person grain', () => {
  const h = d.reproduced.housingExample;
  assert.equal(h.personsHoused, '5');
  assert.equal(h.grainPersons, 1);
  assert.equal(h.householdBasisMatches, false);
  assert.equal(h.combinedShareLevel1, ((69 + 365 * grain) / earn * 100).toFixed(1));
  assert.equal(h.combinedShareLevel1, '174.1');
  assert.equal(h.likeForLikeFiveShareLevel1, '783.9');
  assert.equal(h.likeForLikeFivePersonGrain, '2433.33');
  assert.match(intent, /five-person\*\* family house/);
});

test('five scenarios are evaluated and the executable verdicts are stated', () => {
  const names = Object.keys(d.scenarios);
  assert.equal(names.length, 5);
  assert.match(d.scenarios[names[1]].result, /6\.10 times/);
  assert.match(d.scenarios[names[2]].result, /short 146/);
  assert.match(d.scenarios[names[3]].result, /spare 224 days at level 1 earns 448 BVU/);
  assert.match(d.scenarios[names[4]].result, /unmet 409/);
  for (const n of names) assert.ok(d.scenarios[n].gaps.length > 0);
  assert.equal(d.scenarios[names[4]].executable, 'yes');
});

test('B1 and B2 worked examples use existing data and add no rule', () => {
  assert.equal(d.b1.level1WorkerYear.totalPayAtAnchor, String(Math.round(earn + DAYS))); // 319.2 cash plus 159.6 rations at 1 BVU
  assert.equal(d.b1.level1WorkerYear.totalPayAtAnchor, '479');
  assert.equal(d.b1.householdOfFourOneLevel1Earner.coverageWithAddedBenefit, (((earn / grain) + DAYS) / 1460 * 100).toFixed(1));
  assert.equal(d.b1.householdOfFourOneLevel1Earner.coverageWithAddedBenefit, '27.3');
  assert.equal(d.b1.includedInsteadOfAdded.cash, String(Math.round(earn - DAYS)));
  assert.equal(d.b1.crewCost.addedPercent, '16.4');
  assert.equal(d.b1.crewCost.perCrewDayPercentByLevel['1'], '40.0');
  assert.equal(d.b2.landlessHouseholdOfFourOneLevel1Earner.cultivatedAcresNeededToClose, '2.12');
  assert.equal(d.b2.tenant.tenantShortOnSameAcres, '146');
  assert.equal(d.b2.tenant.tenantAcresWithMargin, '4.15');
  assert.match(d.unchanged, /introduce no executable rule/);
  assert.match(f23a, /Hirelings also need \*\*provisions\*\* \(one food and one water ration unit per day/);
});

test('F20B records the intent as setting, not proof of balance, and keeps values and blockers', () => {
  assert.match(intent, /Status: \*\*Approved setting and design intent \(2026-12-09, DR-26 Option A\); no value changed\.\*\*/);
  assert.match(intent, /not\*\* proof that those values are balanced/);
  assert.match(intent, /no rule guarantees a landless character access to land/);
  assert.match(intent, /Wage employment \*\*alone\*\* is not assumed to support an entire household/);
  assert.match(intent, /\*\*RF-70 is closed as an accepted design decision \(2026-12-09, Option A\)\*\*/);
  assert.match(intent, /\*\*Wage-only household subsistence remains unresolved\.\*\*/);
  assert.match(f22g, /\| 1 \| 101\.38 \| 2 \| 110\.60 \| 2\.50 \|/);
});

test('F20C is Proposed, unauthorized and lists the required questions', () => {
  assert.match(prop, /^# F20C[^\n]*\n\nStatus: \*\*Proposed \(P\), not canonical; not authorized for implementation/);
  assert.match(prop, /introduce no executable rule, no rate, no wage change and no ration entitlement/);
  for (const h of ['Included or added', 'Valuation', 'Employers', 'Construction crews', 'Landless workers', 'Mandatory, optional or occupation-dependent',
    'Household labor', 'Land and equipment access', 'Production inputs and rates', 'Seasons', 'Storage and shortage', 'Households without farmland']) assert.ok(prop.includes(`**${h}`), h);
  assert.match(prop, /ASSUMPTION/);
  assert.match(prop, /a landless household of four needs about \*\*2\.12 cultivated acres\*\*/);
  assert.match(prop, /about 4\.15 acres \(RF-75\)/);
});

test('DR-26 and RF-75 to RF-78 are recorded; RF-70 is closed (Option A)', () => {
  assert.match(reg, /DR-26[^\n]*Author decision: Option A approved 2026-12-09[^\n]*not proof of balance; RF-70 stays blocking[^\n]*neither mechanism is authorized/);
  const B = /Blocking \(property chapters\); blocks economic-system validation \|$/, N = /Nonblocking, deferred \|$/;
  const C = /Closed \(DR-26C, 2026-12-09\) \|$/;
  const cls = { 75: C, 76: C, 77: C, 78: N };
  for (const [n, re] of Object.entries(cls)) {
    const row = rf.split('\n').find((l) => l.startsWith(`| RF-${n} |`));
    assert.ok(row, n);
    assert.match(row, re);
    assert.match(row, /unresolved for final publication review/);
  }
  assert.match(rf.split('\n').find((l) => l.startsWith('| RF-70 |')), /Closed \(RF-70, 2026-12-09\) \|$/);
  assert.match(rf.split('\n').find((l) => l.startsWith('| RF-22 |')), /Dependent on human playtest \|$/);
  assert.equal(rf.split('\n').filter((l) => /^\| RF-(10[4-9]|1[1-9][0-9]) /.test(l)).length, 0);
});
