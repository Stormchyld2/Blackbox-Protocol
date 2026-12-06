import fs from 'node:fs';
let checks=0;const eq=(a,b,m)=>{if(a!==b)throw Error((m||'')+' expected '+b+' got '+a);checks++};const ok=(c,m)=>{if(!c)throw Error(m);checks++};
const GOV={Athletics:'STR',Endurance:'CON','Close Combat':'DEX',Firearms:'DEX',Archery:'DEX',Stealth:'DEX','Vehicle Operation':'DEX',Search:'PER',Surveillance:'PER',Forensics:'INT',Research:'INT',Streetwise:'PER',Electronics:'INT',Mechanics:'INT',Computing:'INT',Science:'INT',Communications:'INT',Medicine:'INT',Crafting:'DEX',Construction:'INT',Agriculture:'INT','Animal Husbandry':'INT',Survival:'CON',Navigation:'PER',Scavenging:'PER','Resource Management':'INT',Persuasion:'PRE',Intimidation:'PRE',Leadership:'PRE',Deception:'PRE'};
eq(Object.keys(GOV).length,30,'skills');
const txt=fs.readFileSync('World/Characters/PREGENERATED-CHARACTERS.md','utf8');
const idx=JSON.parse(fs.readFileSync('Mechanics/Characters/OCCUPATION-INDEX.json','utf8')).profiles;
const inv=JSON.parse(fs.readFileSync('World/Equipment-and-Commerce/STARTING-INVENTORIES.json','utf8')).byOccupation;
const cat=fs.readFileSync('World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md','utf8');
const pairs=(s,re)=>[...s.matchAll(re)].map(m=>[m[1].trim(),Number(m[2])]);
const sections=txt.split('\n## ').slice(1).filter(s=>/\(.*, O-\d+\)/.test(s.split('\n')[0]));
eq(sections.length,10,'ten pregens');
const M=L=>L===0?0:2**(L-1);const ROM={I:1,II:2,III:3,IV:4,V:5};
for(const sec of sections){
  const head=sec.split('\n')[0];const oid=head.match(/(O-\d+)\)/)[1];const nm=head.split(' — ')[0];
  const A=Object.fromEntries(pairs(sec.match(/\*\*Attributes:\*\* (.*?) \(total/)[1],/([A-Z]{3}) (\d+)/g));
  eq(Object.keys(A).join(),'STR,CON,DEX,INT,PER,WIL,PRE',nm+' seven attributes');
  eq(Object.values(A).reduce((a,b)=>a+b,0),350,nm+' total');
  ok(Object.values(A).every(v=>v>=15&&v<=80),nm+' range');
  const dtxt=sec.match(/\*\*Derived:\*\* (.*)/)[1];const D=Object.fromEntries([...dtxt.matchAll(/(Health|Stamina|Resilience|Initiative|Movement|Recovery|Walk m\/round) (\d+(?:\.\d)?)/g)].map(m=>[m[1],Number(m[2])]));
  const {STR,CON,DEX,INT,PER,WIL}=A;const Mv=Math.floor((STR+DEX+CON)/3);
  const exp={Health:Math.floor((STR+CON)/10),Stamina:Math.floor((CON+WIL)/2),Resilience:Math.floor((WIL+CON)/2),Initiative:Math.floor((DEX+PER)/2),Movement:Mv,Recovery:Math.floor((2*CON+WIL)/3),'Walk m/round':Math.max(1,Math.floor(Mv/5))};
  for(const [k,v] of Object.entries(exp))eq(D[k],v,nm+' '+k);
  const cm=dtxt.match(/Carry (\d+) lb (\d+) oz/);ok(cm,nm+' carry is recorded in pounds and ounces');if(cm)eq(Number(cm[1])*16+Number(cm[2]),Math.floor(STR*1.10231*16+1e-9),nm+' carry lb/oz = floor(STR x 1.10231 lb to the ounce)');ok(!/\bkg\b/.test(dtxt),nm+' no kilogram carry value');
  const sk=sec.match(/\*\*Skills \(underlying.*?\*\* (.*?)\n\*Others at base.*?\*\s*(.*?)\n/s);
  const S1=Object.fromEntries(pairs(sk[1],/([A-Za-z ]+?) (\d+)/g)),S2=Object.fromEntries(pairs(sk[2],/([A-Za-z ]+?) (\d+)/g));const all={...S1,...S2};
  for(const s of Object.keys(GOV))ok(s in all,nm+' has '+s);
  for(const [s,v] of Object.entries(all)){ok(GOV[s],nm+' unknown '+s);ok(v<=85,nm+' cap '+s);if(s in S2)eq(v,Math.floor(A[GOV[s]]/2),nm+' base '+s)}
  const oc=sec.match(/\*\*Occupational allocation:\*\* (.*?)\.\s+\*\*Personal general:\*\* (.*?)\.\s/s);
  const O=pairs(oc[1],/([A-Za-z ]+?) \+(\d+)/g),P=pairs(oc[2],/([A-Za-z ]+?) \+(\d+)/g);
  eq(O.reduce((a,b)=>a+b[1],0),100,nm+' occ 100');eq(P.reduce((a,b)=>a+b[1],0),100,nm+' personal 100');
  ok(O.every(x=>x[1]<=30),nm+' occ max 30');ok(P.every(x=>x[1]<=20),nm+' personal max 20');
  const prof=idx.find(p=>p.id===oid);eq(JSON.stringify(O),JSON.stringify(prof.primarySkills.map(s=>[s.skill,s.points])),nm+' profile allocation');
  const om=Object.fromEntries(O),pm=Object.fromEntries(P);
  for(const s of new Set([...Object.keys(om),...Object.keys(pm)]))eq(all[s],Math.floor(A[GOV[s]]/2)+(om[s]||0)+(pm[s]||0),nm+' stated '+s);
  const rows=[...sec.matchAll(/\| ([GP]-\d+) \| .*? \| .*? \| (\d) \| (\d) \| (\d) \| \+(\d+) \| (\d+) \|/g)].map(m=>m.slice(1).map((v,i)=>i?Number(v):v));
  let spent=0,cdr=0;const grants={};
  for(const [id,c,g,f,b,pc] of rows){eq(c*(M(f)-M(g)),pc,nm+' cost '+id);eq(b,[0,0,5,10,15,20][f],nm+' bonus '+id);spent+=pc;cdr+=100*c*(2**f-1);if(g>0)grants[id]=g}
  eq(spent,10,nm+' budget fully spent');eq(Number(sec.match(/Personal competency points spent: \*\*(\d+) of/)[1]),spent,nm+' spent');
  eq(Number(sec.match(/Character CDR: \*\*(\d+)\*\*/)[1]),cdr,nm+' CDR');
  eq(JSON.stringify(Object.entries(grants).map(([id,g])=>[id,g]).sort()),JSON.stringify(prof.baselineGrants.map(x=>[x.id,x.level]).sort()),nm+' baseline grants');
  const kit=[...sec.match(/\*\*Kit \(ordinary tier\):\*\* (.*?)\n/)[1].matchAll(/EQ-\d+/g)].map(m=>m[0]);
  eq(kit.join(),inv[oid].items.join(),nm+' kit');for(const k of kit)ok(cat.includes(k),nm+' catalogue '+k);
  for(const f of ['Background and personal stakes','Relationship:','Usable contact:','Access record:','Finances and obligations:','Immediate goal','GM setup required'])ok(sec.includes(f),nm+' field '+f);
  ok(!/\bPHY\b|\bAGI\b/.test(sec),nm+' no five-attribute model');
}
console.log(checks+' pregen canon assertions passed');
