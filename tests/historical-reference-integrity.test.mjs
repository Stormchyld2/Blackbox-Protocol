import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';

// Explicit relationships, not a repository-wide file-count assertion.
const pairs = [
  ['World/Setting/REGIONS-AND-SETTLEMENTS.md', 'History/Shared/REGIONS-AND-SETTLEMENTS.md'],
  ...['CORPORATE-AND-RETAIL-GUIDE', 'ORGANIZATIONS'].map(n => [`World/Setting/${n}.md`, `History/Reference/${n}.md`]),
  ...['H05-GEOGRAPHIC-ASSIGNMENT-REGISTER', 'H05-G04-FACTION-FOUNDING-DATES', 'H05-G05-FACTION-LEADERSHIP-PROPOSAL'].map(n => [`Development/Audits/${n}.md`, `History/Reference/${n}.md`]),
];
const status = '**Status:** Reference-only copy; source document retains approval authority.';
const blob = bytes => createHash('sha1').update(`blob ${bytes.length}\0`).update(bytes).digest('hex');
function verify(source, copy, bytes, text, records) {
  const label = `${copy} (source: ${source})`;
  const header = `<!-- Reference copy; original source remains authoritative: ${source}; source blob ${blob(bytes)}. Original approval and disclosure status retained. Not an independent rules or publication authority. -->\n\n${status}\n\n`;
  assert.ok(text.startsWith(header), label + ': provenance, source blob or reference status mismatch');
  let body = text.slice(header.length);
  if (source === 'World/Setting/ORGANIZATIONS.md') {
    body = body.replaceAll('](../../World/Setting/CRIMINAL-ORGANIZATION-CLASSIFICATION.md)', '](CRIMINAL-ORGANIZATION-CLASSIFICATION.md)');
  }
  assert.equal(body, bytes.toString('utf8'), label + ': historical content diverged');
  const matches = records.filter(r => r.path === copy);
  assert.equal(matches.length, 1, label + ': disclosure registration missing or duplicated');
  assert.equal(matches[0].classification, 'mixed_review_required', label + ': disclosure classification changed');
  assert.equal(matches[0].rawPublicExport, false, label + ': raw public export enabled');
  assert.equal(matches[0].earliestYear, null, label + ': unapproved availability date');
}
const records = JSON.parse(readFileSync('data/visibility/h05-source-register.proposed.json', 'utf8')).records;
for (const [source, copy] of pairs) {
  test('historical reference integrity: ' + copy, () => {
    verify(source, copy, readFileSync(source), readFileSync(copy, 'utf8'), records);
  });
}
test('historical reference integrity rejects targeted mutations', () => {
  const [source, copy] = pairs[0];
  const bytes = readFileSync(source);
  const text = readFileSync(copy, 'utf8');
  const check = (b, t, r) => verify(source, copy, b, t, r);
  check(bytes, text, records);
  assert.throws(() => check(Buffer.concat([bytes, Buffer.from('\nchanged source')]), text, records), /provenance/);
  assert.throws(() => check(bytes, text.slice(0, -20), records), /content diverged/);
  assert.throws(() => check(bytes, text.replace(status, 'Status: Approved'), records), /provenance/);
  assert.throws(() => check(bytes, text.replace(source, 'wrong-source.md'), records), /provenance/);
  assert.throws(() => check(bytes, text, records.filter(r => r.path !== copy)), /registration/);
  assert.throws(() => check(bytes, text, records.map(r => r.path === copy ? {...r, rawPublicExport: true} : r)), /raw public export/);
  assert.throws(() => check(bytes, text, records.map(r => r.path === copy ? {...r, classification: 'public'} : r)), /classification/);
  check(bytes, text, [...records, {path: 'History/unrelated.md'}]);
});
