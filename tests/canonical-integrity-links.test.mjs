// CICA Block 4: relative-link verification for tracked Markdown files.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const files = execFileSync('git', ['ls-files', '-z']).toString().split('\0').filter(Boolean);
const set = new Set(files);
const md = files.filter((f) => f.endsWith('.md'));
const LINK = /(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g;

export function brokenLinks(entries) {
  const broken = [];
  for (const [file, text] of entries) {
    const stripped = text.replace(/```[\s\S]*?```/g, '');
    for (const m of stripped.matchAll(LINK)) {
      let url = m[1];
      if (/^(https?:|mailto:|#)/.test(url)) continue;
      url = decodeURIComponent(url.split('#')[0]);
      if (!url) continue;
      const target = path.normalize(path.join(path.dirname(file), url));
      if (set.has(target)) continue;
      if (fs.existsSync(target) && fs.statSync(target).isDirectory()) continue;
      broken.push(`${file} -> ${url}`);
    }
  }
  return broken;
}

test('there are no broken relative links in tracked Markdown', () => {
  const entries = md.map((f) => [f, fs.readFileSync(f, 'utf8')]);
  assert.ok(entries.length > 300, 'link scan covered too few files');
  assert.deepEqual(brokenLinks(entries), []);
});

test('negative control: a broken link is detected', () => {
  assert.equal(brokenLinks([['Rules/README.md', '[x](World-Systems/NOPE-MISSING.md)']]).length, 1);
  assert.equal(brokenLinks([['Rules/README.md', '[x](https://example.com/a.md)']]).length, 0);
});
