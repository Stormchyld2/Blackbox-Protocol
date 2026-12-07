import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const c = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/crafting_d10_d11.py'], { encoding: 'utf8' }));
const core = JSON.parse(readFileSync('World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json', 'utf8'));
const recipes = JSON.parse(readFileSync('Mechanics/Crafting-and-Construction/CRAFTING-RECIPES-CORE.json', 'utf8')).recipes;
const pur = JSON.parse(readFileSync('Mechanics/Crafting-and-Construction/CRAFTING-PURCHASE-REFERENCES.json', 'utf8'));
const skills = readFileSync('Mechanics/Characters/SKILL-NOTES.md', 'utf8');

test('D11: 16 candidates reconciled; 3 consolidated to catalogued ids, 13 added as proposed records; product counts unchanged', () => {
  assert.equal(c.candidates, 16);
  assert.deepEqual(c.consolidated, ['CT-008', 'CT-009', 'CT-013']);
  assert.equal(c.added, 13);
  assert.equal(c.sectionMatchesBuild, true);
  assert.equal(c.consolidationsMatch, true);
  assert.equal(c.consolidatedTargetsExist, true);
  assert.deepEqual([c.products, c.listings], [2274, 2360]);
  assert.deepEqual(pur.specialist_tool_candidates.map((t) => t.disposition).filter((d) => d === 'added').length, 13);
});

test('D11: every recipe tool resolves to a catalogued id or an added record, and no placeholder availability survives', () => {
  assert.deepEqual(c.unresolvedRecipeTools, []);
  const ids = new Set(core.products.flatMap((p) => [p.id, p.archetype]).concat(core.specialistCraftingTools.map((t) => t.id)));
  for (const r of recipes) {
    assert.equal(new Set(r.tools).size, r.tools.length, `${r.id}: duplicate tool`);
    for (const t of r.tools) assert.ok(ids.has(t), `${r.id}: ${t}`);
  }
  for (const t of core.specialistCraftingTools) {
    assert.equal(t.status, 'proposed');
    assert.match(t.availability, /^[CR]\/(C|Ra)$/);
    assert.equal(t.stock_default, null);
    assert.ok(t.competencies.length > 0 && t.price_cents > 0 && t.weight_oz > 0, t.id);
  }
  const by = Object.fromEntries(core.specialistCraftingTools.map((t) => [t.id, t.availability]));
  assert.equal(by['CT-016'], 'R/Ra');
  assert.equal(by['CT-003'], 'C/Ra');
});

test('D10: candle making is retained and mapped to the existing soap competency, with no new competency', () => {
  const r = recipes.find((x) => x.id === 'CR-BP-045');
  assert.equal(r.status, 'proposed');
  assert.equal(r.lead_competency.id, 'DZ-G-096');
  assert.equal(c.d10Lead, 'DZ-G-096');
  assert.ok(skills.includes('### DZ-G-096'));
  assert.equal(recipes.filter((x) => String(x.status).startsWith('blocked')).length, 0);
  assert.equal(recipes.length, 50);
});
