import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const t = readFileSync('Publications/Quick-Start-Rules/Manuscript/THE-LATE-RETURN.md', 'utf8');

function bands(target) {
  const e = Math.floor(target / 5), s = Math.floor(target / 2);
  return { exceptional: `02–${e}`, strong: `${e + 1}–${s}`, standard: `${s + 1}–${target}`, failure: `${target + 1}–99` };
}

test('tutorial roll table matches the R01/R06 degree thresholds for targets 55 and 50', () => {
  const row = (name) => t.split('\n').find((l) => l.startsWith(`| ${name} |`)).split('|').map((c) => c.trim());
  for (const [i, target] of [[2, 55], [3, 50]]) {
    const b = bands(target);
    assert.equal(row('Critical success')[i], '01');
    assert.equal(row('Exceptional')[i], b.exceptional);
    assert.equal(row('Strong')[i], b.strong);
    assert.equal(row('Standard success')[i], b.standard);
    assert.equal(row('Failure')[i], b.failure);
    assert.equal(row('Critical failure')[i], '100');
  }
});

test('tutorial optional D20 bands match R04', () => {
  const r04 = readFileSync('Rules/Foundation/R01-R06-CORE-RESOLUTION.md', 'utf8');
  assert.match(r04, /1–3 major complication 15%; 4–7 minor 20%; 8–17 neutral 50%; 18–20 opportunity 15%/);
  for (const band of ['| 1–3 |', '| 4–7 |', '| 8–17 |', '| 18–20 |']) assert.ok(t.includes(band), band);
});

test('tutorial targets are stated and no rule codes appear in player text', () => {
  assert.match(t, /Research 55 and Persuasion 50/);
  const player = t.split('## Production notes')[0];
  assert.doesNotMatch(player, /\b(F07|F10|F15|F36|R01|R03|R04)\b/);
});

test('tutorial states it is optional and not a prerequisite for Zero Day', () => {
  assert.match(t, /You do not need it to play Zero Day/);
});
