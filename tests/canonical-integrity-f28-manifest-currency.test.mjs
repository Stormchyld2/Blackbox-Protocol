import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';

test('every F28 manifest pin equals the current git blob of its owner file (run tools/integrity/f28_manifest_refresh.py --apply after verifying a change)', () => {
  const out = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/f28_manifest_refresh.py', '--check'], { encoding: 'utf8' }));
  assert.deepEqual(out.stalePins, []);
  assert.equal(out.sources, 59);
});
