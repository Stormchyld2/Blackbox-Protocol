import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,existsSync} from 'node:fs';
const read=p=>readFileSync(new URL('../'+p,import.meta.url),'utf8');
const cases=[
['Publications/Players-Handbook/CORE-RULEBOOK.md',[/section-level approval boundaries/,/D100 roll-under checks and D20 harm, initiative and optional independent circumstances/,/numerical procedures remain proposed/,/F13A lingering injuries as proposed optional content/]],
['Publications/Survival-Handbook/SURVIVAL-HANDBOOK.md',[/twelve disease profiles are owner-approved/,/normal F14 stress recovery applies whenever rest qualifies/,/physical only, not a stress-recovery exception/]],
['Publications/GM-Handbook/GM-HANDBOOK.md',[/approved optional Resolve concept/,/numerical mechanics including Team Resolve .* remain proposed/,/F13A lingering injuries are proposed optional content/]],
['Rules/Optional-and-Configuration/F28B-Tone-and-Lethality-Dials.md',[/three approved F14 intensities/,/F14A supplies proposed examples/]],
['Publications/F29-Publication-Structure.md',[/Original twelve publication scopes and ownership/,/expressly authorized a required thirteenth planned publication/,/Free digital PDF distribution is mandatory/]],
['Publications/Zero-Day/ZERO-DAY.md',[/approved Zero Day brief and proposed manuscript/,/Final scenario acceptance remains pending/]],
['Development/Software/F33-BlackBox-OS.md',[/Condition Rating widget approved as product direction; numerical mechanic not located/,/do not substitute F14 stress, F12B conditions or F20A disease or invent a new track/]]
];
for(const [p,rs] of cases)test(p+' retains publication and approval boundaries',()=>{const s=read(p);for(const re of rs)assert.match(s,re);});
test('Handbook outline and repaired F36 references exist',()=>{for(const p of ['Publications/Players-Handbook/00-OUTLINE.md','Development/Playtesting/PLAYTEST-ISSUE-REGISTER.md','Development/Playtesting/TRAINING-TIME-BALANCE-REVIEW-2026-11-26.md'])assert.ok(existsSync(new URL('../'+p,import.meta.url)),p);const s=read('Development/F36-Playtesting-and-Balance.md');assert.match(s,/Playtesting\/PLAYTEST-ISSUE-REGISTER\.md/);assert.match(s,/Playtesting\/TRAINING-TIME-BALANCE-REVIEW-2026-11-26\.md/);});
