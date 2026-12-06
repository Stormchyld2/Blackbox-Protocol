// CICA Block 5: text moved out of active rule documents must be preserved unchanged in its archive,
// and must no longer appear as active rule text. Nothing may be lost in a canonical reorganisation.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import crypto from 'node:crypto';

const { moves } = JSON.parse(fs.readFileSync('tests/fixtures/amendment-history-moves.json', 'utf8'));
const sha = (s) => crypto.createHash('sha256').update(s, 'utf8').digest('hex');

export function findBlock(archive, block) { return archive.includes(block); }

test('at least one recorded move (not vacuous)', () => assert.ok(moves.length >= 1));

for (const m of moves) {
  test(`${m.id}: archive still contains the moved block byte for byte`, () => {
    const archive = fs.readFileSync(m.archiveFile, 'utf8');
    const start = archive.indexOf(m.movedHeadings[0]);
    assert.ok(start >= 0, 'first moved heading missing from archive');
    const block = archive.slice(start, start + m.blockBytes);
    assert.equal(Buffer.byteLength(block, 'utf8') >= m.blockBytes - 4, true);
    // the block is the text from the first moved heading to the end of the recorded length (UTF-8 aware)
    const buf = Buffer.from(archive.slice(start), 'utf8').subarray(0, m.blockBytes).toString('utf8');
    assert.equal(sha(buf), m.blockSha256);
    for (const h of m.movedHeadings) assert.ok(archive.includes(h), h);
  });
  test(`${m.id}: active file no longer carries the moved headings and points to the archive`, () => {
    const active = fs.readFileSync(m.activeFile, 'utf8');
    for (const h of m.movedHeadings) assert.ok(!active.includes(h), `still active: ${h}`);
    assert.ok(active.includes(m.pointerHeading));
    assert.ok(active.includes(m.archiveFile.split('/').pop()));
  });
}

test('negative control: an altered archive block would change the hash', () => {
  const m = moves[0];
  const archive = fs.readFileSync(m.archiveFile, 'utf8');
  const start = archive.indexOf(m.movedHeadings[0]);
  const altered = Buffer.from(archive.slice(start).replace('roll-high', 'roll-hgh'), 'utf8').subarray(0, m.blockBytes).toString('utf8');
  assert.notEqual(sha(altered), m.blockSha256);
});
