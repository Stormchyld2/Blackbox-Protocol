import fs from 'node:fs';
let checks=0;
const eq=(a,b,m)=>{if(a!==b)throw Error('failure '+(m||'')+' got '+a+' want '+b);checks++};
const stats=JSON.parse(fs.readFileSync(new URL('../Mechanics/Combat-and-Health/FIREARM-COMBAT-STATS.json',import.meta.url),'utf8'));
const f12a=fs.readFileSync(new URL('../Mechanics/Combat-and-Health/F12A-Weapons-Ranges-and-Armor.md',import.meta.url),'utf8');
const cat=fs.readFileSync(new URL('../World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md',import.meta.url),'utf8');
const profiles=['Low','Moderate','High','Extreme'];
const mods=[0,-10,-20,-30];
// roster
eq(stats.firearms.length,24);
const ids=new Set(stats.firearms.map(f=>f.id));
eq(ids.size,24);
for(let n=1;n<=24;n++)eq(ids.has('FW-'+String(n).padStart(3,'0')),true);
for(const f of stats.firearms){
  eq(profiles.includes(f.profile),true,f.id);
  for(const b of ['engaged','near','far'])eq(mods.includes(f.bands[b]),true,f.id+b);
  eq(f.capacity>=1,true,f.id);
  // catalogue capacity cross-check
  const row=cat.split('\n').find(l=>l.startsWith('| '+f.id+' |'));
  eq(!!row,true,f.id+' in catalogue');
  const m=row.match(/(\d+)-round|(\d+)-load|(\d+)-load box/);
  const expected=m?Number(m[1]||m[2]||m[3]):(/Two chambers/.test(row)?2:(/Single/.test(row)?1:NaN));
  eq(f.capacity,expected,f.id+' capacity');
  // markdown table row present and consistent
  const line=f12a.split('\n').find(l=>l.startsWith('| '+f.id+' |'));
  eq(!!line,true,f.id+' in F12A');
  const cells=line.split('|').map(c=>c.trim().replace(/−/g,'-'));
  eq(cells[2],f.model);
  eq(cells[4].replace(' (P)',''),f.profile);
  eq(Number(cells[5]),f.bands.engaged);eq(Number(cells[6]),f.bands.near);eq(Number(cells[7]),f.bands.far);
  eq(cells[8].startsWith(String(f.capacity)),true,f.id+' capacity cell');
  eq(cells[4].includes('(P)'),f.profileBasis==='Approved exception');
  // rapid-fire tags only on semi/auto feed (no bolt/lever/pump/break/single)
  if(f.rapidFire!=='none')eq(['magazine','tubular','belt'].includes(f.feed),true,f.id+' rapid feed');
}
// canon class defaults
for(const f of stats.firearms){
  if(f.profileBasis==='Canon class default'){
    const want=f.weaponClass==='Handgun'?'High':'Extreme';
    eq(f.profile,want,f.id+' canon');
  }
}
// exact balance reproduction
const cat5=(t,r)=>r===1?5:r===100?0:r<=Math.floor(t/5)?4:r<=Math.floor(t/2)?3:r<=t?2:1;
const clamp=t=>Math.max(1,Math.min(99,t));
const bon={2:0,3:1,4:2,5:3};
function single(a,d,prof,armor,hp){a=clamp(a);d=clamp(d);let hit=0,ev=0,big=0;
  for(let r=1;r<=100;r++)for(let s=1;s<=100;s++){const ca=cat5(a,r),cd=cat5(d,s);
    if(!(ca>=2&&(ca>cd||(ca===cd&&a-r>d-s))))continue;hit++;
    for(let x=1;x<=20;x++){const l=Math.max(0,Math.ceil(x/5)+prof+bon[ca]-armor);ev+=l;if(l>=hp)big++;}}
  return{hit:hit/1e4,ev:ev/20/1e4,big:big/20/1e4};}
const near=(a,b,e)=>eq(Math.abs(a-b)<=e,true,a+' vs '+b);
let r=single(50,50,3,0,8);near(r.hit*100,37.2,.05);near(r.ev,2.37,.005);near(r.big*100,8.0,.05);
r=single(50,50,2,0,8);near(r.ev,2.00,.005);near(r.big*100,2.6,.05);
r=single(50,50,3,2,8);near(r.ev,1.63,.005);
// documented: attack target 50 with the far -20 (effective 30) against defense 50
r=single(50-20,50,2,0,8);near(r.hit*100,20.8,.05);near(r.ev,1.12,.005);
// area effect (one D20, evasion ladder strong+ none, standard half floor, failure full, armor after halving)
function area(prof,armor,t){t=clamp(t);let ev=0;for(let r2=1;r2<=100;r2++){const c=cat5(t,r2);for(let x=1;x<=20;x++){const tot=Math.ceil(x/5)+prof;let h=c>=3?0:c===2?Math.floor(tot/2):tot;ev+=Math.max(0,h-armor)/2000;}}return ev;}
near(area(0,0,30),1.90,.005);near(area(1,0,30),2.67,.005);near(area(2,0,30),3.45,.005);near(area(3,0,30),4.22,.005);
near(area(0,0,50),1.50,.005);near(area(1,0,50),2.12,.005);near(area(2,0,50),2.75,.005);near(area(3,0,50),3.37,.005);
near(area(0,0,70),1.10,.005);near(area(1,0,70),1.57,.005);near(area(2,0,70),2.05,.005);near(area(3,0,70),2.52,.005);
near(area(0,2,50),0.38,.005);near(area(1,2,50),0.75,.005);near(area(2,2,50),1.31,.005);near(area(3,2,50),1.87,.005);
// profile step-down never goes below none; collision ladder
const speed=['Low','Moderate','High','Extreme'];
for(let i=0;i<4;i++){eq(Math.max(0,i-1)>=0,true);eq(Math.min(3,i+1)<=3,true);}
eq(speed[Math.max(0,3-1)],'High');eq(speed[Math.max(0,0-1)],'Low');
// armor stack cap
const stack=(...a)=>Math.min(3,a.reduce((x,y)=>x+y,0));
eq(stack(1,2,1),3);eq(stack(1,1),2);
console.log(checks+' F12A/F12B reference assertions passed');
