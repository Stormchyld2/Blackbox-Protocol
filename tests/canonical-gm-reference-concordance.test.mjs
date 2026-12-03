import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=p=>readFileSync(new URL('../Resources/GM-Support/'+p,import.meta.url),'utf8');
test('GM references preserve current canonical rulings',()=>{
 const checks=[
 ['GM-02-COMBAT-AND-ENCOUNTER-REFERENCE.md',/Stacked armor \(approved 2026-11-30/],
 ['GM-02-COMBAT-AND-ENCOUNTER-REFERENCE.md',/penetrating harm before the current-HP clamp/],
 ['GM-03-INJURY-AND-RECOVERY-REFERENCE.md',/penetrating harm before the current-HP clamp/],
 ['GM-03-INJURY-AND-RECOVERY-REFERENCE.md',/Eligible rest restores stress normally under F14/],
 ['GM-04-STRESS-AND-PSYCHOLOGICAL-PRESSURE-REFERENCE.md',/max\(1, ceil\(P\/2\)\)/],
 ['GM-07-SOCIAL-INTERACTION-REFERENCE.md',/procedure owner-approved; unreviewed granular values proposed/],
 ['GM-08-TRAVEL-AND-EXERTION-REFERENCE.md',/Four 15-minute Steady segments cost 2 total/],
 ['GM-09-SURVIVAL-AND-RESOURCES-REFERENCE.md',/Water thresholds 4\/6\/10 ticks; food 8\/14\/42 ticks/],
 ['GM-09-SURVIVAL-AND-RESOURCES-REFERENCE.md',/F17A effective capacity/],
 ['GM-10-ECONOMY-SCARCITY-AND-MONTHLY-FINANCES.md',/Optional business demand/],
 ['GM-10-ECONOMY-SCARCITY-AND-MONTHLY-FINANCES.md',/Unified monthly finance reminder/],
 ['GM-17-OPTIONAL-CIRCUMSTANCES-AND-ACTIVITY-EXAMPLES.md',/historical roll-high tables are not operational/]
 ];
 for(const [p,re] of checks)assert.match(read(p),re,p);
});
