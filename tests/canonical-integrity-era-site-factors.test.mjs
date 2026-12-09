import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/construction_crew.py'], { encoding: 'utf8' }));
const doc = readFileSync('Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const fmt = (s) => Number(s).toLocaleString('en-US');

test('era multipliers, site factors and curing are the approved values', () => {
  assert.deepEqual(m.eraFactor, { Core: '0.41', 'Signal Lost': '0.70', 'Dead Zone': '1.00' });
  assert.equal((0.82 / 2.0).toFixed(2), '0.41'); // independent check of the Core ratio
  assert.deepEqual(m.site, { easy: '0.90', ordinary: '1.00', difficult: '1.25', severe: '1.50' });
  assert.deepEqual(m.curingDays, { 'timber frame': 0, 'masonry or mortar': 7, earthen: 14, concrete: 28 });
  assert.equal(Math.min(...Object.values(m.site).map(Number)), 0.9);
  assert.equal(Math.max(...Object.values(m.site).map(Number)), 1.5);
});

test('the existing era table still reproduces (family house 820 / 1400 / 2000)', () => {
  const f = m.facilities['family house'];
  assert.equal(f.Core.hours, '820');
  assert.equal(f['Signal Lost'].hours, '1400');
  assert.equal(f['Dead Zone'].hours, '2000');
  assert.equal(f['Dead Zone'].mixedCrewBVU, '1525');
  assert.equal(m.facilities.workshop['Dead Zone'].elapsedDaysAtMaxCrew, '38.2');
});

test('stacking multiplies without a cap and curing never becomes labor hours', () => {
  const c = m.eraSiteComparison['family house'];
  assert.equal(c.eras.Core.sites.easy.laborHours, String(Math.round(2000 * 0.41 * 0.9)));
  assert.equal(c.eras['Dead Zone'].sites.severe.laborHours, '3000');
  assert.equal(m.stackingExtremes.min, '369');
  assert.equal(m.stackingExtremes.max, '1500');
  assert.equal(m.stackingExtremes.ratioDeadZoneSevereToCoreEasy, '4.07');
  const w = m.eraSiteComparison.workshop;
  assert.equal(w.curingDays, 7);
  for (const e of Object.values(w.eras)) for (const s of Object.values(e.sites)) {
    assert.equal(s.laborHours, c.eras[Object.keys(c.eras)[Object.values(w.eras).indexOf(e)]].sites[Object.keys(e.sites)[Object.values(e.sites).indexOf(s)]].laborHours); // same hours with and without curing
    assert.equal((Number(s.elapsedDaysAtMaxCrew) - Number(s.laborDaysAtMaxCrew)).toFixed(1), '7.0');
  }
  for (const e of Object.values(c.eras)) for (const s of Object.values(e.sites)) assert.equal(s.elapsedDaysAtMaxCrew, s.laborDaysAtMaxCrew);
});

test('the written comparison table equals the tool output', () => {
  const c = m.eraSiteComparison['family house'], w = m.eraSiteComparison.workshop;
  for (const era of ['Core', 'Signal Lost', 'Dead Zone']) for (const site of ['easy', 'ordinary', 'severe']) {
    const a = c.eras[era].sites[site], b = w.eras[era].sites[site];
    const row = `| ${era} (${c.eras[era].eraFactor}) | ${site} (${a.siteFactor}) | ${fmt(a.laborHours)} | ${a.crewMaxAtScale} (scale ${a.scale}) | ${a.laborDaysAtMaxCrew} | ${a.elapsedDaysAtMaxCrew} | ${b.elapsedDaysAtMaxCrew} |`;
    assert.ok(doc.includes(row), row);
  }
  assert.match(doc, /never\*\* added to labor hours, never paid as labor and never enters the BVU crew value of DR-06/);
  assert.match(doc, /no cap, revised multiplier or new mechanic is added|No cap, revised multiplier or new mechanic is added/);
  assert.match(doc, /not universally validated construction productivity rates/);
  assert.match(doc, /one 1969 house figure, 0\.82 h per sq ft against 2\.0, not validated against broader data/);
});

test('DR-07 and the five findings are recorded', () => {
  assert.match(reg, /DR-07[^\n]*Author decision: approved 2026-12-08, Option B[^\n]*five documented unresolved findings, not fully validated or publication-ready/);
  const kinds = { 33: /Core era factor 0\.41/, 34: /Signal Lost era factor 0\.70 has no source/, 35: /site factors[^\n]*no source/, 36: /curing durations[^\n]*no source/, 37: /without a cap/ };
  for (const [n, re] of Object.entries(kinds)) {
    const row = rf.split('\n').find((l) => l.startsWith(`| RF-${n} |`));
    assert.ok(row, n);
    assert.match(row, re);
    assert.match(row, /unresolved for final publication review/);
    assert.match(row, n === '37' ? /Dependent on human playtest \|$/ : /Nonblocking, deferred \|$/);
  }
});
