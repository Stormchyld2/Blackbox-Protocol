import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const r = (p) => readFileSync(new URL('../' + p, import.meta.url), 'utf8');
const F20 = r('Rules/World-Systems/F20-Survival-and-Resources.md');
const CARRY = r('Mechanics/Equipment-and-Economy/F17' + 'A-Carry-Capacity-and-Encumbrance.md');
const F19A = r('Rules/World-Systems/F19A-Mounts-and-Animal-Travel.md');
const GM09 = r('Resources/GM-Support/GM-09-SURVIVAL-AND-RESOURCES-REFERENCE.md');

test('ration mass: no mass per ration or water unit is defined, and every document points to the same rule', () => {
  assert.match(F20, /the mass of water is not defined by this rule \(the carry-capacity document section 7 item 3; RF-103\)/);
  assert.match(CARRY, /The water ration unit is the F20 planning quart \(F20 Block 5 item 7\), which derives no mass/);
  assert.match(CARRY, /\*\*No ration-unit mass is defined:\*\*/);
  assert.match(GM09, /a package counts once at its catalogue mass; no mass is derived from rations or days of supply/);
});
test('animal water: F19A units are F20 ration units drawn from the same stock, values unchanged', () => {
  assert.match(F19A, /needs \*\*4 food ration units and 4 water ration units per day\*\*/);
  assert.match(F19A, /a dog needs 1 food and 1 water; a goat or sheep 1 food and 1/);
  assert.match(F19A, /never a separate animal ledger/);
  assert.match(F19A, /observation-only finding RF-104/);
  assert.match(F19A, /Animal feed: 4 food and 4 water ration units per day for large animals \(F20 ration units drawn from the same stock/);
  assert.match(F20, /The same unit is the water unit of F19A section 6 for animals/);
  assert.match(GM09, /one US quart is one water ration unit \(planning convention, no mass/);
});
test('F20 water planning unit is unchanged: one US quart, 32 fl oz holds 1, five-gallon jug 20', () => {
  assert.match(F20, /one US quart of water is one water ration unit/);
  assert.match(F20, /a 32 fl oz bottle 1, a 16 fl oz bottle one half, a five-gallon jug 20/);
});
