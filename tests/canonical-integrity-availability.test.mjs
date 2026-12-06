// Owner ruling 2026-12-06: the availability legend and per-era access procedure are owned by
// Rules/World-Systems/F17A-Availability-Codes-and-Era-Access.md. EQUIPMENT-CATALOGUE.md keeps a
// provenance copy. This test fails if the two copies drift, and checks the catalogue-authority split.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';

const rule = fs.readFileSync('Rules/World-Systems/F17A-Availability-Codes-and-Era-Access.md', 'utf8');
const cat = fs.readFileSync('World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md', 'utf8');
const section = (t, start) => {
  const lines = t.split('\n'); const i = lines.findIndex((l) => l.startsWith(start));
  assert.ok(i >= 0, `missing ${start}`);
  let j = i + 1; while (j < lines.length && !/^#{2,3} /.test(lines[j])) j++;
  return lines.slice(i, j).join('\n').trim();
};

test('availability legend is identical in the rule owner and the catalogue copy', () => {
  assert.equal(section(rule, '## Availability codes'), section(cat, '## Availability codes'));
  assert.match(section(rule, '## Availability codes'), /C Common, R Restricted.*Ra Rare, U Unavailable/s);
});

test('per-era access procedure is identical in the rule owner and the catalogue copy', () => {
  const h = '### Restricted-equipment access across all three eras';
  assert.equal(section(rule, h), section(cat, h));
});

test('only the two inventory catalogues are classified authoritative; the equipment reference is not an inventory catalogue', () => {
  const idx = fs.readFileSync('World/Equipment-and-Commerce/CATALOGUE-AUTHORITY-INDEX.md', 'utf8');
  assert.match(idx, /Authoritative \(exactly two\)/);
  assert.match(idx, /EQUIPMENT-CATALOGUE\.md`[^\n]*It is \*\*not\*\* an authoritative inventory catalogue/);
  assert.match(cat, /Not an inventory catalogue/);
});
