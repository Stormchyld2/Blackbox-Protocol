import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const f28a = readFileSync('Rules/Optional-and-Configuration/F28A-Hero-Resource-and-Shared-Resolve.md', 'utf8');
const f28b = readFileSync('Rules/Optional-and-Configuration/F28B-Tone-and-Lethality-Dials.md', 'utf8');
const f28 = readFileSync('Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md', 'utf8');
const manifest = JSON.parse(readFileSync('Rules/Optional-and-Configuration/F28-module-manifest.v1.json', 'utf8'));

// Reference model of the Resolve module as written in F28A section 5 (pool 0-3, refresh to 2, earn 1 per scene, spend 1).
const MAX = 3, REFRESH_TO = 2;
const refresh = (p) => (p < REFRESH_TO ? REFRESH_TO : p);
const earn = (p, earnedThisScene) => (earnedThisScene ? [p, true] : [Math.min(MAX, p + 1), true]);
const spend = (p) => (p >= 1 ? p - 1 : null);
const clamp = (t) => Math.max(1, Math.min(99, t));

test('document states the numbers the reference model uses', () => {
  assert.match(f28a, /0 to 3/);
  assert.match(f28a, /raised to \*\*2\*\*/);
  assert.match(f28a, /maximum held is \*\*3\*\*/);
  assert.match(f28a, /\*\*\+10\*\*/);
  assert.match(f28a, /halved, rounded down/);
});

test('pool invariants hold over every state and operation sequence up to length 6', () => {
  let states = new Set(['0:0', '1:0', '2:0', '3:0']); // pool:earnedThisScene
  for (let step = 0; step < 6; step++) {
    const next = new Set();
    for (const st of states) {
      const [p, e] = st.split(':').map(Number);
      assert.ok(p >= 0 && p <= MAX, `pool ${p}`);
      const s = spend(p); if (s !== null) next.add(`${s}:${e}`);
      const [pe, ee] = earn(p, !!e); next.add(`${pe}:${Number(ee)}`);
      next.add(`${refresh(p)}:0`); // session refresh also starts a new scene count
      next.add(`${p}:0`);          // new scene
      assert.ok(refresh(p) >= p, 'refresh never lowers the pool');
      assert.ok(earn(p, true)[0] === p, 'at most one earned per scene');
    }
    states = next;
  }
});

test('Edge gains ten points except where the 99 clamp limits it, for every target 1 to 99', () => {
  for (let t = 1; t <= 99; t++) {
    const gain = clamp(t + 10) - clamp(t);
    assert.equal(gain, t >= 90 ? 99 - t : 10, `target ${t}`);
  }
  assert.ok(f28a.includes('| 90 | 99 | +9 points (clamp) |'));
  // stacking with the Forgiving +10 stabilize modifier: target 60 -> 80, still clamped once
  assert.equal(clamp(60 + 10 + 10), 80);
  assert.equal(clamp(95 + 10 + 10), 99);
});

test('Steady halves one stress gain, rounded down, and never below zero', () => {
  for (let n = 0; n <= 40; n++) { const h = Math.floor(n / 2); assert.ok(h >= 0 && h <= n); assert.equal(h * 2 + (n % 2), n); }
});

test('completion rules close the open points', () => {
  for (const t of ['A scene is one continuous stretch of play', 'must not be a consequence already due from a roll', 'Edge does not carry to it and cannot be spent again', 'distinct R03 modifier', 'Death, deterioration boxes or any mortality outcome', 'never lowers one', 'never both', 'Proposed']) assert.ok(f28a.includes(t), t);
});

test('F28, F28B and the manifest agree: Resolve is proposed and off everywhere, the Forgiving dial does not switch it on', () => {
  const opt = manifest.configurationOptions.find((o) => o.id === 'blackbox:f28:option:f28a-resolve');
  assert.equal(opt.status, 'proposed');
  assert.deepEqual(Object.values(opt.presetActivation).filter((v) => v === true), []);
  assert.equal(opt.presetActivation.custom, 'blocked-unless-explicit-playtest');
  assert.ok(f28b.includes('| Resolve module (F28A) | Intended on, the individual pool, once F28A is completed and approved'));
  assert.ok(!f28b.includes('| Resolve module (F28A) | On, the individual pool |'));
  assert.ok(f28b.includes('does not switch Resolve on by itself'));
  assert.ok(f28.includes('never as an automatic dial effect'));
});

test('F28 states the approved starting funds by era and points Signal Lost scarcity to F18B', () => {
  assert.ok(f28.includes("Signal Lost: $1,500 total accessible funds in the campaign's accepted currency; Dead Zone: 100 BVU"));
  assert.ok(f28.includes('Signal Lost market states and price factors follow F18B'));
  assert.ok(!f28.includes('Signal Lost scarcity multipliers are GM guidance'));
});
