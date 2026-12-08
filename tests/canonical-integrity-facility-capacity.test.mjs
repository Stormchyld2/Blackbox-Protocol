import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/facility_capacity.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F22F-Facility-Service-Capacity.md', 'utf8');
const notes = readFileSync('Development/DESIGN-NOTES.md', 'utf8');

test('universal one-unit rule is rejected and the F22 min rule is kept', () => {
  assert.equal(m.universalOneUnitRuleRejected, true);
  assert.match(m.formula, /min\(installed x condition x operating-time, staffing-supported, input-supported\)/);
  assert.match(doc, /Status: \*\*Proposed \(P\), not canonical\.\*\*/);
  assert.match(doc, /A new room, bed or machine adds installed capacity only/);
  assert.match(doc, /\*\*operational = min\(installed × condition × operating time, staffing-supported, input-supported\); 0 if a needed utility is absent\.\*\*/);
  assert.match(notes, /One unit meets one day's need of 10 people for water, sanitation or food distribution/);
});

test('ten functions with distinct units and the F22A clinic example reproduces', () => {
  assert.equal(Object.keys(m.functions).length, 10);
  assert.equal(m.scenarios.clinicF22AExample.installed, '10');
  assert.equal(m.scenarios.clinicF22AExample.operational, '4');
  assert.equal(m.scenarios.clinicDegraded.operational, '5');
  assert.equal(m.scenarios.clinicNoUtility.operational, '0');
  assert.equal(m.scenarios.kitchenHalfHours.operational, '6');
  assert.equal(m.scenarios.workshopTwoWorkers.operational, '2');
  assert.equal(m.conditionFactors.degraded, '0.5');
});

test('every mapped facility has at least one function and a minimum of one unit', () => {
  assert.equal(Object.keys(m.facilities).length, 14);
  for (const f of Object.values(m.facilities)) {
    assert.ok(Object.keys(f.functions).length >= 1);
    for (const x of Object.values(f.functions)) assert.ok(Number(x.installedUnits) >= 1);
  }
  assert.equal(m.facilities['shelter hut'].functions.residential.installedUnits, '1');
  assert.equal(m.facilities['multi-unit residence'].functions.residential.installedUnits, '24');
  assert.equal(m.infrastructure['hand-dug well, lined'].installedUnits, '5');
});
