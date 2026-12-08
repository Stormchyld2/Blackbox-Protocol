import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/construction_crew.py'], { encoding: 'utf8' }));
const doc = readFileSync('Mechanics/Crafting-and-Construction/F22D-Construction-Scale-Extension-and-Facility-Mapping.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const py = (code) => execFileSync('python3', ['-I', '-c', `import sys;sys.path.insert(0,'tools/integrity');import construction_crew as c;${code}`], { encoding: 'utf8' }).trim();

test('default composition totals 100% and the approved results reproduce', () => {
  const s = Object.values(m.crewShares).map(Number).reduce((a, b) => a + b, 0);
  assert.equal(Math.round(s * 100), 100);
  assert.deepEqual(m.crewShares, { lead: '0.15', skilled: '0.35', labor: '0.50' });
  assert.deepEqual(m.blendedWagePerDay, { 1: '2.50', 2: '2.65', 3: '3.30', 4: '4.45', 5: '6.10' });
  assert.equal(m.familyHouseDeadZone.mixedCrewBVU, '1525');
  assert.equal(m.familyHouseSpecialistUpperBound, '3000');
  assert.equal(m.workedExamples.defaultFamilyHouse.bvu, '1525');
});

test('the general formula matches the default and calculates alternatives from the approved wages', () => {
  assert.equal(py("print([str(c.crew_wage(l)) == str(c.blended_wage(l)) for l in range(1,6)])"), '[True, True, True, True, True]');
  assert.equal(m.workedExamples.alternativeThirtyThirtyForty.wagePerDay, '7.20');
  assert.equal(m.workedExamples.alternativeThirtyThirtyForty.bvu, '1800');
  assert.equal(m.workedExamples.boundaryAllLead.bvu, '3000');
  assert.equal(m.workedExamples.boundaryNoLead.wagePerDay, '5.50');
  assert.equal(m.workedExamples.boundaryNoLead.bvu, '1375');
});

test('undefined compositions are rejected, not repaired', () => {
  for (const s of ["{'lead':'0.5','skilled':'0.5','labor':'0.5'}", "{'lead':'-0.1','skilled':'0.6','labor':'0.5'}", "{'lead':'1','skilled':'0'}", "{'lead':'0.5','skilled':'0.4','labor':'0.1','x':'0'}"]) {
    assert.throws(() => py(`c.crew_wage(5, ${s})`), /Command failed/);
  }
  assert.throws(() => py('c.crew_wage(6)'), /Command failed/);
});

test('the wage inversion is recorded as a table fact and as finding RF-32', () => {
  assert.deepEqual(m.wageInversion['1'], { lead: '2', skilled: '2', labor: '3', laborAboveLead: true, laborAboveSkilled: true });
  assert.deepEqual(m.wageInversion['2'], { lead: '3', skilled: '2', labor: '3', laborAboveLead: false, laborAboveSkilled: true });
  assert.match(doc, /adjustable default\*\* \(author decision DR-06, 2026-12-08\)/);
  assert.match(doc, /Recorded finding RF-32 \(unresolved; not a decision that the table is wrong\)/);
  assert.match(doc, /No economic explanation is assumed and it is not assumed to be intentional/);
  assert.match(doc, /No wage floor, new wage or balancing change is made/);
  assert.match(doc, /whether the inversion is intentional, economically justified, or caused by inconsistent source tables/);
  assert.match(doc, /the default 15\/35\/50 gives 1\.8 \+ 2\.8 \+ 1\.5 = 6\.10 BVU a day and \*\*1,525 BVU\*\*/);
  assert.match(doc, /A non-default 30\/30\/40 gives 3\.6 \+ 2\.4 \+ 1\.2 = 7\.20 BVU a day and \*\*1,800 BVU\*\*/);
  assert.match(doc, /100% lead gives 12\.00 a day and 3,000 BVU[^\n]*1,375 BVU/);
  assert.match(doc, /legality is \*\*undefined\*\*/);
  assert.match(reg, /DR-06[^\n]*Author decision: approved 2026-12-08, Option B[^\n]*not fully reconciled or publication-ready/);
  assert.match(rf, /RF-32[^\n]*wage inversion[^\n]*unresolved for publication readiness[^\n]*Nonblocking, deferred \|/);
});
