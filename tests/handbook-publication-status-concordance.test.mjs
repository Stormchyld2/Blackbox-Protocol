import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,existsSync} from 'node:fs';
const read=p=>readFileSync(new URL('../'+p,import.meta.url),'utf8');
const cases=[
['docs/publications/CORE-RULEBOOK.md',[/section-level approval boundaries/,/D100 roll-under checks and D20 harm, initiative and optional independent circumstances/,/numerical procedures remain proposed/,/F13A lingering injuries as proposed optional content/]],
['docs/publications/SURVIVAL-HANDBOOK.md',[/twelve disease profiles are owner-approved/,/normal F14 stress recovery applies whenever rest qualifies/,/physical only, not a stress-recovery exception/]],
['docs/publications/GM-HANDBOOK.md',[/approved optional Resolve concept/,/numerical mechanics including Team Resolve .* remain proposed/,/F13A lingering injuries are proposed optional content/]],
['docs/rules/publishing-and-tools/F28B-Tone-and-Lethality-Dials.md',[/three approved F14 intensities/,/F14A supplies proposed examples/]],
['docs/rules/publishing-and-tools/F29-Publication-Structure.md',[/Original twelve publication scopes and ownership/,/expressly authorized a required thirteenth planned publication/,/Free digital PDF distribution is mandatory/]],
['docs/publications/ZERO-DAY.md',[/approved Dead Air brief and proposed manuscript/,/Final scenario acceptance remains pending/]],
['docs/rules/publishing-and-tools/F33-BlackBox-OS.md',[/Condition Rating widget approved as product direction; numerical mechanic not located/,/do not substitute F14 stress, F12B conditions or F20A disease or invent a new track/]]
];
for(const [p,rs] of cases)test(p+' retains publication and approval boundaries',()=>{const s=read(p);for(const re of rs)assert.match(s,re);});
test('Handbook outline and repaired F36 references exist',()=>{for(const p of ['docs/manuscripts/core-rulebook/00-OUTLINE.md','notes/PLAYTEST-ISSUE-REGISTER.md','notes/TRAINING-TIME-BALANCE-REVIEW-2026-11-26.md'])assert.ok(existsSync(new URL('../'+p,import.meta.url)),p);const s=read('docs/rules/publishing-and-tools/F36-Playtesting-and-Balance.md');assert.match(s,/\.\.\/\.\.\/\.\.\/notes\/PLAYTEST-ISSUE-REGISTER\.md/);assert.match(s,/\.\.\/\.\.\/\.\.\/notes\/TRAINING-TIME-BALANCE-REVIEW-2026-11-26\.md/);});
