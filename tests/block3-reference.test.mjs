import fs from 'node:fs';
import assert from 'node:assert/strict';
const rd=p=>fs.readFileSync(new URL('../'+p,import.meta.url),'utf8');
const f='Rules/';
const h=rd(f+'World-Systems/F19C-Core-Environmental-Hazards.md');
const animals=rd('World/Setting/HAZARDS-AND-ANIMALS.md');
const mounts=rd(f+'World-Systems/F19A-Mounts-and-Animal-Travel.md');
const anomalies=rd('World/Setting/ANOMALY-CATALOGUE.md');
const worksheet=rd('Resources/GM-Support/GM-16-SESSION-ZERO.md');
const source=rd('Rules/CANON-AND-SESSION-ZERO.md');
const scenario=rd('Publications/Zero-Day/Manuscript/DEAD-AIR.md');
const pages=rd('Publications/Zero-Day/Manuscript/HANDOUT-PAGES.md');
const index=rd('Rules/README.md');
const glossary=rd('Rules/GLOSSARY-AND-RULES-INDEX.md');
const base=r=>Math.ceil(r/5);
assert.equal(base(12)+1-1,3);
assert.equal(Math.floor((base(12)+1)/2)-1,1);
assert.equal(Math.max(0,3-(base(12)+1)),0);
assert.equal(8-(base(12)+1),4);
assert.equal(Math.min(65,40),40);
for(const name of ['Fire','Drowning','Suffocation','Electricity','Radiation','Heat and cold'])assert.ok(h.includes('| '+name+' |'),name);
for(const id of new Set(h.match(/H-\d\d/g)))assert.ok(animals.includes('| '+id+' |'),id);
assert.equal([...animals.matchAll(/^\| AN-\d\d \|/gm)].length,12);
for(const [id,con,stam] of [['AN-01',40,20],['AN-02',60,30],['AN-03',65,32],['AN-05',45,22]]) {
 const row=animals.split('\n').find(l=>l.startsWith('| '+id+' |')).split('|').map(x=>x.trim());
 assert.equal(Number(row[4]),con);
 assert.equal(Math.floor(con/2),stam);
 assert.ok(mounts.split('\n').find(l=>l.startsWith('| '+id+' |')).includes('| '+stam+' |'));
}
assert.ok(mounts.includes('only supported riding animals'));
assert.ok(anomalies.includes('Eligible sleep and quiet rest recover stress normally under F14'));
assert.ok(anomalies.includes('physical recovery is blocked while exposed'));
const questions=source.split('### Worksheet topics')[1].split('### Output')[0].split('\n').filter(l=>/^\| [A-Z]/.test(l)&&!l.startsWith('| Topic'));
assert.equal(questions.length,11);
for(const row of questions){const cols=row.split('|').map(v=>v.trim());assert.ok(worksheet.includes('| '+cols[1]+' | '+cols[2]+' |'),cols[1]);}
assert.ok(rd('Rules/Characters/F07B-Languages.md').includes('DESIGN-NOTES §3.3'));
assert.ok(rd('Mechanics/Combat-and-Health/F13-Damage-Injuries-and-Recovery.md').includes('Optional less-lethal table (approved 2026-12-01; playtest required)'));
assert.ok(rd('Rules/Characters/F10-Advancement-and-Career-Evolution.md').includes('retain eligible marks and actual recorded rolls'));
for(const id of ['C1','C2','C3']){const row=scenario.split('\n').find(l=>l.startsWith('| '+id+' —'));assert.ok(row);assert.equal(row.split('|').filter(x=>x.trim()).length,4);}
for(let i=1;i<=7;i++)assert.ok(pages.includes('## H-'+i+' '));
for(const name of ['T. Lindqvist','R. Pruitt','C. Varga']){assert.ok(scenario.includes(name));assert.ok(pages.includes(name));}
for(const date of ['11 Mar','12 Mar','3 Mar','27 Feb','9 Mar'])assert.ok(pages.includes(date));
for(const p of ['F07B-Languages.md','F19C-Core-Environmental-Hazards.md','GM-16-SESSION-ZERO.md','DEAD-AIR.md','HANDOUT-PAGES.md'])assert.ok(index.includes(p),p);
assert.ok(glossary.includes('| Core hazard procedure | Core Rulebook | F19C |'));
assert.ok(glossary.includes('| Session Zero full procedure and worksheet | GM Handbook | GM-16 |'));
console.log('block3 source reference checks passed');
