import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const r = (p) => readFileSync(new URL('../' + p, import.meta.url), 'utf8');
const F22B = r('Rules/World-Systems/F22B-Property-Acquisition-and-Operating-Costs.md');
const F20D = r('Rules/World-Systems/F20D-Dead-Zone-Household-Food-Production.md');
const F22D = r('Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md');
const F18B = r('Mechanics/Equipment-and-Economy/F18B-Cindrix-Financial-and-Purchase-Financing.md');
const REG = r('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
const cls = (id) => REG.split('\n').find((l) => l.startsWith(`| ${id} |`)).split('|').map((x) => x.trim()).at(-2);

test('A: F22B sections 1, 2 and 6 agree that real property is never financed; F18B has no category', () => {
  assert.match(F22B, /Core uses dollars; real property is never financed/);
  assert.match(F22B, /purchase for cash \(no real-property financing, section 6\)/);
  assert.match(F22B, /\(A-3\)/);
  assert.doesNotMatch(F22B, /financing only where F18B has an eligible category/);
  assert.match(F18B, /Real property has no category in this document and cannot be financed/);
});
test('B: household workers: non-working members add no days; one household record per person', () => {
  assert.match(F20D, /Everyone else is a non-working member \(RF-83\)/);
  assert.match(F20D, /add no days to any budget/);
  assert.match(F20D, /member of one household record at a time/);
  assert.match(F20D, /159\.6 productive days as field work/);
});
test('C: shed is the generic Small class (40 h, crew 2), era hours from the 6.5b table, no F22D row', () => {
  assert.match(F22D, /The shed is therefore mapped \(RF-46\)/);
  assert.match(F22D, /generic Small class, 40 base hours, crew 2/);
  assert.match(F22D, /\| Small \(shed, latrine\) \| 40 \| 16 \(3, 2\) \| 28 \(4, 2\) \| 40 \(4, 2\) \|/);
});
test('register: RF-46, RF-83 and RF-95 are closed by G2 with no value change', () => {
  for (const id of ['RF-46', 'RF-83', 'RF-95']) assert.equal(cls(id), 'Closed (G2, 2026-12-10)');
});
