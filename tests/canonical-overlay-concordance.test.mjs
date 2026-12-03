import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=p=>readFileSync(new URL('../'+p,import.meta.url),'utf8');
test('Campaign overlay framework preserves approved chronology and rule authority',()=>{
 const p='lore/history-expansion/expanding-history/COLLAPSE-SCENARIO-OVERLAY-FRAMEWORK.md';
 const s=read(p),f=read('docs/foundation/F02-SETTING-STRUCTURE.md'),f26=read('docs/rules/world-systems/F26-Adventures-and-Campaign-Design.md'),f29=read('docs/rules/publishing-and-tools/F29-Publication-Structure.md');
 for(const t of [s,f]){assert.match(t,/Core 2026–2030, Signal Lost 2031–2045, Dead Zone begins in 2046/);assert.ok(t.includes('8.1'));}
 assert.match(s,/forward-only/);assert.match(s,/not automatic triggers/);assert.match(s,/three scenario concepts in 8.3 remain distinct from the four proposed showcase adventures/);
 assert.match(f,/approved as provisional calibration/);assert.match(f26,/Never require collapse/);
 assert.ok(f29.includes(p));assert.match(f29,/required thirteenth planned publication/);
 assert.match(s,/No new mechanics or completed adventures are claimed/);
});
