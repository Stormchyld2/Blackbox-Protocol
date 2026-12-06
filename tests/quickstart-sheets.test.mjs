import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { execFileSync } from 'node:child_process';

const dir = 'Resources/Character-Sheets/Quick-Start/';
const SIX = ['Dana Reyes', 'Marcus Oyelaran', 'Elena Vasquez', 'Tomas Whitfield', 'Priya Nair', 'Samuel Okafor'];
const doc = readFileSync('World/Characters/PREGENERATED-CHARACTERS.md', 'utf8');
const blocks = Object.fromEntries(doc.split('\n## ').slice(1).map((b) => [b.split(' — ')[0], b]));
const slug = (n) => n.toLowerCase().replace(' ', '-');
const pages = (h) => h.split('<div class="page">').length - 1;

test('generator output in the repo is current (regenerate with tools/sheets/generate_quickstart.py)', () => {
  const tmp = execFileSync('mktemp', ['-d']).toString().trim();
  execFileSync('python3', ['tools/sheets/generate_quickstart.py', tmp], { env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
  for (const f of readdirSync(tmp)) assert.equal(readFileSync(`${tmp}/${f}`, 'utf8'), readFileSync(dir + f, 'utf8'), f);
});

test('blank and six pregen sheets each have exactly five pages in the approved order', () => {
  const titles = ['Primary character sheet', 'Competencies &amp; advancement', 'Equipment &amp; combat', 'Finances &amp; resources', 'Character dossier'];
  for (const f of ['blank-character-sheet', ...SIX.map((n) => 'pregen-' + slug(n))]) {
    const h = readFileSync(`${dir}${f}.html`, 'utf8');
    assert.equal(pages(h), 5, f);
    let at = -1;
    for (const t of titles) { const i = h.indexOf(`<h1>${t}</h1>`); assert.ok(i > at, `${f} ${t}`); at = i; }
    for (const must of ['Resolve', 'Initiative', 'Physical cash', 'Bank balance', 'Debts', 'Languages', 'Character history']) assert.ok(h.includes(must), `${f} ${must}`);
    assert.doesNotMatch(h, /\bkg\b/);
  }
});

test('pregen sheets reproduce attributes, skills, derived values and carry from the pregenerated document', () => {
  for (const n of SIX) {
    const h = readFileSync(`${dir}pregen-${slug(n)}.html`, 'utf8');
    const b = blocks[n];
    const attrs = [...b.match(/\*\*Attributes:\*\* (.+?) \(total/)[1].matchAll(/([A-Z]{3}) (\d+)/g)];
    assert.equal(attrs.length, 7);
    for (const [, a, v] of attrs) assert.ok(h.includes(`<b>${a}</b><span>`) && h.includes(`<div class="u">${v}</div>`), `${n} ${a}`);
    const skills = [...(b.match(/\*\*Skills \(underlying[^\n]*?\*\* (.+?)\n/)[1] + ' ' + b.match(/\*Others at base[^\n]*?\*\s*(.+?)\n/)[1]).matchAll(/([A-Z][A-Za-z ]+?) (\d+)(?:;|\.)/g)];
    assert.equal(skills.length, 30, n);
    for (const [, s, v] of skills) assert.match(h, new RegExp(`<td class="k">${s}</td>.*?<td class="n">${v}</td></tr>`), `${n} ${s}`);
    for (const k of ['Health', 'Stamina', 'Resilience', 'Recovery', 'Movement']) {
      const v = b.match(new RegExp(`${k} (\\d+)`))[1];
      assert.match(h, new RegExp(`<label>${k} max.*?|<label>[^<]*${k}[^<]*</label>.*?<span class="v">${v}</span>`, 's'), `${n} ${k}`);
    }
    const c = b.match(/Carry (\d+) lb (\d+) oz/);
    assert.ok(h.includes(`<span class="v">${c[1]} lb ${c[2]} oz</span>`), `${n} carry`);
    for (const id of b.match(/\*\*Kit[^\n]*/)[0].match(/EQ-\d{3}/g)) assert.ok(h.includes(`<td>${id}</td>`), `${n} ${id}`);
  }
});

test('blank sheet carries no character data', () => {
  const h = readFileSync(`${dir}blank-character-sheet.html`, 'utf8');
  assert.doesNotMatch(h, /Dana|Marcus|Elena|Tomas|Priya|Samuel/);
});
