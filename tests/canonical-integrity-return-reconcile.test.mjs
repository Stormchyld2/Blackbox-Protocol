// RF-70 reconciliation (2026-12-09): equal-period comparison and the separation of gross, net, surplus, obligations, costs, labor, land and risk. Independent arithmetic.
import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const d = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/return_reconcile.py'], { encoding: 'utf8' }));
const doc = readFileSync('Development/Audits/RF70-ECONOMIC-RECONCILIATION-2026-12-09.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8').split('\n');
const n = Number;
// F20A: gross yield lb x kcal/lb / 2000, seed and loss fractions, hand man-hours / 8, on the 60/20/20 ration split
const crops = [['grain', 900, 1500, 0.10, 0.05, 0.05, 56, 0.6], ['potatoes', 5980, 350, 0.15, 0, 0.15, 190, 0.2], ['beans', 712, 1550, 0.08, 0.02, 0.03, 118, 0.2]];
const net = crops.map(([, y, k, s, p, st]) => y * k / 2000 * (1 - s) * (1 - p - st));
const gross = crops.map(([, y, k]) => y * k / 2000);
const rationShare = 1 / crops.reduce((a, c, i) => a + c[7] / net[i], 0); // net rations an acre of the ration-share mix
const acreWeights = crops.map((c, i) => c[7] / net[i]);
const sum = acreWeights.reduce((a, b) => a + b, 0);
const fieldPerAcre = crops.reduce((a, c, i) => a + acreWeights[i] / sum * c[6] / 8, 0);
const grossPerAcre = crops.reduce((a, c, i) => a + acreWeights[i] / sum * gross[i], 0);
const W = 2;
const near = (x, y, m, t = 0.06) => assert.ok(Math.abs(n(x) - y) < t, `${m}: ${x} vs ${y}`);

test('equal-period comparison: net rations per field-day over the level 1 wage, owner and tenant', () => {
  const day = rationShare / fieldPerAcre;
  near(d.ratios.netRationsPerFieldDay, day, 'net per field-day');
  near(d.ratios.ownerNetOverWage, day / W, 'owner ratio');
  near(d.ratios.tenantNetOverWage, day * 0.75 / W, 'tenant ratio');
  near(d.ratios.landlordOverWage, day * 0.25 / W, 'landlord ratio');
  assert.equal(d.ratios.ownerNetOverWage, '24.9');
  assert.equal(d.ratios.tenantNetOverWage, '18.7');
  near(n(d.ratios.tenantNetOverWage), n(d.ratios.ownerNetOverWage) * 0.75, 'tenant is 75% of owner', 0.06);
  assert.match(d.ratios.periodsMatch, /14\.5 times compared 159\.6 field-days of output with 266 paid days and is superseded/);
  assert.match(doc, /superseded and not used/);
});

test('gross versus net output and operating losses; landlord obligation', () => {
  const p = d.components.perAcre;
  near(p['1 gross production (rations)'], grossPerAcre, 'gross');
  near(p['10 net production (rations)'], rationShare, 'net');
  near(p['operating losses already netted: seed kept back and processing and storage loss (rations)'], grossPerAcre - rationShare, 'seed and losses');
  near(p['4 landlord share, 25% of net, in kind (rations)'], rationShare * 0.25, 'landlord share');
  near(p['tenant keeps (rations)'], rationShare * 0.75, 'tenant keeps');
  const x2 = d.explanations.find((e) => e.id === 'X2');
  assert.ok(n(x2.ownerRatio) > n(d.ratios.ownerNetOverWage)); // gross is larger, so gross-for-net is not the cause
});

test('household food consumed versus marketable surplus; productive-day accounting', () => {
  const h = d.components.household;
  near(h.cultivatedAcres, 1460 / rationShare, 'acres', 0.006);
  assert.equal(h['2 food consumed (rations)'], '1460');
  assert.equal(h['3 marketable surplus at need-sized acreage (rations)'], '0');
  near(h['field days'], 1460 / rationShare * fieldPerAcre, 'field days');
  near(h["share of one worker's 159.6 productive days"], 1460 / rationShare * fieldPerAcre / (266 * 0.6) * 100, 'share of productive days', 0.06);
  assert.match(d.components.physicalVersusMoney, /realized money income needs a sale/);
});

test('double-counted labor is not used: maintenance sensitivity adds 60 days once, household work is not added', () => {
  const x5 = d.explanations.find((e) => e.id === 'X5');
  const acres = 1460 / rationShare;
  near(x5.ownerRatio, 1460 / (acres * fieldPerAcre + 60) / W, 'x5');
  assert.match(x5.status, /^hypothesis/);
  const wrong = 1460 / (acres * fieldPerAcre + 60 + 106.4) / W; // household work 106.4 added too
  assert.ok(Math.abs(n(x5.ownerRatio) - wrong) > 0.5);
  for (const r of d.consequences.extraLaborOption) { near(r.ownerRatio, rationShare / (fieldPerAcre * n(r.extraFieldLaborMultiple)) / W, `x${r.extraFieldLaborMultiple}`); near(r.householdFieldDays, acres * fieldPerAcre * n(r.extraFieldLaborMultiple), 'household days'); }
});

test('missing operating costs are reported as gaps; tools bound is the catalogue value, not an invented amount', () => {
  assert.match(d.components['7 tools and capital'].amortization, /^gap: no service life, depreciation or interest rule exists/);
  assert.match(d.components['5 operating costs'].inBVUOtherThanTools, /^gap:/);
  assert.match(d.components['9 risk'].probabilities, /^gap:/);
  assert.equal(d.components['7 tools and capital'].oneTimeTotalBVU, '36.00'); // EQ-120 32, EQ-121 32, EQ-122 80 basePoints / 4
  assert.equal(32 / 4 + 32 / 4 + 80 / 4, 36);
  const x4 = d.explanations.find((e) => e.id === 'X4');
  near(x4.ownerRatio, (1460 - 36) / (1460 / rationShare * fieldPerAcre) / W, 'x4');
  assert.match(x4.status, /cannot explain/);
});

test('rations and BVU conversions: the anchor is 1 BVU a ration, retail price enlarges the ratio, labor content is days times the wage', () => {
  const a = d.anchorLaborContent;
  assert.equal(a.anchorBVUPerRation, '1');
  near(a.fieldDaysPerRation, fieldPerAcre / rationShare, 'days per ration', 0.0001);
  near(a.directFieldLaborValuePerRationLevel1, fieldPerAcre / rationShare * W, 'labor value level 1', 0.0006);
  near(a.directFieldLaborValuePerRationLevel3, fieldPerAcre / rationShare * 5, 'labor value level 3', 0.0006);
  near(a.anchorOverFieldLaborLevel1, 1 / (fieldPerAcre / rationShare * W), 'anchor over labor', 0.06);
  const x9 = d.explanations.find((e) => e.id === 'X9');
  near(x9.ownerRatio, n(d.ratios.ownerNetOverWage) * 4 / 3, 'retail price basis', 0.06);
  const x8 = d.explanations.find((e) => e.id === 'X8');
  assert.match(x8.note, /x0\.040/);
});

test('risk, wage and labor sensitivities and the decision matrix; RF-70 is closed (Option A) and nothing is changed', () => {
  const byId = (i) => d.explanations.find((e) => e.id === i);
  near(byId('X6').ownerRatio, n(d.ratios.ownerNetOverWage) * 0.6, 'unfavorable', 0.1);
  near(byId('X7').ownerRatio, n(d.ratios.ownerNetOverWage) * 0.2, 'failure', 0.1);
  near(byId('X10').ownerRatio, rationShare / fieldPerAcre / 5, 'level 3', 0.06);
  near(byId('X11').note.match(/\(([\d.]+) days an acre\)/)[1], fieldPerAcre * n(d.ratios.ownerNetOverWage), 'labor for parity', 0.2);
  for (const w of d.consequences.wageOption) near(w.ownerRatio, rationShare / fieldPerAcre / n(w.level1WageBVU), `wage ${w.level1WageBVU}`, 0.06);
  assert.match(d.unchanged, /no wage, yield, food price, tenant share, land value, labor figure or construction cost is altered/);
  assert.match(doc, /\*\*No wage, yield, food price, tenant share, land value, labor figure or construction cost was changed\.\*\*/);
  for (const o of ['A. Preserve all values', 'B. Add indirect farm labor', 'C. Raise the level 1 wage', 'D. Re-anchor the ration', 'E. Charge capital and risk']) assert.ok(doc.includes(`**${o}`), o);
  assert.match(doc, /\*\*Recommendation\.\*\* Option A/);
  assert.match(doc, /RF-70 was \*\*blocking\*\* when this analysis was written; the author approved Option A on 2026-12-09/);
  for (const e of d.explanations.filter((x) => x.ownerRatio)) assert.ok(doc.includes(`| ${e.id} ${e.explanation} | ${e.ownerRatio} |`), e.id);
  const row = rf.find((l) => l.startsWith('| RF-70 |'));
  assert.match(row, /reconciled 2026-12-09 \(RF70-ECONOMIC-RECONCILIATION-2026-12-09\.md, return_reconcile\.py\)/);
  assert.match(row, /Closed \(RF-70, 2026-12-09\) \|$/);
  assert.match(rf.find((l) => l.startsWith('| RF-86 |')), /Closed \(RF-86, 2026-12-09\)/);
});
