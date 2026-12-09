// Mutation manifest integrity: green CI must mean the active mutations target current canonical content.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';

const muts = JSON.parse(readFileSync('tools/integrity/mutations.json', 'utf8'));

const apply = (m, t) => {
  if (m.op === 'replace' || m.op === 'json_replace') return t.replace(m.old, () => m.new);
  if (m.op === 'regex') return t.replace(new RegExp(m.old, 'u'), m.new);
  if (m.op === 'regex_all') return t.replace(new RegExp(m.old, 'gu'), m.new);
  return null;
};

test('mutation ids are unique and every entry is active, a control or a documented retirement', () => {
  const ids = muts.map((m) => m.id);
  assert.equal(new Set(ids).size, ids.length);
  for (const m of muts) {
    assert.ok(['caught', 'not_applied', 'not_caught'].includes(m.expect), m.id);
    if (m.status === 'retired') {
      assert.equal(m.status, 'retired');
      assert.ok(m.history && m.history.reason && m.history.reason.length > 40, `${m.id} retirement needs a documented reason`);
    }
  }
  assert.deepEqual(muts.filter((m) => m.status === 'retired').map((m) => m.id), ['M458']);
});

test('every active mutation applies to its current target and changes it', () => {
  for (const m of muts) {
    if (m.status === 'retired' || m.expect === 'not_applied') continue;
    assert.ok(existsSync(m.file), `${m.id} target ${m.file} exists`);
    if (m.op === 'delete_file' || m.op === 'truncate') continue;
    const t = readFileSync(m.file, 'utf8');
    const out = apply(m, t);
    assert.notEqual(out, t, `${m.id} does not apply to ${m.file}`);
  }
});

test('the control that must not apply still does not, and every retargeted entry keeps its original text and reason', () => {
  const c = muts.find((m) => m.id === 'C02');
  assert.equal(c.expect, 'not_applied');
  assert.ok(!readFileSync(c.file, 'utf8').includes(c.old));
  for (const m of muts.filter((x) => x.history && x.status !== 'retired')) {
    assert.equal(m.history.class, 'A', m.id);
    assert.ok(m.history.reason && m.history.originalOld !== undefined, m.id);
  }
});
