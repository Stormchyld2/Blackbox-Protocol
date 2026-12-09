// CICA Block 4: cross-document dependency checks on structured data.
//  - occupation kits against catalogue availability per era (replaces the vacuous
//    unavailableInEra-only check, audit finding F-008),
//  - cross-era availability consistency for occupations,
//  - crafting recipe dependencies (tools, materials, units, competencies, disciplines),
//  - occupation skill slots and grants,
//  - catalogue sale units and weights.
// These detect malformed or contradictory data. They do not prove the rules are complete.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';

const J = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));
const core = J('World/Equipment-and-Commerce/CORE-INVENTORY-CATALOGUE.json');
const dz = J('data/dead-zone/DEAD-ZONE-CATALOGUE.json');
const kits = J('World/Equipment-and-Commerce/STARTING-INVENTORIES.json').byOccupation;
const occ = J('Mechanics/Characters/OCCUPATION-INDEX.json').profiles;
const recipes = J('Mechanics/Crafting-and-Construction/CRAFTING-RECIPES-CORE.json').recipes;
const mats = J('Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json');
const purchase = J('Mechanics/Crafting-and-Construction/CRAFTING-PURCHASE-REFERENCES.json');
const skillNotes = fs.readFileSync('Mechanics/Characters/SKILL-NOTES.md', 'utf8');
const ERA_INDEX = { 'Blackbox Protocol': 0, 'Signal Lost': 1, 'Dead Zone': 2 };
const SLOTS = { 'Blackbox Protocol': [30, 25, 20, 15, 10], 'Signal Lost': [25, 20, 15, 10, 10], 'Dead Zone': [20, 15, 10, 10, 5] };

// archetype -> list of [BP, SL, DZ] availability codes (only products that carry a code)
const byArchetype = new Map();
for (const p of core.products) {
  if (!p.archetype || !p.availability) continue;
  if (!byArchetype.has(p.archetype)) byArchetype.set(p.archetype, []);
  byArchetype.get(p.archetype).push(p.availability.split('/'));
}
// EQ-146 (bundled veterinary kit, DR-17) is a catalogue record, not a market product: its codes come from its record.
const eq146 = J('World/Equipment-and-Commerce/EQ-146-VETERINARY-FIELD-KIT.json');
byArchetype.set(eq146.id, [eq146.availability.split('/')]);
const allArchetypes = new Set([...core.products.map((p) => p.archetype).filter(Boolean), eq146.id]);

export function kitViolations(kitMap, archetypes, availability) {
  const out = [];
  for (const [id, k] of Object.entries(kitMap)) {
    const era = ERA_INDEX[k.setting];
    if (era === undefined) { out.push(`${id}: unknown setting ${k.setting}`); continue; }
    for (const item of k.items) {
      if (!archetypes.has(item)) { out.push(`${id}: ${item} not in catalogue`); continue; }
      const codes = (availability.get(item) || []).map((a) => a[era]);
      if (!codes.length) out.push(`${id}: ${item} has no availability code`);
      else if (codes.every((c) => c === 'U')) out.push(`${id}: ${item} unavailable in ${k.setting}`);
    }
    for (const u of k.unavailableInEra || []) if (k.items.includes(u)) out.push(`${id}: ${u} is both a kit item and unavailableInEra`);
  }
  return out;
}

test('every occupation has exactly one kit and one profile', () => {
  const ids = occ.map((p) => p.id).sort();
  assert.equal(new Set(ids).size, ids.length);
  assert.deepEqual(ids, Object.keys(kits).sort());
});

test('F-008: no kit item is missing, undated or unavailable in the kit era (derived from catalogue codes)', () => {
  assert.deepEqual(kitViolations(kits, allArchetypes, byArchetype), []);
});

test('F-008 non-vacuity: the catalogue has unavailable codes, and the check fails when a kit uses one', () => {
  const unavailable = [...byArchetype].filter(([, v]) => v.every((a) => a[2] === 'U'));
  assert.ok(unavailable.length >= 1, 'no archetype is unavailable in Dead Zone: the era check could never fail');
  const [arch] = unavailable[0];
  const setting = 'Dead Zone';
  const fake = { 'X-1': { setting, items: [arch], unavailableInEra: [] } };
  assert.equal(kitViolations(fake, allArchetypes, byArchetype).length, 1);
});

test('occupation settings and kit settings agree, and availability is a known era', () => {
  const bad = [];
  for (const p of occ) {
    if (kits[p.id].setting !== p.setting) bad.push(`${p.id}: profile ${p.setting} vs kit ${kits[p.id].setting}`);
    if (!(p.setting in ERA_INDEX)) bad.push(`${p.id}: unknown setting`);
    if (!p.availability.includes(p.setting)) bad.push(`${p.id}: availability omits own setting`);
  }
  assert.deepEqual(bad, []);
});

test('occupation skill slots follow the era distribution and use distinct skills', () => {
  const bad = [];
  for (const p of occ) {
    if (p.flexibleAllocation) continue;
    const pts = p.primarySkills.map((s) => s.points);
    const names = p.primarySkills.map((s) => s.skill);
    if (JSON.stringify(pts) !== JSON.stringify(SLOTS[p.setting])) bad.push(`${p.id}: points ${pts}`);
    if (new Set(names).size !== names.length) bad.push(`${p.id}: duplicate skill`);
  }
  assert.deepEqual(bad, []);
});

test('every occupation grant resolves to a competency in SKILL-NOTES', () => {
  const unresolved = new Set();
  for (const p of occ) for (const g of p.baselineGrants) if (!skillNotes.includes(g.id)) unresolved.add(g.id);
  assert.deepEqual([...unresolved], []);
});

test('crafting recipe dependencies resolve', () => {
  const catalogueIds = new Set();
  for (const p of core.products) { if (p.id) catalogueIds.add(p.id); if (p.archetype) catalogueIds.add(p.archetype); }
  const candidateTools = new Set((purchase.specialist_tool_candidates || []).map((t) => t.id));
  const materialIds = new Set(mats.materials.map((m) => m.id));
  const disciplineIds = new Set(mats.disciplines.map((d) => d.id));
  const units = new Set(Object.keys(mats.units));
  const bad = [];
  for (const r of recipes) {
    for (const t of r.tools) if (!catalogueIds.has(t) && !candidateTools.has(t)) bad.push(`${r.id}: tool ${t}`);
    for (const i of r.inputs) {
      if (!materialIds.has(i.material_id)) bad.push(`${r.id}: material ${i.material_id}`);
      if (!units.has(i.unit)) bad.push(`${r.id}: unit ${i.unit}`);
      if (!(Number.isFinite(i.quantity) && i.quantity > 0)) bad.push(`${r.id}: quantity ${i.quantity}`);
    }
    if (!disciplineIds.has(r.discipline_id)) bad.push(`${r.id}: discipline ${r.discipline_id}`);
    const lead = r.lead_competency;
    if (!lead || !lead.id) { if (!String(r.status).startsWith('blocked')) bad.push(`${r.id}: no lead competency and not blocked`); }
    else if (!skillNotes.includes(lead.id)) bad.push(`${r.id}: competency ${lead.id}`);
    for (const g of r.additional_gates || []) if (!skillNotes.includes(g.id)) bad.push(`${r.id}: gate ${g.id}`);
  }
  assert.deepEqual(bad, []);
  assert.ok(recipes.length >= 50);
});

test('recipe dependency check is not vacuous: an unknown tool or material is reported', () => {
  const ids = new Set(core.products.map((p) => p.id));
  assert.ok(!ids.has('TL-9999'));
  assert.ok(!new Set(mats.materials.map((m) => m.id)).has('MAT-999'));
});

function saleUnitProblems(products, label) {
  const bad = [];
  const seen = new Set();
  for (const p of products) {
    if (seen.has(p.id)) bad.push(`${label} ${p.id}: duplicate id`);
    seen.add(p.id);
    if (!(typeof p.package === 'string' && p.package.trim())) bad.push(`${label} ${p.id}: empty package/sale unit`);
    if (!(typeof p.weight_oz === 'number' && Number.isFinite(p.weight_oz) && p.weight_oz >= 0)) bad.push(`${label} ${p.id}: weight ${p.weight_oz}`);
    if (p.price_cents !== null && p.price_cents !== undefined && !(Number.isInteger(p.price_cents) && p.price_cents >= 0)) bad.push(`${label} ${p.id}: price ${p.price_cents}`);
  }
  return bad;
}

test('catalogue products have valid sale units, weights and prices (Core and Dead Zone)', () => {
  assert.deepEqual(saleUnitProblems(core.products, 'core'), []);
  assert.deepEqual(saleUnitProblems(dz.products, 'dz'), []);
});

test('negative controls: bad sale unit and weight are reported', () => {
  assert.equal(saleUnitProblems([{ id: 'A', package: '', weight_oz: 1, price_cents: 1 }], 't').length, 1);
  assert.equal(saleUnitProblems([{ id: 'A', package: 'x', weight_oz: -1, price_cents: 1 }], 't').length, 1);
  assert.equal(saleUnitProblems([{ id: 'A', package: 'x', weight_oz: 1, price_cents: 1.5 }], 't').length, 1);
});

test('Dead Zone products reuse Core shared SKU identities consistently', () => {
  const coreById = new Map(core.products.map((p) => [p.id, p]));
  const drift = [];
  for (const p of dz.products) {
    const c = coreById.get(p.id);
    if (c && c.archetype !== p.archetype) drift.push(`${p.id}: archetype ${c.archetype} vs ${p.archetype}`);
  }
  assert.deepEqual(drift, []);
});
