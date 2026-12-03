import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const s=readFileSync(new URL('../Resources/GM-Support/GM-18-CAMPAIGN-CREATION-AND-CONTINUITY.md',import.meta.url),'utf8');
test('Optional starting rank covers all twenty outcomes once and preserves agency',()=>{
 const section=s.split('## Optional starting rank assignment')[1].split('## Concurrent activities')[0];
 const rows=[...section.matchAll(/^\| (\d+)(?:–(\d+))? \| ([^|]+) \| (\d+)% \|$/gm)];
 assert.equal(rows.length,6);
 const seen=new Set();
 for(const [,lo,hi,title,pct] of rows){
   const a=Number(lo),b=Number(hi??lo);
   assert.equal((b-a+1)*5,Number(pct),title);
   for(let i=a;i<=b;i++){assert.ok(!seen.has(i));seen.add(i);}
 }
 assert.deepEqual([...seen].sort((a,b)=>a-b),Array.from({length:20},(_,i)=>i+1));
 assert.match(section,/Existing established ranks are not rerolled/);
 assert.match(section,/Rank grants no automatic skill bonus/);
 assert.match(section,/owner approved 2026-11-30/);
 assert.match(s,/Use one authoritative clock/);
 assert.match(s,/Refusal|refusal/);
 assert.match(s,/Delegation cannot exceed the delegator's scope/);
 assert.match(s,/Reject incompatible overlapping commitments/);
});
