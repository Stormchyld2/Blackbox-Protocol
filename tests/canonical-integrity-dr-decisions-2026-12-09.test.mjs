import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const rd = (p) => readFileSync(p, 'utf8');
const fam = JSON.parse(rd('Mechanics/Crafting-and-Construction/CONSTRUCTION-MATERIALS-FAMILIES.proposed.json'));
const mats = rd('Mechanics/Crafting-and-Construction/CRAFTING-MATERIALS-AND-DISCIPLINES.json');
const f22h = rd('Mechanics/Crafting-and-Construction/F22H-Construction-Materials-and-Equipment.md');
const f17c = rd('Rules/World-Systems/F17C-Dead-Zone-Local-Candidates.md');
const f18c = rd('Rules/World-Systems/F18C-Signal-Lost-Market-Procedure.md');
const reg = rd('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md');
const ver = rd('Development/Audits/O080-KIT-VERIFICATION-2026-12-09.md');
const cat = rd('World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md');
const inv = JSON.parse(rd('World/Equipment-and-Commerce/STARTING-INVENTORIES.json'));
const row = (n) => reg.split('\n').find((l) => l.startsWith(`| DR-${n} |`));

test('DR-14: 17 forms, units and packages are complete and conflict with nothing; prices are held', () => {
  assert.equal(fam.forms.length, 17);
  fam.forms.forEach((f, i) => {
    assert.equal(f.id, 'MAT-' + String(86 + i).padStart(3, '0'));
    assert.ok(!mats.includes(`"${f.id}"`), f.id + ' collides with the approved materials file');
    assert.ok(f.tradeUnit && f.unitDefinition, f.id);
    assert.ok(f.bulkPackageTradeUnits >= 1 && f.smallCraftingPackageTradeUnits >= 1, f.id);
    assert.equal(f.status, 'proposed');
  });
  assert.equal(new Set(fam.forms.map((f) => f.id)).size, 17);
  assert.equal(fam.universalMassConversion, false);
  assert.equal(fam.corePriceSet, false);
  assert.match(f22h, /## 8\. Decision of 2026-12-09 \(DR-14\)/);
  assert.match(f22h, /\*\*Held, not approved:\*\* every price and valuation/);
  assert.match(f22h, /No price was invented/);
});

test('DR-17: the approved 60.12 BVU Option A cannot be applied because the composition duplicates existing records', () => {
  const k = inv.byOccupation['O-080'];
  assert.deepEqual(k.items, ['EQ-072', 'EQ-026', 'EQ-087', 'EQ-055', 'EQ-060', 'EQ-065', 'EQ-064', 'EQ-045']);
  assert.ok(!k.items.includes('EQ-146'));
  assert.ok(!cat.includes('EQ-146'));
  assert.match(cat, /\| EQ-057 \| Bandage and dressing set/);
  assert.match(cat, /\| EQ-058 \| Antiseptic and wound-care set/);
  assert.match(cat, /\| EQ-045 \| Rope 15 m/);
  for (const w of ['halter', 'hoof', 'drench', 'twitch']) assert.ok(!new RegExp(w, 'i').test(cat), w);
  assert.equal(52 + 8 * 5 / 8, 57);
  assert.ok(Math.abs(52 + 9 * 5 / 8 - 57.625) < 1e-9);
  assert.match(ver, /\*\*Nothing is applied\.\*\*/);
  assert.match(ver, /cannot be applied as approved/);
  assert.match(row(17), /\*\*pending\*\* \(O080-KIT-VERIFICATION-2026-12-09\.md\); nothing applied/);
});

test('DR-18 and DR-20: approval limited to what was authorized', () => {
  assert.match(f17c, /## 8\. Decision of 2026-12-09 \(DR-18\)/);
  assert.match(f17c, /approved the approach \*\*in principle\*\*/);
  assert.match(f17c, /Approval is not promotion/);
  assert.match(f18c, /## Decision of 2026-12-09 \(DR-20\)/);
  assert.match(f18c, /x0\.75, x1\.00, x1\.25, x1\.50 and x2\.00 plus Unavailable, and the 75% merchant buy rate/);
  assert.match(f18c, /\*\*Provisional, not mandatory:\*\*/);
  assert.match(f18c, /No threshold or percentage was converted into a mandatory rule/);
  assert.match(f18c, /Prices, funds and wages stay in dollars/);
});

test('decision register records every DR-14 to DR-24 decision', () => {
  for (let n = 14; n <= 24; n++) {
    assert.match(row(n), /Author decision 2026-12-09/, `DR-${n}`);
    assert.equal(row(n).split('|').length, 8, `DR-${n}`);
  }
  for (const n of [15, 16, 19, 21, 22, 23, 24]) assert.match(row(n), /confirmed provisional/, `DR-${n}`);
});
