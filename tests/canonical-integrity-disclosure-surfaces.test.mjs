import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync, spawnSync } from 'node:child_process';

const run = (args) => JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/disclosure_surfaces.py', ...args], { encoding: 'utf8' }));
const a = run([]);
const paths = run(['--paths']);
const py = (code) => execFileSync('python3', ['-I', '-c', `import sys; sys.path.insert(0, 'tools/integrity'); import disclosure_surfaces as d; ${code}`], { encoding: 'utf8' }).trim();

test('no tracked player-reachable file leaks beyond its reviewed baseline, on any extension, path or variant', () => {
  assert.deepEqual(a.unreviewedOrGrown, []);
  assert.deepEqual(a.pathLeaks, []);
  assert.deepEqual(a.gmClassifiedNotGmOnly, []);
  assert.equal(a.gmClassifiedFiles, 21);
});

test('the scan covers surfaces the older gate skipped and does not scan GM or development areas', () => {
  assert.ok(paths.includes('World/Setting/CORE-WORLD-AND-CAMPAIGN-FOUNDATION.md'));
  assert.ok(paths.includes('dice-tray/src/App.svelte'));
  assert.ok(paths.includes('Resources/Character-Sheets/character-sheet.pdf'));
  assert.ok(!paths.some((p) => p.startsWith('History/GM-Classified/') || p.startsWith('Development/')));
  assert.ok(a.scannedNonTextSurfaces.includes('.svelte') && a.scannedNonTextSurfaces.includes('.pdf'));
  if (spawnSync('which', ['pdftotext']).status === 0) assert.equal(a.pdfsTextExtracted, a.pdfsScanned);
});

test('canaries: separator, camel-case, path and underscore variants are all detected; clean text is not', () => {
  assert.equal(py("print(d.scan_text('the Looking Glass programme'))"), '1');
  assert.equal(py("print(d.scan_text('blackbox_initiative and LookingGlass and continuity-zero'))"), '3');
  assert.equal(py("print(d.scan_text('A glass of water and a looking forward'))"), '0');
  assert.equal(py("print(d.scan_path('World/Setting/looking_glass_notes.md'))"), 'True');
  assert.equal(py("print(d.scan_path('World/Setting/market-notes.md'))"), 'False');
  assert.equal(py("print(d.gm_refs('see ../GM-Classified/X.md and History/GM-Classified/Y.md'))"), '2');
});

test('references from player-reachable files to GM-classified files are pinned, and the unresolved exceptions stay under review', () => {
  assert.equal(a.gmReferencesMatchPinned, true);
  assert.equal(Object.values(a.gmReferences).reduce((x, y) => x + y, 0), 11);
  assert.deepEqual(a.underReviewEntries, ['EX-06', 'EX-07', 'EX-08', 'EX-09', 'EX-10', 'EX-11', 'EX-12', 'EX-13', 'EX-14', 'EX-15']);
});
