import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=p=>readFileSync(new URL('../'+(p==='PHASE-02-GM-TOOLKIT-SPECIFICATION'?'Development/Playtesting/':'Resources/GM-Support/')+p+'.md',import.meta.url),'utf8');
const checks=[
['GM-02-COMBAT-AND-ENCOUNTER-REFERENCE',[/Penetrating harm before the current-HP clamp = max/,/Rolled initiative is approved \(2026-12-01\)/,/joiner procedures remain provisional/]],
['GM-09-SURVIVAL-AND-RESOURCES-REFERENCE',[/Travel load class \(F17\/F17A approved, playtest required\)/]],
['GM-10-ECONOMY-SCARCITY-AND-MONTHLY-FINANCES',[/Proposed working defaults, pending explicit numerical ratification and playtest/]],
['GM-15-RESOLUTION-DESK-REFERENCE-AND-EXAMPLE-OF-PLAY',[/F11A standard-action or provisional F11 procedure remains subject to its owning source/]],
['GM-16-SESSION-ZERO',[/approved optional Gentle and No death variants/]],
['GM-17-OPTIONAL-CIRCUMSTANCES-AND-ACTIVITY-EXAMPLES',[/at least 20 active hours/,/resolve skill checks before the attribute check/,/consecutive-month nominations are permitted/,/approved optional F22A business-demand table/]],
['PHASE-02-GM-TOOLKIT-SPECIFICATION',[/approved fractional deprivation and Standard integer-tick calibration/,/F18B financing numbers remain proposed/,/approved F19B speeds and cumulative exertion/]]
];
for(const [p,rs] of checks)test(p+' preserves current approval status',()=>{const s=read(p);for(const re of rs)assert.match(s,re);});
