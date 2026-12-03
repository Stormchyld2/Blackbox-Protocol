import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
const read=p=>fs.readFileSync(new URL('../'+p,import.meta.url),'utf8');
test('Approved security scope preserves skill catalogue and alert causality',()=>{
 const a=read('docs/rules/world-systems/F15A-Physical-Security-and-Entry.md');
 const b=read('docs/rules/world-systems/F15B-Technology-Intrusion.md');
 const c=read('docs/rules/world-systems/F15C-Infiltration-and-Heist.md');
 const f=read('docs/rules/characters/F09-Skills-and-Specializations.md');
 assert.match(a,/Select by actual task, not highest percentage/);
 assert.match(a,/No new skill, competency ID or bonus/);
 assert.match(b,/Quiet, Noticed and Locked down as the only three alert states/);
 assert.match(b,/A transition requires a plausible fictional detection or institutional response/);
 assert.match(b,/Resolve one event once/);
 assert.match(c,/No duplicate escalation for the same event/);
 assert.match(f,/retain 30 general skills and 550 competencies/);
 assert.match(a,/Detailed grade values and other granular numerical proposals remain subject to their existing review status/);
});
