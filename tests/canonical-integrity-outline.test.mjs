import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';

const outline = readFileSync('Publications/Players-Handbook/00-OUTLINE.md', 'utf8');
const reg = readFileSync('Development/Audits/PHB-OUTLINE-RECONCILIATION-2026-12-06.md', 'utf8');

test('corrected rows cite an owner file that exists and a heading that is present', () => {
  const owners = [
    ['Rules/Combat-and-Health/F12-Combat.md', ['## Grappling and restraint', '## Chases', '## Reloading and ammunition', '## Rapid fire']],
    ['Rules/Combat-and-Health/F12B-Conditions-Area-Effects-and-Vehicles.md', ['## 1. Conditions', '## 2. Area effects', '## 4. Vehicle combat']],
    ['Mechanics/Combat-and-Health/F12A-Weapons-Ranges-and-Armor.md', ['## 2. Range-band modifiers', '## 5. Ammunition and reload']],
    ['Mechanics/Combat-and-Health/F13-Damage-Injuries-and-Recovery.md', ['## Poison, toxins, and illness']],
    ['Mechanics/Travel-and-Survival/F19B-Travel-Speed-and-Exertion-Calibration.md', ['## 2. Pace and exertion']],
    ['Rules/World-Systems/F19A-Mounts-and-Animal-Travel.md', ['# F19A']],
    ['Mechanics/Crafting-and-Construction/F21-Crafting-and-Manufacturing.md', ['workmanship']],
  ];
  for (const [f, heads] of owners) {
    assert.ok(existsSync(f), f);
    const t = readFileSync(f, 'utf8');
    for (const h of heads) assert.ok(t.includes(h), `${f} lacks "${h}"`);
  }
});

test('no corrected row still says DESIGN NEEDED', () => {
  for (const id of ['12.7', '12.14', '12.15', '12.16', '12.17', '12.18', '12.19', '13.14']) {
    const line = outline.split('\n').find((l) => l.startsWith(`| ${id} |`));
    assert.ok(line && !/DESIGN NEEDED/.test(line), id);
  }
});

test('every row still marked DESIGN NEEDED or PARTIAL is accounted for in the register', () => {
  const open = outline.split('\n').filter((l) => /^\| \d+\.\d+ \|/.test(l) && /DESIGN NEEDED|PARTIAL/.test(l)).map((l) => l.split(' | ')[0].replace('| ', ''));
  assert.ok(open.length > 0);
  for (const id of open) assert.ok(new RegExp(`\\| ${id.replace('.', '\\.')} \\|`).test(reg), `row ${id} missing from register`);
});

test('register states its class counts', () => {
  assert.match(reg, /Stale outline statuses corrected: 12 topics/);
  assert.match(reg, /No rule or number was changed/);
});
