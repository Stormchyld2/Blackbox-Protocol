import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/size_class_reconcile.py'], { encoding: 'utf8' }));
const c = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/construction_crew.py'], { encoding: 'utf8' }));
const doc = readFileSync('Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md', 'utf8');
const notes = readFileSync('Development/DESIGN-NOTES.md', 'utf8');
const gap = readFileSync('Development/GAP-REGISTER.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const sec = doc.split('### 6.5a')[1];
const fmt = (x) => Number(x).toLocaleString('en-US');

test('the generic 7.4 classes are unchanged (read from the approved text)', () => {
  const line = notes.split('\n').find((l) => l.startsWith('- *Construction (F22).*'));
  assert.ok(line.includes('Small (shed, latrine) 40 labor hours, max crew 2; Medium (cabin, workshop) 400 h, crew 6; Large (clinic, barn) 2,000 h, crew 12; Major (water system, defensive wall) 8,000+ h, crew 30.'));
  assert.deepEqual(Object.fromEntries(Object.entries(m.generic).map(([k, v]) => [k, [v.hours, v.crew, v.openEnded]])), { Small: [40, 2, false], Medium: [400, 6, false], Large: [2000, 12, false], Major: [8000, 30, true] });
  assert.ok(gap.includes(line.slice(2)), 'the gap register copy is identical');
});

test('the approved F22D named-facility values are unchanged (all 14 rows)', () => {
  const expect = { 'shelter hut': [225, 4], 'small dwelling': [800, 6], 'family house': [2000, 8], 'granary or storage': [900, 6], barn: [3000, 8], workshop: [2000, 8], office: [1600, 8],
    'kitchen or restaurant': [3600, 12], clinic: [4500, 12], school: [3750, 12], warehouse: [4500, 12], 'community hall or headquarters': [5000, 12], 'multi-unit residence': [9600, 20], 'industrial hall': [18000, 20] };
  assert.deepEqual(Object.keys(c.facilities), Object.keys(expect));
  for (const [k, [h, w]] of Object.entries(expect)) {
    assert.equal(c.facilities[k]['Dead Zone'].hours, String(h), k);
    assert.equal(c.facilities[k].crewMax, w, k);
  }
});

test('reconciliation arithmetic is verified independently and named facilities resolve to F22D', () => {
  const exp = { clinic: [2000, 4500, 2500, '125.0'], workshop: [400, 2000, 1600, '400.0'], barn: [2000, 3000, 1000, '50.0'], latrine: [40, 24, -16, '-40.0'] };
  assert.deepEqual(m.named.map((r) => r.facility).sort(), Object.keys(exp).sort());
  for (const r of m.named) {
    const [g, f, d, pc] = exp[r.facility];
    assert.equal(r.genericHours, g);
    assert.equal(Number(r.f22dHours), f);
    assert.equal(Number(r.diff), d);
    assert.equal(((f - g) / g * 100).toFixed(1), pc);
    assert.equal(r.pct, pc);
  }
  assert.equal(m.named.find((r) => r.facility === 'clinic').f22dHours, c.facilities.clinic['Dead Zone'].hours);
  assert.equal(m.named.find((r) => r.facility === 'workshop').f22dHours, c.facilities.workshop['Dead Zone'].hours);
  assert.deepEqual(m.unmapped.map((u) => u.structure).sort(), ['cabin', 'defensive wall', 'shed', 'water system']);
  assert.equal(m.ladderMaxWorkers, 20);
});

test('the generic classes stay available for unmapped structures and no era factor is applied to them', () => {
  for (const u of m.unmapped) assert.ok(Number.isInteger(u.genericHours));
  assert.deepEqual(m.unmapped.map((u) => u.genericHours).sort((a, b) => a - b), [40, 400, 8000, 8000]);
  assert.deepEqual(m.eraFactor, { Core: '0.41', 'Signal Lost': '0.70', 'Dead Zone': '1.00' });
  assert.match(sec, /no factor is applied to them here/);
  assert.match(sec, /does not reproduce the generic values in any single era/);
  const clinic = m.named.find((r) => r.facility === 'clinic');
  assert.deepEqual(clinic.eraHours, { Core: '1845', 'Signal Lost': '3150', 'Dead Zone': '4500' });
  assert.equal(clinic.eraPct.Core, '-7.8');
  assert.equal(m.named.find((r) => r.facility === 'workshop').eraPct.Core, '105.0');
});

test('the written precedence, tables and decision equal the tool output', () => {
  assert.match(sec, /1\. The approved F22D named-facility mapping\. 2\. Applicable approved structure-specific rules[^\n]*3\. The generic 7\.4 size class when no authoritative mapping exists/);
  assert.match(sec, /F22D is confirmed as the authoritative source for named-facility construction requirements/);
  assert.match(sec, /No source contradicts the precedence below/);
  assert.match(sec, /F21 and F22 state only that F21 governs project requirements, labor and completion and do not mention F22D/);
  for (const r of m.named) {
    const sign = (v) => (v > 0 ? '+' : v < 0 ? '−' : '') + fmt(Math.abs(v));
    const row = `| ${r.facility} | ${r.f22dRow} | ${r.class} | ${fmt(r.genericHours)} | ${fmt(r.f22dHours)} | ${sign(Number(r.diff))} | ${(Number(r.pct) > 0 ? '+' : '−') + Math.abs(Number(r.pct)).toFixed(1)}% |`;
    assert.ok(sec.includes(row), row);
  }
  for (const u of m.unmapped) assert.ok(sec.includes(`| ${u.structure} | ${u.class} | ${fmt(u.genericHours)}${u.openEnded ? '+' : ''} | ${u.genericCrew} | ${u.reason} |`), u.structure);
  assert.match(sec, /crew of 30 against a ladder maximum of 20/);
});

test('DR-09 and findings RF-44 to RF-48 are recorded with their classes', () => {
  assert.match(reg, /DR-09[^\n]*Author decision: approved 2026-12-09, Option B[^\n]*not fully reconciled or publication-ready/);
  const B = /Blocking \(property chapters\); does not block the DR-09 precedence approval \|$/, N = /Nonblocking, deferred \|$/;
  const C = /Closed \(D2, 2026-12-09\) \|$/;
  const cls = { 44: C, 45: C, 46: /Closed \(G2, 2026-12-10\) \|$/, 47: /Closed \(D2, 2026-12-09\) \|$/, 48: /Closed \(M2, 2026-12-10\) \|$/ };
  for (const [n, re] of Object.entries(cls)) {
    const row = rf.split('\n').find((l) => l.startsWith(`| RF-${n} |`));
    assert.ok(row, n);
    assert.match(row, re);
    assert.match(row, /unresolved for final publication review/);
  }
  assert.equal(rf.split('\n').filter((l) => /^\| RF-(10[7-9]|1[1-9][0-9]) /.test(l)).length, 0);
});
