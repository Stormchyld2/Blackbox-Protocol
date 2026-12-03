import fs from 'node:fs';
let checks=0;
const eq=(a,b,m)=>{if(a!==b)throw Error('failure '+(m||'')+' got '+a+' want '+b);checks++};
const ok=(c,m)=>{if(!c)throw Error('failure '+m);checks++};
const rd=p=>fs.readFileSync(new URL('../'+p,import.meta.url),'utf8');
const files={
 F07A:'Rules/Characters/F07A-Personal-Identity-Age-and-Succession.md',
 F12C:'Rules/Combat-and-Health/F12C-Minor-NPCs-NPC-Groups-and-Group-Conflict.md',
 F13A:'Rules/Combat-and-Health/F13A-Lingering-Injuries.md',
 F15C:'Rules/World-Systems/F15C-Infiltration-and-Heist.md',
 F16A:'Rules/World-Systems/F16A-Law-and-Legal-Consequences.md',
 F19A:'Rules/World-Systems/F19A-Mounts-and-Animal-Travel.md',
 F20A:'Mechanics/Travel-and-Survival/F20A-Disease-Catalogue.md',
 F23A:'Rules/World-Systems/F23A-Followers-Allies-and-Hirelings.md',
 GM12:'Resources/GM-Support/GM-12-REWARDS-AND-TREASURE-GUIDANCE.md',
 GM13:'Resources/GM-Support/GM-13-HANDOUTS-AND-PROPS.md',
 GM11:'Resources/GM-Support/GM-11-RANDOM-TABLES-AND-GENERATORS.md'};
const T={};for(const [k,p] of Object.entries(files)){T[k]=rd(p);ok(k==='F12C'?/owner-approved/.test(T[k]):k==='F20A'?/twelve fictional disease profiles owner-approved/.test(T[k])&&/granular unreviewed parameters remain proposed/.test(T[k]):k==='F16A'?/six-step fictional legal procedure and era adaptation owner-approved/.test(T[k])&&/granular numeric subproposals not expressly reviewed remain proposed/.test(T[k]):k==='F15C'?/optional working procedure, proposed and playtest required/.test(T[k])&&/alert-state causality are owner-approved/.test(T[k]):k==='F19A'?/horses-only riding-animal restriction owner-approved/.test(T[k])&&/detailed mounted and animal travel mechanics remain proposed/.test(T[k]):/Proposed/.test(T[k]),k+(k==='F12C'?' approved':' Proposed'));ok(/Judgment-call register/i.test(T[k])||k==='GM11',k+' register');}
// F07A: standing carry-over half absolute value toward zero
const carry=s=>Math.sign(s)*Math.floor(Math.abs(s)/2);
eq(carry(5),2);eq(carry(-7),-3);eq(carry(1),0);eq(carry(-10),-5);eq(carry(0),0);
eq(14*8,112,'lead-in hours');
// aging review keeps total 350
let attrs={STR:60,CON:55,DEX:50,INT:50,PER:45,WIL:45,PRE:45};const tot=o=>Object.values(o).reduce((a,b)=>a+b);eq(tot(attrs),350);
attrs.STR-=5;attrs.INT+=5;eq(tot(attrs),350,'aging preserves total');
// F07A 2.4 (standard): age trade of up to 5 points keeps 350 and 15-80; skill base shift is 2 for 5 points
{const a2={STR:40,CON:40,DEX:40,INT:60,PER:55,WIL:55,PRE:60};eq(tot(a2),350);
 const y={...a2,INT:a2.INT-5,STR:a2.STR+5};eq(tot(y),350,'young trade preserves total');
 ok(Object.values(y).every(v=>v>=15&&v<=80),'young trade in range');
 {const d=Math.floor(a2.INT/2)-Math.floor(y.INT/2);ok(d===2||d===3,'5 points moves a skill base by 2 or 3');}
 ok(/Ruled 2026-12-01/.test(T.F07A)&&/standard, approved by Jason 2026-12-01/.test(T.F07A)&&!/awaiting Jason/i.test(T.F07A),'age bands approved as standard');}
// F13A: D20 table covers 1..20 once
{const rows=T.F13A.split('\n').filter(l=>/^\| \d+(–\d+)? \|/.test(l));const seen=new Set();for(const r of rows){const m=r.match(/^\| (\d+)(?:–(\d+))? \|/);for(let i=+m[1];i<=+(m[2]||m[1]);i++){ok(!seen.has(i),'dup '+i);seen.add(i)}}eq(seen.size,20,'F13A d20');}
// recovery: progress 1 then 2 reaches 3
eq(1+2,3,'F13A example progress');
// F23A command limit
const lim=pre=>Math.max(1,Math.floor(pre/25));eq(lim(1),1);eq(lim(24),1);eq(lim(25),1);eq(lim(50),2);eq(lim(75),3);eq(lim(99),3);
// F12C NPC Group hit distribution over D100 vs defender
const hits=(a,d)=>{ // attacker target a, defender target d; returns avg hits over all 10000 pairs
  const cat=(t,r)=>r===1?4:r===100?-1:r<=Math.floor(t/5)?3:r<=Math.floor(t/2)?2:r<=t?1:0;
  let sum=0;for(let x=1;x<=100;x++)for(let y=1;y<=100;y++){const ca=cat(a,x),cd=cat(d,y);const margin=(c,t,r)=>c>=1?(t-r):-1;
   const wins=ca>=1&&(ca>cd||(ca===cd&&(a-x)>(d-y)));if(wins)sum+=Math.min(4,ca>=4?4:ca)}
  return sum/10000};
const single=(a,d)=>{let n=0;const cat=(t,r)=>r===1?4:r===100?-1:r<=Math.floor(t/5)?3:r<=Math.floor(t/2)?2:r<=t?1:0;for(let x=1;x<=100;x++)for(let y=1;y<=100;y++){const ca=cat(a,x),cd=cat(d,y);if(ca>=1&&(ca>cd||(ca===cd&&(a-x)>(d-y))))n++}return n/10000};
ok(hits(50,50)>single(50,50),'NPC Group expected hits exceed a single Minor NPC');
ok(hits(50,50)<4*single(50,50),'NPC Group expected hits below four independent attacks');
// force clash modifier cap
const diff=s=>Math.max(-30,Math.min(30,10*s));eq(diff(1),10);eq(diff(3),30);eq(diff(4),30);eq(diff(-4),-30);
// F19A arithmetic
const stam=con=>Math.floor(con/2);eq(stam(60),30);eq(stam(65),32);eq(stam(40),20);eq(stam(45),22);
eq(30-8*2,14,'horse walk day');eq(30-4*5,10,'horse trot day');eq(10+Math.max(1,Math.floor(30/4)),17,'rest');
eq(Math.floor(70*1.10231*3),231,'horse carry');ok(180+40<=231,'rider fits');
// F20A catalogue
{const ids=[...T.F20A.matchAll(/^\| (D-\d\d) \|/gm)].map(m=>m[1]);eq(ids.length,12);eq(new Set(ids).size,12);for(let i=1;i<=12;i++)ok(ids.includes('D-'+String(i).padStart(2,'0')),'D-'+i);
 for(const l of T.F20A.split('\n').filter(l=>/^\| D-\d\d \|/.test(l)))ok(/\| (Low|Moderate|High|Extreme|none|Moderate to High) \|/.test(l),'potency '+l.slice(0,10));}
// recovery progress threshold
const need=n=>Math.ceil(n/2);eq(need(3),2);eq(need(8),4);eq(need(1),1);
// F20A resistance enumeration at target 50: strong or better = 1+9+15=25%, standard 25%, failure 49 + cf 1
{const T0=50;const ex=Math.max(0,Math.floor(T0/5)-1),st=Math.max(0,Math.floor(T0/2)-Math.max(1,Math.floor(T0/5))),sd=T0-Math.max(1,Math.floor(T0/2));eq(1+ex+st,25);eq(sd,25);eq(99-T0+1,50);}
// F15C: preparation plus help cap
eq(Math.min(10,5+5+5),10,'prep cap');
{const b=T.F15C.match(/\*\*(\d) to (\d) beats\*\*/);ok(!!b&&b[1]==='3'&&b[2]==='6','3 to 6 beats');}
eq(55-10+5,50,'F15C example target');
// F16A ladder and standing clamp
eq(T.F16A.split('\n').filter(l=>/^\| \*\*\d\. /.test(l)).length,6,'ladder steps');
const clamp=s=>Math.max(-10,Math.min(10,s));eq(clamp(-1-1-3-3-3-3),-10);eq(clamp(10+3),10);
// GM-12 percentage table
for(const [p,d] of [[2,52],[5,130],[20,520],[60,1560],[150,3900]]){eq(2600*p/100,d,'reward '+p);ok(T.GM12.includes('$'+d.toLocaleString('en-US')),'$'+d);}
// GM-13 handouts and clue coverage
for(let i=1;i<=7;i++)ok(T.GM13.includes('### H-'+i+' '),'H-'+i);
for(const c of ['C1','C2','C3']){const row=T.GM13.split('\n').find(l=>l.startsWith('| '+c+' |'));ok(!!row,c+' row');ok((row.match(/route|H-\d|engineer|family|gas-station|junior/g)||[]).length>=2,c+' two routes');}
// GM-11 tables and JSON
const json=JSON.parse(rd('Resources/Reference/RANDOM-TABLES.json'));const ids=Object.keys(json.tables);eq(ids.length,10);
for(const id of ids){eq(json.tables[id].rows.length,20,id+' rows');ok(T.GM11.includes('## '+id+' — '+json.tables[id].title),id+' in md');
 const md=T.GM11.split('## '+id+' — ')[1].split('\n## ')[0].split('\n').filter(l=>/^\| \d+ \|/.test(l)).map(l=>l.replace(/^\| \d+ \| /,'').replace(/ \|$/,''));
 eq(md.length,20,id+' md rows');md.forEach((r,i)=>eq(r,json.tables[id].rows[i],id+' row '+i));}
{const hz=rd('World/Setting/HAZARDS-AND-ANIMALS.md');json.tables['RT-10'].rows.forEach((r,i)=>{const id='H-'+String(i+1).padStart(2,'0');eq(r.slice(0,4),id,'RT-10 id');ok(hz.includes('| '+id+' |'),id+' exists in hazards');});}
console.log('block1 nice: '+checks+' checks passed');
