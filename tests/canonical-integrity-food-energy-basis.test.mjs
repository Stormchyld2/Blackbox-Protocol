import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const fresh = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/food_energy_basis.py'], { encoding: 'utf8' }));
const committed = JSON.parse(readFileSync('World/Equipment-and-Commerce/DZ-FOOD-ENERGY-BASIS.proposed.json', 'utf8'));
const reconcile = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/agri_reconcile.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F20A-Agricultural-Production-Procedure.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const byName = (n) => fresh.foods.find((f) => f.name === n);

test('committed energy basis equals fresh tool output', () => {
  assert.deepEqual(committed, fresh);
});

test('covers exactly the 26 foods that had no basis, all Approved by C5 after verification', () => {
  assert.equal(fresh.foods.length, 26);
  assert.deepEqual(fresh.foods.map((f) => f.name).sort(), [...reconcile.unconvertedFoodItems].sort());
  assert.ok(fresh.foods.every((f) => f.status === 'Approved (author 2026-12-10, C5)' && f.verification));
  assert.match(fresh.status, /^Approved \(author, 2026-12-10, C5\)/);
  for (const n of ['Animal feed', 'Hay']) { assert.equal(byName(n).rationUnits, 'none'); assert.equal(byName(n).variants.length, 0); }
  assert.equal(Number(byName('Salt').variants[0].rationsPerSaleUnit), 0);
  assert.equal(fresh.noPriceChange, true);
  assert.deepEqual(fresh.counts, { records: 26, withEnergyValue: 23, byIdentifiedContents: 4, notHumanFood: 2, saleUnitUndefined: 0 });
});

test('method is kcal per unit divided by 2,000, unrounded, from the cited kcal per 100 g', () => {
  for (const f of fresh.foods) {
    for (const v of f.variants) {
      if (v.rationsPerSaleUnit === null) continue;
      const kcal = (Number(v.kcalPer100g) * Number(f.gramsPerSaleUnit)) / 100;
      assert.ok(Math.abs(kcal - Number(v.kcalPerSaleUnit)) < 1e-6, f.name);
      assert.ok(Math.abs(kcal / 2000 - Number(v.rationsPerSaleUnit)) < 1e-9, f.name);
    }
  }
  assert.ok(byName('Honey').variants[0].rationsPerSaleUnit.length > 8, 'no premature rounding');
});

test('key values and sale-unit definitions', () => {
  assert.equal(byName('Honey').variants[0].kcalPer100g, '304');
  assert.equal(byName('Salt').variants[0].kcalPer100g, '0');
  assert.equal(byName('Dried meat').variants.length, 2);
  assert.equal(byName('Dried meat').variants[0].kcalPer100g, '410');
  assert.equal(byName('Dried meat').variants[0].rationsPerSaleUnit, '0.9298643585');
  assert.equal(byName('Dried meat').variants[1].rationsPerSaleUnit, '0.34699816305');
  assert.match(byName('Dried meat').variants[0].label, /default reference/);
  assert.match(byName('Dried meat').variants[1].label, /documented alternative/);
  assert.equal(byName('Hard bread').gramsPerSaleUnit, '48.1941893125');
  assert.equal(byName('Hard bread').variants[0].rationsPerSaleUnit, '0.0951835238921875');
  assert.equal(byName('Shellfish (seasonal)').variants[0].rationsPerSaleUnit, '0.1950447191');
  assert.match(byName('Shellfish (seasonal)').notes, /never be applied to gross in-shell weight|must not be applied to gross in-shell weight/);
  assert.deepEqual(Object.keys(fresh.approvedInterpretations).sort(), ['DZ-LOCAL-042', 'DZ-LOCAL-073', 'DZ-LOCAL-083', 'DZ-LOCAL-140']);
  assert.match(fresh.decisionNote, /C5 \(author, 2026-12-10\)/);
  assert.equal(byName('Dried meat').variants[1].kcalPer100g, '153');
  assert.equal(byName('Goat milk').gramsPerSaleUnit, '976');
  assert.equal(byName('Vinegar').gramsPerSaleUnit, '956');
  assert.equal(byName('Fish oil').variants[0].kcalPer100g, '902');
  assert.match(byName('Fish oil').saleUnitDefinition, /0\.92 g\/mL/);
  assert.match(byName('Hard bread').saleUnitDefinition, /1\.7 oz/);
  assert.match(byName('Hard bread').saleUnitDefinition, /not a universal historical cracker weight/);
  assert.match(byName('Shellfish (seasonal)').saleUnitDefinition, /shucked/);
  assert.equal(byName('Jam').gramsPerSaleUnit, '453.59237');
  assert.equal(byName('Jam').variants[0].rationsPerSaleUnit, '0.6304933943');
  assert.match(byName('Jam').saleUnitDefinition, /container weight is excluded from nutrition and included in physical inventory weight/);
  assert.match(byName('Jam').saleUnitDefinition, /not a USDA packaging specification/);
  assert.equal(byName('Animal feed').valueKind, 'not human food');
  assert.equal(byName('Hay').valueKind, 'not human food');
  assert.equal(byName('Dried food').valueKind, 'by identified contents');
  assert.equal(byName('Dried fruit').variants.length, 4);
  assert.equal(byName('Fresh fish').variants.length, 2);
  assert.equal(byName('Fresh vegetables').variants.length, 4);
});

test('every value carries a source, an edible yield and a preparation state', () => {
  for (const f of fresh.foods.filter((x) => x.variants.length)) {
    assert.ok(f.preparationState && f.saleUnitDefinition, f.name);
    for (const v of f.variants) assert.ok(v.source && v.edibleYield && v.record, f.name);
  }
});

test('no catalogue price or BVU is changed and the 26 stay unconverted in the approved table', () => {
  assert.equal(reconcile.unconvertedFoodItems.length, 26);
  assert.equal(Object.keys(reconcile.conversions).length, 9);
});

test('doc, registers state the approval, the safeguards and that RF-12 is closed by C5', () => {
  assert.match(doc, /5c\. Proposed energy bases for the other 26 catalogue foods/);
  assert.match(doc, /energy equivalent only/);
  assert.match(doc, /does not say that the food, alone or in any mix, is nutritionally adequate/);
  assert.match(doc, /invents no average/);
  assert.match(doc, /16 oz \(1 lb, 453\.59237 g\) of net edible contents/);
  assert.match(doc, /shellfish sold in the shell needs a separately established edible-yield conversion/);
  assert.match(reg, /DR-01[^\n]*Author decision: approved 2026-12-08, Option B with safeguards/);
  assert.match(rf, /RF-12[^\n]*Closed \(C5, 2026-12-10\)/);
  assert.match(doc, /5c-i\. Approval of the verified energy conversions/);
});

test('C5 executability: purchase to inventory to days of supply for converted foods; non-food and salt give no rations', () => {
  const rations = (name, qty) => Number(byName(name).variants[0].rationsPerSaleUnit) * qty;
  // 2.5 lb of honey = 2.5 x 0.69 rations; a half-ration-a-day ration plan is consumed fractionally
  const honey = rations('Honey', 2.5);
  assert.ok(Math.abs(honey - 2.5 * (304 * 453.59237 / 100 / 2000)) < 1e-9);
  const dayAt = (stock, perDay) => Math.floor(stock / perDay);
  assert.equal(dayAt(honey, 1), 1);
  assert.equal(dayAt(rations('Jam', 4), 1), 2);
  // goat milk by the US quart, hard bread by the cracker
  assert.ok(Math.abs(rations('Hard bread', 10) - 0.951835238921875) < 1e-12);
  // non-human food and salt contribute no ration units
  for (const n of ['Animal feed', 'Hay']) { assert.equal(byName(n).variants.length, 0); assert.equal(byName(n).rationUnits, 'none'); }
  assert.equal(rations('Salt', 100), 0);
  // every approved energy record is individually verified
  assert.equal(fresh.foods.filter((f) => f.verification).length, 26);
});
