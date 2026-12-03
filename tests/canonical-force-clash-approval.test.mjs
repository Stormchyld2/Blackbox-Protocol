import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
test('F12C preserves optional force-clash approval and publication boundaries',()=>{
 const s=readFileSync(new URL('../Rules/Combat-and-Health/F12C-Minor-NPCs-NPC-Groups-and-Group-Conflict.md',import.meta.url),'utf8');
 assert.match(s,/Stage 1 owner approval retains the existing optional force-clash numerical values without expansion/);
 assert.match(s,/balance remains subject to playtesting/);
 assert.match(s,/future supplement after the initial twelve planned books/);
 assert.match(s,/Items 4–6 are retained as approved for provisional tabletop use/);
 assert.match(s,/Player characters\*\* are not abstracted/);
 assert.match(s,/each side's target minus its roll, then the difference/);
 assert.doesNotMatch(s,/Force-clash numerical proposals remain subject to separate review/);
});
