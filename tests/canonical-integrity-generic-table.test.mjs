import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const f = readFileSync('Mechanics/Combat-and-Health/F12A-Weapons-Ranges-and-Armor.md', 'utf8');
const g = readFileSync('Resources/Reference/GENERIC-WEAPON-ARMOR-TABLE.md', 'utf8');
const rows = (txt, head) => {
  const s = txt.split('\n'); const i = s.findIndex((l) => l.startsWith(head));
  const out = []; for (let k = i + 2; k < s.length && s[k].startsWith('|'); k++) out.push(s[k].split('|').slice(1, -1).map((c) => c.trim()));
  return out;
};
const norm = (v) => v.replace('−', '-').replace('infeasible', 'no');

test('generic range modifiers match F12A section 2 for every class they share', () => {
  const owner = Object.fromEntries(rows(f, '| Weapon class').map((r) => [r[0], r.slice(1, 4).map(norm)]));
  const gen = Object.fromEntries(rows(g, '| Class').map((r) => [r[0], [r[2], r[3], r[4]].map(norm)]));
  const map = { Bow: 'Bow', Crossbow: 'Crossbow', PDW: 'PDW', 'Rifle or carbine': 'Rifle, carbine (all except below)',
    'Light rifle': 'Light rifle, muzzleloader', Muzzleloader: 'Light rifle, muzzleloader', Shotgun: 'Shotgun',
    'Heavy rifle': 'Heavy rifle (FW-020)', 'Support weapon': 'Support weapon', Handgun: 'Handgun, SMG', SMG: 'Handgun, SMG',
    'Unarmed': 'Unarmed and hand weapons', 'Light hand weapon (knife, hatchet, baton, club, crowbar)': 'Unarmed and hand weapons',
    'Heavy hand weapon (felling axe, machete, brush blade)': 'Unarmed and hand weapons', 'Thrown knife or hatchet': 'Thrown' };
  for (const [k, v] of Object.entries(map)) {
    const o = owner[v]; assert.ok(o, v); assert.deepEqual(gen[k], o, k);
  }
});

test('generic firearm rows agree with the F12A model statistics', () => {
  const fw = rows(f, '| ID | Model');
  const gen = Object.fromEntries(rows(g, '| Class').map((r) => [r[0], r]));
  const cls = { Handgun: 'Handgun', Rifle: 'Rifle or carbine', 'Light rifle': 'Light rifle', Shotgun: 'Shotgun', 'SMG/PDW': null,
    'Heavy rifle': 'Heavy rifle', Muzzleloader: 'Muzzleloader', Support: 'Support weapon' };
  for (const r of fw) {
    const key = cls[r[2]]; if (!key) continue;
    const gr = gen[key];
    assert.deepEqual([gr[2], gr[3], gr[4]].map(norm), [r[4], r[5], r[6]].map(norm), `${r[0]} ${key}`);
    if (r[2] !== 'Light rifle') assert.equal(gr[1], r[3].replace(' (P)', ''), `${r[0]} harm`);
  }
});

test('generic armor ratings match F12A section 7', () => {
  const o = Object.fromEntries(rows(f, '| Armor | Catalogue').map((r) => [r[0], r[2]]));
  const gen = rows(g, '| Armor |');
  assert.equal(gen.length, 6);
  for (const r of gen) assert.equal(r[1], o[r[0]], r[0]);
  assert.match(g, /capped at 3/);
});
