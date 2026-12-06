// CICA Block 4: required files, headings, minimum sizes and top-level keys.
// Detects deleted canonical files, deleted rule sections and large truncations.
// Not a completeness check: it proves the documents still contain what they contained
// when the manifest was generated, not that the rules are complete or correct.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';

const manifest = JSON.parse(fs.readFileSync('tests/fixtures/canonical-manifest.json', 'utf8'));

function headings(text, depth) {
  const out = []; let fence = false;
  for (const line of text.split('\n')) {
    if (line.startsWith('```')) fence = !fence;
    if (fence) continue;
    const m = new RegExp(`^(#{1,${depth}})\\s+(\\S.*?)\\s*#*\\s*$`).exec(line);
    if (m) out.push(m[2].trim());
  }
  return out;
}

test('manifest is not vacuous', () => {
  assert.ok(manifest.files.length >= 150, 'manifest unexpectedly small');
  assert.ok(manifest.files.filter((f) => f.headings && f.headings.length).length >= 100);
});

test('every canonical file exists', () => {
  const missing = manifest.files.filter((f) => !fs.existsSync(f.path)).map((f) => f.path);
  assert.deepEqual(missing, []);
});

test('no canonical file has shrunk below its minimum size', () => {
  const small = [];
  for (const f of manifest.files) {
    if (f.existenceOnly || !fs.existsSync(f.path)) continue;
    const size = fs.statSync(f.path).size;
    if (size < f.minBytes) small.push(`${f.path}: ${size} < ${f.minBytes}`);
  }
  assert.deepEqual(small, []);
});

test('no canonical document has lost a heading', () => {
  const lost = [];
  for (const f of manifest.files) {
    if (!f.headings || !fs.existsSync(f.path)) continue;
    const depth = fs.statSync(f.path).size > 400000 ? 2 : 3;
    const have = new Set(headings(fs.readFileSync(f.path, 'utf8'), depth));
    for (const h of f.headings) if (!have.has(h)) lost.push(`${f.path}: ${h}`);
  }
  assert.deepEqual(lost, []);
});

test('JSON data files still parse and keep their top-level keys', () => {
  const bad = [];
  for (const f of manifest.files) {
    if (!f.path.endsWith('.json') || !fs.existsSync(f.path)) continue;
    let data;
    try { data = JSON.parse(fs.readFileSync(f.path, 'utf8')); } catch (e) { bad.push(`${f.path}: invalid JSON`); continue; }
    if (f.topLevelKeys) for (const k of f.topLevelKeys) if (!(k in data)) bad.push(`${f.path}: missing key ${k}`);
  }
  assert.deepEqual(bad, []);
});

test('resolution procedures R01 to R06 are all present in DESIGN-NOTES', () => {
  const text = fs.readFileSync('Development/DESIGN-NOTES.md', 'utf8');
  const have = new Set(headings(text, 3));
  const need = manifest.requiredHeadingsInFile['Development/DESIGN-NOTES.md'];
  assert.deepEqual(need.filter((h) => !have.has(h)), []);
});
