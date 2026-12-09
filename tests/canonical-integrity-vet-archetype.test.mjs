import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/vet_archetype.py'], { encoding: 'utf8' }));
const committed = JSON.parse(readFileSync('World/Equipment-and-Commerce/VETERINARY-ARCHETYPE.proposed.json', 'utf8'));
const doc = readFileSync('Development/Audits/O080-VETERINARY-ARCHETYPE-PROPOSAL-2026-12-07.md', 'utf8');
const catalogue = readFileSync('World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md', 'utf8');
const kits = JSON.parse(readFileSync('Development/Audits/DZ-KIT-CORRECTION-DECISIONS-2026-12-07.json', 'utf8')).kits['O-080'];

test('committed proposal equals fresh output and changes nothing approved', () => {
  assert.deepEqual(committed, m);
  assert.equal(m.noCatalogueChanged, true);
  assert.match(catalogue, /\| EQ-146 \| Veterinary field kit/); // implemented later by DR-17 (A2)
  assert.equal(kits.approvedOption, 'A');
  assert.equal(Number(kits.currentKit.bvu), 52); // decision aid keeps the pre-DR-17 state
  assert.equal(m.kitAdjustment.approvedKitUnchanged, true);
  assert.match(doc, /The approved O-080 kit is unchanged until the author chooses/); // historical proposal text
});

test('the archetype is distinct, reuses existing components and is not a feed bag', () => {
  const a = m.archetype;
  assert.equal(a.id, 'EQ-146');
  assert.equal(a.weightOz, '96');
  assert.equal(a.dzBVU, '8.12');
  assert.equal(a.availability, 'C/C/Ra');
  assert.deepEqual(Object.keys(a.reusedComponents), ['EQ-055', 'EQ-060', 'EQ-064', 'EQ-065', 'EQ-045']);
  for (const id of Object.keys(a.reusedComponents)) assert.ok(kits.existingItems.some((x) => x.id === id), id);
  assert.ok(a.competencies.some((c) => c.startsWith('G-019')));
  assert.equal(m.feedBagRejected, true);
  assert.ok(!a.contents.some((c) => /feed|medication/i.test(c.item)));
  assert.match(a.access, /contains no prescription medication/);
  assert.match(a.dzBVUMethod, /^labor content: .* no dollar conversion$/);
});

test('option A adds the archetype to the current kit and kits stay free', () => {
  const A = m.kitAdjustment.optionsForApproval[0];
  assert.equal(A.weightOz, kits.currentKit.weightOz + 96);
  assert.equal(A.bvu, '60.12');
  assert.equal(A.recommended, true);
  assert.equal(m.kitAdjustment.kitsAreFree, true);
  assert.match(m.kitAdjustment.notAnOption, /EQ-124/);
});
