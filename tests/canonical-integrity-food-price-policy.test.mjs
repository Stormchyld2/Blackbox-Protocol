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
  assert.equal(aff.parameters.paidDayCeiling, '159.6');
});

// RF-86 (2026-12-09): paid days share the 266-day budget with household work, so earnings use 266 x 0.60 = 159.6 paid days at most.
const PAID = 266 * 0.6;
const WAGE = { 1: 2, 2: 3, 3: 5, 4: 8, 5: 12 };
const BASKET = (b) => Number(Object.entries(aff.parameters.basketBVUPerRationEquivalent).find(([k]) => k.startsWith(b))[1]);
const near = (x, y, m) => assert.ok(Math.abs(Number(x) - y) < 0.011, `${m}: ${x} vs ${y}`);
const expectCase = (x, persons, levels, b, f, e) => {
  const income = levels.reduce((t, l) => t + WAGE[l] * PAID * e, 0);
  const cost = persons * 365 * BASKET(b) * f;
  near(x.annualEarnings, income, 'earnings');
  near(x.annualFoodCost, cost, 'cost');
  assert.equal(x.foodAffordable, income >= cost - 1e-9, `${x.case} ${b} ${f} ${e}`);
};

test('individual and household affordability results use the shared 159.6-day paid ceiling', () => {
  assert.equal(aff.parameters.paidDayCeiling, '159.6');
  const c = (arr, b, f = '1', e = '1') => A(arr, (x) => x.basket === b && x.foodPriceFactor === f && x.employmentShare === e);
  const l1 = aff.individualLevel1;
  assert.equal(c(l1, 'B1').annualEarnings, '319.20');
  assert.equal(c(l1, 'B1').annualFoodCost, '486.67');
  assert.equal(c(l1, 'B1').foodResidual, '-167.47');
  assert.equal(c(l1, 'B1').foodShareOfEarnings, '1.5246');
  assert.equal(c(aff.individualSkilledLevel3, 'B1').annualEarnings, '798.00');
  assert.equal(c(aff.individualSkilledLevel3, 'B1').foodShareOfEarnings, '0.6099');
  assert.equal(c(aff.singleIncomeHousehold4.level4, 'B1').foodShareOfEarnings, '1.5246');
  assert.equal(c(aff.singleIncomeHousehold4.level5, 'B1').foodShareOfEarnings, '1.0164');
  assert.equal(c(aff.singleIncomeHousehold4.level5, 'B1').foodAffordable, false);
  const grids = [[aff.individualLevel1, 1, [1]], [aff.individualSkilledLevel3, 1, [3]]];
  for (const l of [1, 3, 4, 5]) grids.push([aff.singleIncomeHousehold4[`level${l}`], 4, [l]]);
  for (const k of ['1+1', '1+3', '3+3', '1+5']) grids.push([aff.twoIncomeHousehold4[k], 4, k.split('+').map(Number)]);
  let n = 0;
  for (const [arr, persons, levels] of grids) for (const x of arr) {
    expectCase(x, persons, levels, x.basket, Number(x.foodPriceFactor), Number(x.employmentShare));
    n++;
  }
  assert.equal(n, grids.reduce((t, g) => t + g[0].length, 0));
  assert.equal(c(aff.twoIncomeHousehold4['3+3'], 'B1').foodAffordable, false); // 1,596 BVU against 1,946.67
  assert.equal(c(aff.twoIncomeHousehold4['3+3'], 'B3').foodAffordable, false);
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
  assert.equal(s('1').paidDayCeiling, '159.6');
  assert.equal(s('1').level1WorkingDaysPerPersonYearOfGrain, '243.33');
  assert.equal(s('1').level1FeedsSelfWithPaidDays, false); // 243.33 working days needed against 159.6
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
  const rows = rf.split('\n').filter((l) => /^\| RF-\d{2,3} /.test(l));
  assert.equal(rows.length, 106);
  const classes = ['Blocking (property chapters)', 'Blocking (Core and Signal Lost property chapters)', 'Nonblocking, deferred', 'Dependent on human playtest', 'Closed (DR-26C', 'Closed (RF-93', 'Closed (RF-105', 'Closed (M2', 'Closed (G2', 'Closed (G3', 'Closed (G4', 'Closed (RF106', 'Closed (C5', 'Closed (RF104', 'Closed (RF103', 'Closed (RF05', 'Closed (RF-87', 'Closed (RF-90', 'Closed (DR-25', 'Closed (RF-86', 'Closed (RF-70', 'Closed (RF-62', 'Closed (RF-64', 'Closed (RF-01', 'Closed (RF-08', 'Closed (N-1', 'Closed (N-2', 'Closed (RF-57', 'Closed (RF-98', 'Closed (RF-99', 'Closed (RF-100', 'Closed (RF-101', 'Closed (Block 6', 'Closed (Block 2', 'Closed (D1', 'Closed (D2', 'Closed (D3', 'Closed (D5', 'Closed (D4', 'Linked to RF-57'];
  for (const r of rows) {
    const cells = r.split('|').map((c) => c.trim());
    assert.ok(classes.some((k) => cells[6].startsWith(k)), r);
  }
  for (const n of ['21', '22', '23', '24', '25', '26', '27', '28']) assert.ok(rf.includes(`| RF-${n} |`), n);
  assert.match(rf, /RF-12[^\n]*Closed \(C5, 2026-12-10\)/);
  assert.match(rf, /RF-04[^\n]*not target bands/);
});
