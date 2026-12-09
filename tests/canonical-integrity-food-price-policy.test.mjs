import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const py = (f, ...a) => execFileSync('python3', ['-I', f, ...a], { encoding: 'utf8' });
const cmp = JSON.parse(py('tools/integrity/food_price_comparison.py'));
const aff = JSON.parse(py('tools/integrity/food_affordability.py'));
const report = execFileSync('python3', ['-I', '-c', "import sys;sys.path.insert(0,'tools/integrity');import food_affordability as f;print(f.report(),end='')"], { encoding: 'utf8' });
const read = (p) => readFileSync(p, 'utf8');
const catalogue = JSON.parse(read('data/dead-zone/DEAD-ZONE-CATALOGUE.json'));
const doc = read('Rules/World-Systems/F20A-Agricultural-Production-Procedure.md');
const reg = read('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md');
const rf = read('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
const row = (food, role) => cmp.rows.find((r) => r.food.startsWith(food) && (!role || r.role === role));
const A = (arr, f) => arr.find(f);

test('committed comparison, affordability data and report equal fresh tool output', () => {
  assert.deepEqual(JSON.parse(read('World/Equipment-and-Commerce/DZ-FOOD-PRICE-COMPARISON.proposed.json')), cmp);
  assert.deepEqual(JSON.parse(read('World/Equipment-and-Commerce/DZ-FOOD-AFFORDABILITY.proposed.json')), aff);
  assert.equal(read('Development/Audits/DR04-FOOD-AFFORDABILITY-ANALYSIS-2026-12-08.md'), report);
});

test('comparison table keeps prices, observed values and unresolved statuses', () => {
  assert.deepEqual(cmp.counts, { rows: 42, converted: 39, unresolved: 2, notApplicable: 1 });
  assert.equal(row('Grain').bvuPerRationEquivalent, '1.333333');
  assert.equal(row('Potatoes').bvuPerRationEquivalent, '4.285714');
  assert.equal(row('Eggs').bvuPerRationEquivalent, '4.761905');
  assert.equal(row('Grain').level1RationEquivalentsPerWorkingDay, '1.500000');
  assert.equal(row('Potatoes').level1RationEquivalentsPerWorkingDay, '0.466667');
  assert.equal(row('Eggs').level1RationEquivalentsPerWorkingDay, '0.420000');
  assert.equal(row('Dried food').resolution.startsWith('unresolved'), true);
  assert.equal(row('Dried food').bvuPerRationEquivalent, null);
  assert.equal(row('Shellfish (seasonal) (sold in the shell)').bvuPerRationEquivalent, null);
  assert.equal(row('Salt').resolution.startsWith('not applicable'), true);
  assert.deepEqual(cmp.excluded.map((e) => e.food), ['Animal feed', 'Hay']);
  assert.ok(!cmp.rows.some((r) => /Animal feed|Hay/.test(r.food)));
  assert.ok(cmp.rows.every((r) => r.approvalStatus.startsWith('Proposed')));
  assert.ok(cmp.rows.every((r) => /Not documented in the catalogue/.test(r.priceBasis)));
  assert.equal(row('Dried meat', 'default reference').rationEquivalentsPerSaleUnit, '0.9298643585');
  assert.equal(row('Dried meat', 'documented alternative').rationEquivalentsPerSaleUnit, '0.34699816305');
  assert.deepEqual(cmp.observed, { Grain: '1.33', Potatoes: '4.29', Eggs: '4.76', level1WageBVUPerWorkingDay: '2' });
});

test('no catalogue price, wage, rate or anchor is changed by this decision', () => {
  const byId = Object.fromEntries(catalogue.localItems.map((o) => [o.id, o]));
  for (const r of cmp.rows) assert.equal(byId[r.catalogueId].pricing.basePoints, r.basePoints, r.food);
  assert.equal(byId['DZ-LOCAL-066'].pricing.basePoints, 4);
  assert.equal(byId['DZ-LOCAL-109'].pricing.basePoints, 3);
  assert.equal(byId['DZ-LOCAL-046'].pricing.basePoints, 8);
  assert.deepEqual(cmp.noChange, { cataloguePrices: true, wages: true, agriculturalRates: true, rationAnchor: true, mandatoryCalorieTracking: false, autoNormalization: false });
  assert.deepEqual(aff.parameters.wageBVUPerDay, { 1: '2', 2: '3', 3: '5', 4: '8', 5: '12' });
  assert.equal(aff.parameters.usableWorkerDays, '266');
});

test('individual and household affordability results', () => {
  const c = (arr, b, f = '1', e = '1') => A(arr, (x) => x.basket === b && x.foodPriceFactor === f && x.employmentShare === e);
  const l1 = aff.individualLevel1;
  assert.equal(c(l1, 'B1').annualEarnings, '532.00');
  assert.equal(c(l1, 'B1').annualFoodCost, '486.67');
  assert.equal(c(l1, 'B1').foodShareOfEarnings, '0.9148');
  assert.equal(c(l1, 'B1').foodResidual, '45.33');
  assert.equal(c(l1, 'B1', '1', '0.5').foodAffordable, false);
  assert.equal(c(l1, 'B1', '1.15').foodAffordable, false);
  assert.equal(c(l1, 'B2').foodResidual, '14.72');
  assert.equal(c(l1, 'B3').foodAffordable, false);
  assert.equal(c(aff.individualSkilledLevel3, 'B1').foodShareOfEarnings, '0.3659');
  assert.equal(c(aff.individualSkilledLevel3, 'B3').foodAffordable, true);
  const s = aff.singleIncomeHousehold4;
  assert.equal(c(s.level1, 'B1').foodAffordable, false);
  assert.equal(c(s.level3, 'B1').foodAffordable, false);
  assert.equal(c(s.level3, 'B1').foodShareOfEarnings, '1.4637');
  assert.equal(c(s.level4, 'B1').foodAffordable, true);
  assert.equal(c(s.level4, 'B1').foodShareOfEarnings, '0.9148');
  assert.equal(c(s.level5, 'B1').foodShareOfEarnings, '0.6099');
  for (const k of ['level1', 'level3', 'level4', 'level5']) assert.equal(c(s[k], 'B3').foodAffordable, false, k);
  const t = aff.twoIncomeHousehold4;
  assert.equal(c(t['1+1'], 'B1').foodAffordable, false);
  assert.equal(c(t['1+3'], 'B1').foodAffordable, false);
  assert.equal(c(t['3+3'], 'B1').foodAffordable, true);
  assert.equal(c(t['3+3'], 'B3').foodAffordable, false);
  assert.equal(c(t['1+5'], 'B3').foodAffordable, true);
});

test('farming household, poor-year purchase, seasonal sensitivity and recovery', () => {
  const f = aff.subsistenceFarmingHousehold;
  assert.equal(f.foodPurchasesBVU, '0');
  assert.equal(f.surplusRations, '292');
  assert.equal(f.spareWorkerDays, '224');
  assert.equal(f.surplusValueAtGrainPriceBVU, '389.33');
  const p = (lvl, e, fac = '1') => A(aff.tradeSupplementPoorYear, (x) => x.wageLevel === lvl && x.employmentShare === e && x.foodPriceFactor === fac);
  assert.equal(p(1, '1').purchaseCostBVU, '545.33');
  assert.equal(p(1, '1').spareDayEarningsBVU, '448.00');
  assert.equal(p(1, '1').covered, false);
  assert.equal(p(2, '1').covered, true);
  assert.equal(p(2, '0.5').covered, false);
  assert.equal(p(3, '0.5').covered, true);
  const s = (m) => A(aff.seasonalShortageSensitivity, (x) => x.marketMultiplier === m);
  assert.equal(s('1').level1FeedsSelfWithPaidDays, true);
  assert.equal(s('1.5').level1WorkingDaysPerPersonYearOfGrain, '365.00');
  assert.equal(s('1.5').level1FeedsSelfWithPaidDays, false);
  assert.equal(aff.recoveryAfterPoorYear.level1WorkingDaysToBridge, '272.67');
  assert.deepEqual(aff.recoveryAfterPoorYear.years.map((y) => y.storeAfter), ['0', '263', '499']);
  assert.match(aff.status, /nothing is approved or adjusted/);
});

test('F20A states the pricing policy, the anchor, the boundaries and the observed comparisons', () => {
  assert.match(doc, /5d\. Food price policy and comparison \(approved 2026-12-08; the comparison table is PROPOSED\)/);
  assert.match(doc, /The anchor is not redefined around the market price of grain\./);
  assert.match(doc, /Energy-ration equivalence, nutritional adequacy and market exchange value are three separate concepts\./);
  assert.match(doc, /\*\*reference subsistence cost comparison\*\*; it is not a nutritionally complete diet and not a mandatory pricing standard/);
  assert.match(doc, /permitted explanations, not documented causes/);
  assert.match(doc, /\| Potatoes \| 4\.29 \|/);
  assert.match(doc, /\| Eggs \| 4\.76 \|/);
  assert.match(doc, /\(not approved target price bands\)/);
  assert.match(doc, /It does \*\*not\*\* establish that the economy is balanced/);
  assert.match(doc, /RF-12 stays open\./);
});

test('registers record DR-04, prepare DR-26, and classify every finding', () => {
  assert.match(reg, /DR-04[^\n]*Author decision: approved 2026-12-08, Option B with affordability safeguards/);
  assert.match(reg, /\| DR-26 \|[^\n]*Author decision: Option A approved 2026-12-09/);
  const rows = rf.split('\n').filter((l) => /^\| RF-\d\d /.test(l));
  assert.equal(rows.length, 94);
  const classes = ['Blocking (property chapters)', 'Blocking (Core and Signal Lost property chapters)', 'Nonblocking, deferred', 'Dependent on human playtest', 'Closed (DR-26C', 'Closed (RF-93', 'Closed (RF-87', 'Closed (RF-90', 'Closed (DR-25'];
  for (const r of rows) {
    const cells = r.split('|').map((c) => c.trim());
    assert.ok(classes.some((k) => cells[6].startsWith(k)), r);
  }
  for (const n of ['21', '22', '23', '24', '25', '26', '27', '28']) assert.ok(rf.includes(`| RF-${n} |`), n);
  assert.match(rf, /RF-12[^\n]*\*\*open\*\*/);
  assert.match(rf, /RF-04[^\n]*not target bands/);
});
