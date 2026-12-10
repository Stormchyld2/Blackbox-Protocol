import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const rd = (p) => readFileSync(p, 'utf8');
const F22D = 'Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md';
const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
const row = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} |`));

test('M2 RF-03/RF-48: F21, F22, F22A and the gap register point to F22D for named facilities (DR-09)', () => {
  for (const p of ['Mechanics/Crafting-and-Construction/F21-Crafting-and-Manufacturing.md', 'Mechanics/Crafting-and-Construction/F22-Construction-and-Settlements.md', 'Rules/World-Systems/F22A-Property-and-Headquarters.md']) {
    const t = rd(p);
    assert.ok(t.includes(F22D) && /DR-09/.test(t) && /DESIGN-NOTES 7\.4/.test(t), p);
  }
  assert.match(rd('Development/GAP-REGISTER.md'), /for a named facility F22D governs \(author decision DR-09\)/);
  assert.match(rd(F22D), /F22D is confirmed as the authoritative source for named-facility construction requirements/);
});

test('M2 RF-55: water and power lead competencies in F22F carry the identifiers decided in F22D 6.4 and D1', () => {
  const f = rd('Rules/World-Systems/F22F-Facility-Service-Capacity.md');
  assert.match(f, /G-043 Plumbing fundamentals, or DZ-G-051 for a lined hand-dug well/);
  assert.match(f, /G-071 Electrical fundamentals, SL-G-011 in Signal Lost temporary installations, DZ-G-047 in the Dead Zone/);
  const d = rd(F22D);
  assert.match(d, /\| hand-dug well, lined \|[^\n]*G-043 or DZ-G-051/);
  assert.match(d, /\| small power installation \|[^\n]*G-071 or DZ-G-047 \(Dead Zone\) or SL-G-011 \(Signal Lost, temporary power\)/);
  assert.match(row('RF-55'), /remain generic phrases with no established identifier/);
  assert.match(row('RF-55'), /Nonblocking, deferred \|$/);
});

test('M2 RF-65/RF-67: the F22G statements that close them exist and no value changed', () => {
  const g = rd('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md');
  assert.match(g, /\*\*Separate from the 266 days\.\*\* The 21\.7 paid days a month convert monthly pay to a daily figure/);
  assert.match(g, /\*\*Rounding\.\*\* Cents, halves up \(as F18C\)\. No value changes\./);
  assert.match(g, /\| I \| 101\.38 \|\n\| II \| 119\.82 \|\n\| III \| 172\.81 \|\n\| IV \| 264\.98 \|\n\| V \| 414\.75 \|/);
});

test('M2 register: four rows closed by M2, RF-55 narrowed, the other wage findings stay open', () => {
  for (const id of ['RF-03', 'RF-48', 'RF-65', 'RF-67']) assert.match(row(id), /Closed \(M2, 2026-12-10\) \|$/);
  for (const id of ['RF-27', 'RF-66', 'RF-71', 'RF-72', 'RF-74']) assert.match(row(id), /Nonblocking, deferred \|$/);
});
