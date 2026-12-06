import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const doc = readFileSync('Development/Audits/CONDITION-FUNCTIONAL-COVERAGE-2026-12-06.md', 'utf8');
const read = (p) => readFileSync(p, 'utf8');
const F = {
  F13: 'Mechanics/Combat-and-Health/F13-Damage-Injuries-and-Recovery.md',
  F14: 'Mechanics/Combat-and-Health/F14-Psychological-Mechanics.md',
  F19C: 'Rules/World-Systems/F19C-Core-Environmental-Hazards.md',
  F20: 'Rules/World-Systems/F20-Survival-and-Resources.md',
  F20A: 'Mechanics/Travel-and-Survival/F20A-Disease-Catalogue.md',
  F28B: 'Rules/Optional-and-Configuration/F28B-Tone-and-Lethality-Dials.md',
  GM04: 'Resources/GM-Support/GM-04-STRESS-AND-PSYCHOLOGICAL-PRESSURE-REFERENCE.md',
  DN: 'Development/DESIGN-NOTES.md',
};
const heads = (t) => t.split('\n').filter((l) => /^#{1,4} /.test(l)).map((l) => l.replace(/^#+ /, ''));

test('every quoted section heading in the matrix exists in its owner file', () => {
  const owners = [
    ['F13', ['Health and injury', 'Zero HP and deterioration', 'Saving a fallen teammate (existing stabilization rules)', 'Falls and environmental harm (D20 conversion)', 'Poison, toxins, and illness (D100 resistance; D20 harm)', 'Recovery', 'Stamina and fatigue', 'Modes and records']],
    ['F14', ['Pressure and resilience', 'Bands and functional effects', 'Recovery and support', 'Persistent conditions and safety']],
    ['F19C', ['Procedure (P)']],
    ['F20', ['Current deprivation reference (2026-11-30 balance revision)']],
  ];
  for (const [k, hs] of owners) {
    const have = heads(read(F[k]));
    for (const h of hs) assert.ok(have.includes(h), `${k}: ${h}`);
    for (const h of hs) assert.ok(doc.includes(h) || doc.includes(h.replace(/ \([^)]*\)$/, '')), `matrix cites ${h}`);
  }
});

test('the rules the matrix relies on are stated in the owner files', () => {
  const f13 = read(F.F13), dn = read(F.DN), f14 = read(F.F14), f28b = read(F.F28B), f20 = read(F.F20);
  assert.match(f13, /minor1, moderate3, severe7, critical14|1 per ?24 ?h/i);
  assert.match(dn, /moderate -10 to directly affected tasks, severe -20, critical -30/);
  assert.match(dn, /three abstract deterioration boxes/);
  assert.match(dn, /Across settings use same checks and rates/);
  assert.match(dn, /No additional D20 pressure die/);
  assert.match(f14, /Safe eligible quiet hour reduces ?5/);
  assert.match(f28b, /Stress is never made permanent/);
  assert.match(f20, /Deprivation|deprivation/);
});

test('the matrix covers all nine required functions and names a status record', () => {
  for (const fn of ['Physical injury and severity', 'Psychological stress and resilience', 'Environmental exposure', 'Deprivation', 'Progressive deterioration', 'Stabilization', 'Treatment and recovery', 'Incapacitation', 'Era-specific consequences']) {
    assert.ok(doc.includes(`| ${fn} |`), fn);
  }
  assert.match(doc, /HP plus the most consequential unresolved condition/);
  assert.match(doc, /retired as a standalone named mechanic/);
});

test('glossary and gap register state the retirement', () => {
  assert.match(read('Rules/GLOSSARY-AND-RULES-INDEX.md'), /Condition Rating is a \*\*retired term\*\*/);
  assert.match(read('Development/GAP-REGISTER.md'), /Closed 2026-12-06 \(N-011\)/);
});
