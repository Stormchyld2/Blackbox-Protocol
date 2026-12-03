let checks=0;
const eq=(a,b)=>{if(a!==b)throw Error('expected '+b+' got '+a);checks++};
const near=(a,b)=>{if(Math.abs(a-b)>0.05)throw Error('expected ~'+b+' got '+a);checks++};
const inc=d=>Math.ceil(d/5);
const skill=(v,r,d)=>v>=99?v:(r>v?Math.min(99,v+inc(d)):v);
const attr=(v,r)=>r>v?Math.min(100,v+1):v;
// increase bands
for(const [d,i] of [[1,1],[5,1],[6,2],[10,2],[11,3],[15,3],[16,4],[20,4]])eq(inc(d),i);
// skill roll enumeration
for(let v=1;v<=99;v++)for(let r=1;r<=100;r++)for(let d=1;d<=20;d++){const n=skill(v,r,d);eq(n>=v&&n<=99,true);if(v===99)eq(n,99);else if(r>v)eq(n>v,true);else eq(n,v);}
eq(skill(98,100,20),99);
// examples
eq(skill(62,71,13),65);eq(skill(48,40,10),48);
let k=skill(75,76,18);eq(k,79);eq(skill(k,78,10),79);
// attribute roll
for(let a=15;a<=100;a++)for(let r=1;r<=100;r++){const n=attr(a,r);eq(n,r>a?Math.min(100,a+1):a);}
eq(attr(52,52),52);eq(attr(52,53),53);
eq(Math.floor(53/2),Math.floor(52/2));
// pace table: expected months = sum of 100/(100-a)
const months=(a,b)=>{let s=0;for(let x=a;x<b;x++)s+=100/(100-x);return s};
for(const [a,b,m] of [[15,30,19.3],[30,50,33.4],[50,70,50.4],[60,80,68.1],[70,80,39.7],[80,90,66.9]])near(months(a,b),m);
near((100-80)/100,0.2);
// order at a close: attribute after skills, so marks use pre-change targets
function close(marks,attribute){const out=marks.map(m=>skill(m.v,m.r,m.d));return {skills:out,attr:attr(attribute.v,attribute.r)};}
const c=close([{v:60,r:61,d:1}],{v:50,r:99});eq(c.skills[0],61);eq(c.attr,51);
// ledger validation
function validAttr(e,seen){const miss=['id','character','attribute','month','evidence','hours','approval','before','roll','after'].some(f=>e[f]===undefined);if(miss)return false;if(e.hours<20)return false;const key=e.character+':'+e.month;if(seen.has(key))return false;if(e.roll<1||e.roll>100)return false;if(e.after!==attr(e.before,e.roll))return false;seen.add(key);return true;}
const seen=new Set();const e={id:'a1',character:'priya',attribute:'PER',month:'2026-12',evidence:'survey',hours:24,approval:'gm',before:52,roll:52,after:52};
eq(validAttr(e,seen),true);eq(validAttr({...e,id:'a2'},seen),false);
eq(validAttr({...e,month:'2027-01',hours:19},seen),false);
eq(validAttr({...e,month:'2027-01',roll:53,after:52},seen),false);
eq(validAttr({...e,month:'2027-01',roll:53,after:53},seen),true);
console.log(checks+' F10B reference assertions passed');
import fs from 'node:fs';
const doc=fs.readFileSync('docs/rules/characters/F10B-Advancement-Checkpoints.md','utf8');
for(const [id] of [['A1'],['A2'],['A5']])eq(new RegExp('\\| '+id+' \\|.*Approved 2026-12-01').test(doc),true);
eq(/Questions for Jason/.test(doc),false);eq(/consecutive months; there is no cooldown/.test(doc),true);
console.log('F10B ruling assertions passed');
const f07a=fs.readFileSync('docs/rules/characters/F07A-Personal-Identity-Age-and-Succession.md','utf8');
eq(/\*\*Gentle\*\* \*\(optional rule, approved 2026-12-01\)\*/.test(f07a),true);
eq(/\*\*No death\*\* \*\(optional rule, approved 2026-12-01\)\*/.test(f07a),true);
eq(/\| \*\*Standard\*\* \| A character who reaches the configured deterioration limit \(three boxes by default\) dies/.test(f07a),true);
console.log('F07A death variant assertions passed');
