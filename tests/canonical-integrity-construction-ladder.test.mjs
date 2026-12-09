import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/construction_ladder.py'], { encoding: 'utf8' }));
const doc = readFileSync('Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md', 'utf8');
const f22 = readFileSync('Mechanics/Crafting-and-Construction/F22-Construction-and-Settlements.md', 'utf8');
const notes = readFileSync('Development/DESIGN-NOTES.md', 'utf8');

test('D7 mapping is proposed, leaves the approved ladder untouched and extends it only upward', () => {
  assert.match(doc, /Status: \*\*Proposed \(P\) for section 6\./);
  assert.match(doc, /approved by the author on 2026-12-07 as adjustable defaults/);
  assert.match(notes, /\| 7 \| precision instrument, production line \| 1,200 \| 6 \| V \|/);
  assert.equal(m.approvedCeiling, 1200);
  assert.deepEqual(Object.keys(m.proposedScales), ['8', '9', '10']);
  assert.equal(m.proposedScales['8'].hours, 3000);
  assert.ok(m.proposedScales['9'].hours > m.proposedScales['8'].hours);
  assert.equal(m.serviceUnitConversionDefined, false);
});

test('facility hours follow area x 2.0 x factor, large facilities are not forced under 1,200, and the doc table matches the tool', () => {
  const f = m.facilities;
  assert.equal(f['family house'].laborHours, '2000');
  assert.equal(f['family house'].scale, 8);
  assert.equal(f['clinic'].laborHours, '4500');
  assert.equal(f['clinic'].scale, 9);
  assert.equal(f['industrial hall'].scale, 10);
  assert.equal(m.facilitiesAboveApprovedCeiling.length, 11);
  for (const [name, v] of Object.entries(f)) {
    assert.ok(Number(v.laborHours) <= v.ladderHours, name);
    const row = `| ${name[0].toUpperCase()}${name.slice(1)}`;
    assert.ok(doc.includes(row) || doc.toLowerCase().includes(`| ${name}`.toLowerCase().split(' (')[0]), name);
    assert.ok(doc.includes(Number(v.laborHours).toLocaleString('en-US')), name + ' hours');
    // the facility's own table row must carry the tool's figures, column by column (a figure found elsewhere in the document does not count)
    const line = doc.split('\n').find((l) => l.toLowerCase().startsWith(`| ${name}`));
    assert.ok(line, `${name} row`);
    const c = line.split('|').slice(2, -1).map((x) => x.trim());
    const L = (x) => Number(x).toLocaleString('en-US');
    assert.deepEqual(c, [L(v.typicalAreaSqFt), Number(v.complexityFactor).toFixed(2), L(v.laborHours), L(v.mechanizedComparisonHours), String(v.scale), String(v.maxWorkers), v.elapsedMinimumDaysAtMaxCrew, L(v.annualUpkeepHoursF22C)], `${name} row figures`);
  }
  assert.match(f22, /facility-specific unit conversions/);
});

test('materials and equipment come from existing records; absent categories are reported as gaps, not invented', () => {
  assert.equal(m.toolTermHits.scaffold, 0);
  assert.equal(m.toolTermHits.hoist, 0);
  assert.ok(m.toolTermHits.hammer > 0);
  for (const row of Object.values(m.facilities)) {
    assert.ok(row.existingMaterialIds.every((id) => /^MAT-\d{3}$/.test(id)));
    assert.ok(row.materialGaps.length > 0);
  }
  assert.deepEqual(m.unknownMaterialIds, []);
  for (const id of ['MAT-047', 'MAT-048', 'MAT-035', 'MAT-018', 'MAT-006']) assert.ok(doc.includes(id), id);
  assert.match(doc, /Gaps \(not invented here\)/);
  assert.match(doc, /Ownership of tools confers no competency/);
});
