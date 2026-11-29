import test from 'node:test';
import assert from 'node:assert/strict';
// F16/F23 faction standing reference model (-10..+10 per audience). Illustrative; rules docs remain authoritative.
const TIER={minor:1,significant:2,major:3};
const band=s=>s<=-6?'hostile':s<=-2?'wary':s<=1?'neutral':s<=5?'receptive':'supportive';
const book=()=>({rows:new Map(),events:new Set()});
const key=(f,a,scope='')=>`${f}|${a}|${scope}`;
const get=(b,f,a,scope)=>b.rows.get(key(f,a,scope))?.value??0;
function move(b,id,f,a,scope,tier,sign,evidence){assert.ok(id&&!b.events.has(id)&&evidence&&a&&TIER[tier]&&(sign===1||sign===-1));const k=key(f,a,scope),v=get(b,f,a,scope);b.rows.set(k,{value:Math.max(-10,Math.min(10,v+sign*TIER[tier])),log:[...(b.rows.get(k)?.log??[]),id]});b.events.add(id);}
test('S-01 band edges',()=>{const e={'-10':'hostile','-6':'hostile','-5':'wary','-2':'wary','-1':'neutral','0':'neutral','1':'neutral','2':'receptive','5':'receptive','6':'supportive','10':'supportive'};for(const [s,x] of Object.entries(e))assert.equal(band(+s),x);});
test('S-02 all 21 values map to exactly one of five bands',()=>{const c={};for(let s=-10;s<=10;s++)c[band(s)]=(c[band(s)]??0)+1;assert.deepEqual(c,{hostile:5,wary:4,neutral:3,receptive:4,supportive:5});});
test('S-03 default 0 and tiers move 1/2/3',()=>{const b=book();assert.equal(get(b,'n','party'),0);move(b,'e1','n','party','','minor',1,true);move(b,'e2','n','party','','significant',1,true);move(b,'e3','n','party','','major',-1,true);assert.equal(get(b,'n','party'),0);});
test('S-04 clamps at +10 and -10',()=>{const b=book();for(let i=0;i<6;i++)move(b,'u'+i,'n','party','','major',1,true);assert.equal(get(b,'n','party'),10);for(let i=0;i<9;i++)move(b,'d'+i,'n','party','','major',-1,true);assert.equal(get(b,'n','party'),-10);});
test('S-05 requires evidence, audience and a fresh event ID',()=>{const b=book();assert.throws(()=>move(b,'x','n','party','','minor',1,false));assert.throws(()=>move(b,'x','n','','','minor',1,true));move(b,'x','n','party','','minor',1,true);assert.throws(()=>move(b,'x','n','party','','minor',1,true));assert.equal(get(b,'n','party'),1);});
test('S-06 standings are per audience and scope',()=>{const b=book();move(b,'a','n','party','','major',1,true);move(b,'b','n','party','trade','minor',-1,true);assert.equal(get(b,'n','party'),3);assert.equal(get(b,'n','party','trade'),-1);assert.equal(get(b,'n','other'),0);});
