import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/construction_crew.py'], { encoding: 'utf8' }));
const doc = readFileSync('Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const comp = readFileSync('Development/Audits/COMPETENCY-SUBSTANTIVE-REVIEW-REGISTER-2026-11-26.md', 'utf8');
const mats = readFileSync('Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json', 'utf8');
const f22h = readFileSync('Mechanics/Crafting-and-Construction/F22H-Construction-Materials-and-Equipment.md', 'utf8');

// the eight approved-as-defaults rates, written independently of the tool: [unit, rate, example quantity, lead competency, level]
const EXPECT = {
  'hand-dug well, lined': [10, 40, 'G-043 or DZ-G-051', 3],
  'water distribution, trenched': [0.6, 500, 'G-043', 3],
  'latrine pit and shelter': [24, 1, 'G-041', 2],
  'septic or sanitation system': [80, 1, 'G-043', 4],
  'small power installation': [40, 3, 'G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power)', 4],
  'power wiring run': [0.1, 300, 'G-071 or DZ-G-047 (Dead Zone) or SL-G-011 (Signal Lost, temporary power)', 3],
  'gravel track or road': [0.6, 500, 'G-050', 2],
  'post-and-rail fence': [0.3, 1000, 'G-041', 1],
};

test('all eight rates, example inputs and competency mappings are unchanged', () => {
  assert.deepEqual(Object.keys(m.infrastructure), Object.keys(EXPECT));
  for (const [k, [rate, qty, lead, lvl]] of Object.entries(EXPECT)) {
    const i = m.infrastructure[k], e = m.infrastructureExamples[k];
    assert.equal(Number(i.hoursPerUnitLowMech), rate, k);
    assert.equal(i.leadCompetency, lead, k);
    assert.equal(i.requiredLevel, lvl, k);
    assert.equal(Number(e.exampleQuantityInput), qty, k);
  }
  assert.equal(m.infrastructure['hand-dug well, lined'].hoursPerUnitLowMech, '10');
  assert.equal(m.infrastructure['post-and-rail fence'].hoursPerUnitLowMech, '0.30');
});

test('each worked example matches independent arithmetic with the approved era and site factors', () => {
  for (const [k, [rate, qty]] of Object.entries(EXPECT)) {
    const e = m.infrastructureExamples[k];
    const base = Math.round(rate * qty * 1e6) / 1e6;
    assert.equal(Number(e.baselineHours), Math.round(base), k);
    assert.equal(Number(e.Core), Math.round(base * 0.41), k);
    assert.equal(Number(e['Signal Lost']), Math.round(base * 0.7), k);
    assert.equal(Number(e['Dead Zone']), Math.round(base), k);
    assert.equal(Number(e.DeadZoneSevere), Math.round(base * 1.5), k);
    const row = `| ${k} | ${e.unit} | ${e.exampleQuantityInput} | ${e.hoursPerUnit} | ${e.baselineHours} | ${e.Core} | ${e['Signal Lost']} | ${e['Dead Zone']} | ${e.DeadZoneSevere} |`;
    assert.ok(doc.includes(row), row);
  }
  assert.match(doc, /RF-41 pipe, building wire and sanitary materials exist only as Proposed F22H records and are not approved/);
  assert.match(doc, /The quantities are example inputs only, not canonical requirements/);
  assert.match(doc, /unsourced, adjustable gameplay defaults\*\*\. They are not verified engineering or construction standards/);
});

test('the mixed-crew BVU values and the DR-06 and DR-07 results are unchanged', () => {
  const bvu = { 'hand-dug well, lined': '165', 'water distribution, trenched': '124', 'latrine pit and shelter': '8', 'septic or sanitation system': '44', 'small power installation': '67', 'power wiring run': '12', 'gravel track or road': '99', 'post-and-rail fence': '94' };
  for (const [k, v] of Object.entries(bvu)) assert.equal(m.infrastructureExamples[k].mixedCrewBVU, v, k);
  assert.equal(m.familyHouseDeadZone.mixedCrewBVU, '1525');
  assert.deepEqual(m.eraFactor, { Core: '0.41', 'Signal Lost': '0.70', 'Dead Zone': '1.00' });
});

test('every competency named in the review exists in the registry under its recorded name; mapping is not changed', () => {
  const names = { 'G-041': 'Carpentry', 'G-043': 'Plumbing fundamentals', 'G-050': 'Site measurement', 'G-071': 'Electrical fundamentals', 'G-073': 'Solar power fundamentals', 'G-074': 'Generator operation',
    'DZ-G-019': 'Manual well maintenance', 'DZ-G-021': 'Community wastewater management', 'DZ-G-022': 'Composting sanitation', 'DZ-G-047': 'Low-power electrical distribution', 'DZ-G-053': 'Community road maintenance', 'SL-G-011': 'Temporary power distribution' };
  for (const [id, n] of Object.entries(names)) assert.ok(comp.includes(`| ${id} | ${n} |`), id);
  assert.ok(mats.includes('"id": "DZ-G-051"') && mats.includes('"name": "Dry stone construction"'));
  for (const v of Object.values(m.infrastructureCompetencyReview)) for (const id of v.registryCandidates) assert.ok(id in names, id);
  assert.equal(m.infrastructureCompetencyReview['small power installation'].assessment, 'remapped (D1)');
  assert.equal(m.infrastructureCompetencyReview['power wiring run'].assessment, 'remapped (D1)');
  assert.equal(m.infrastructureCompetencyReview['hand-dug well, lined'].leadCompetency, 'G-043 or DZ-G-051');
  for (const [k, v] of Object.entries(m.infrastructureCompetencyReview)) assert.ok(doc.includes(`| ${k} |`) && doc.includes(v.note), k);
});

test('material references are existing or Proposed records and no new material, price or quantity is introduced', () => {
  for (const id of ['MAT-050', 'MAT-049', 'MAT-001', 'MAT-016', 'MAT-048']) assert.ok(mats.includes(`"${id}"`) || readFileSync('Mechanics/Crafting-and-Construction/CONSTRUCTION-MATERIALS-FAMILIES.proposed.json', 'utf8').includes(`"${id}"`), id);
  for (const id of ['MAT-093', 'MAT-094', 'MAT-095', 'MAT-096', 'MAT-100']) assert.ok(f22h.includes(`| ${id} |`), id);
  const section = doc.split('### 6.4a')[1].split('### 6.5')[0];
  const ids = new Set(section.match(/MAT-\d{3}/g));
  assert.deepEqual([...ids].sort(), ['MAT-001', 'MAT-016', 'MAT-048', 'MAT-049', 'MAT-050', 'MAT-093', 'MAT-094', 'MAT-095', 'MAT-096', 'MAT-100']);
  assert.ok(!/\$\d/.test(section));
});

test('DR-08 and findings RF-38 to RF-43 are recorded with the required classes', () => {
  assert.match(reg, /DR-08[^\n]*Author decision: approved provisionally 2026-12-08, Option B[^\n]*not reconciled, gameplay-complete or publication-ready/);
  const cls = { 38: /Nonblocking, deferred \|$/, 39: /Closed \(D1, 2026-12-09\) \|$/, 40: /Closed \(D1, 2026-12-09\) \|$/, 41: /Nonblocking, deferred \|$/, 42: /Nonblocking, deferred \|$/, 43: /Dependent on human playtest \|$/ };
  for (const [n, re] of Object.entries(cls)) {
    const row = rf.split('\n').find((l) => l.startsWith(`| RF-${n} |`));
    assert.ok(row, n);
    assert.match(row, re);
    assert.match(row, /unresolved for final publication review/);
  }
  assert.equal(rf.split('\n').filter((l) => /^\| RF-(10[2-9]|1[1-9][0-9]) /.test(l)).length, 0);
});
