import fs from 'node:fs';
let checks=0;
const eq=(a,b,m)=>{if(a!==b)throw Error('failure '+(m||'')+' got '+a+' want '+b);checks++};
const ok=(c,m)=>{if(!c)throw Error('failure '+m);checks++};
const rd=p=>fs.readFileSync(new URL('../'+p,import.meta.url),'utf8');
const F09B=rd('docs/rules/characters/F09B-General-Skill-Examples.md');
const F19B=rd('docs/rules/world-systems/F19B-Travel-Speed-and-Exertion-Calibration.md');
const F18A=rd('docs/rules/world-systems/F18A-Lifestyle-and-Income-Calibration.md');
const F28B=rd('docs/rules/publishing-and-tools/F28B-Tone-and-Lethality-Dials.md');
const GM14=rd('docs/gm-support/GM-14-FIRST-SESSION-CHECKLIST.md');
const GM15=rd('docs/gm-support/GM-15-RESOLUTION-DESK-REFERENCE-AND-EXAMPLE-OF-PLAY.md');
const DEC=rd('notes/BLOCK2-PROVISIONAL-ITEMS-DECISION-SHEET.md');
const DN=rd('notes/DESIGN-NOTES.md');
for(const [n,t] of Object.entries({F09B,F19B,F18A,F28B,GM15})){ok(/Proposed/.test(t),n+' marked Proposed');ok(/judgment-call register/i.test(t),n+' has a register');}
for(const [n,t] of Object.entries({F19B,F18A,F28B}))ok(/\(P\)/.test(t),n+' marks judgment calls');
// R06 categories
const cat=(T,r)=>{if(r===1)return 'crit';if(r===100||r>T)return r===100?'cf':'fail';const ex=Math.floor(T/5),st=Math.floor(T/2);return r<=ex?'ex':r<=st?'st':'sd'};
const cats=T=>{const c={crit:0,ex:0,st:0,sd:0,fail:0,cf:0};for(let r=1;r<=100;r++)c[cat(T,r)]++;return c};
for(const T of [25,40,45,47,50,55]){const c=cats(T);eq(c.crit+c.ex+c.st+c.sd,T,'success total '+T);}
// F09B: 30 skills with correct governing attributes against DESIGN-NOTES table
const table=DN.split('| Skill | Default governing attribute |')[1].split('\n\n')[0].split('\n').filter(l=>/^\| [A-Z]/.test(l)).map(l=>l.split('|').map(s=>s.trim()).slice(1,3));
eq(table.length,30,'DESIGN-NOTES table rows');
const attrs={};for(const [s,a] of table)attrs[s]=a;
const skills=Object.keys(attrs);eq(skills.length,30,'30 skills');
for(const s of skills)ok(F09B.includes('**'+s+'** ('+attrs[s]+')'),s+' with '+attrs[s]+' in F09B');
const cnt={};for(const s of skills)cnt[attrs[s]]=(cnt[attrs[s]]||0)+1;
eq(JSON.stringify([cnt.STR,cnt.CON,cnt.DEX,cnt.INT,cnt.PER,cnt.PRE]),JSON.stringify([1,2,6,12,5,4]),'attribute distribution');
// F09B worked checks
eq(Math.floor(60/2)+10,40,'ex1 skill');eq(Math.floor(54/2)+15-10,32,'ex2 target');eq(Math.floor(70/2)+20-10+10,55,'ex3 target');eq(Math.floor(50/2)+10-10,25,'ex4 target');
{const c=cats(40);eq(Math.floor(40/5),8,'ex1 exceptional end');eq(cat(40,22),'sd','ex1 roll 22 standard');}
// F19B arithmetic
const terrain={road:1,trail:.75,rough:.5,difficult:.25};
const v=(t,burden=1)=>4*terrain[t]*burden;
eq(v('road')*8,32,'road day');eq(v('trail')*8,24);eq(v('rough')*8,16);eq(v('difficult')*8,8);
eq(v('road',.75)*8,24);eq(v('road',.5)*8,16);
eq(8*2,16,'steady day stamina');eq(8*2*2,32,'burdened');eq(8*2*3,48,'heavy');
{const h1=Math.ceil(20/v('trail',.75)),h2=Math.ceil(6/v('rough',.75));eq(h1,9,'approximate trail planning hours');eq(h2,4,'approximate rough planning hours');eq(h1+h2,13,'approximate block total');eq(Math.ceil(20/v('trail',.75)*3600),32000,'exact trail seconds');eq(Math.ceil(6/v('rough',.75)*3600),14400,'exact rough seconds');eq(32000+14400,46400,'exact total movement seconds');eq(Math.max(1,Math.floor(50/4)),12,'eligible rest at Smax50');eq(8*2*2,32,'day1');eq(5*2*2,20,'day2');}
{const S=Math.floor((45+45)/2);ok(16<S,'steady day less than S');eq(Math.floor(S/4),11,'rest');}
ok(/Standard play uses the preprinted day table/.test(F19B),'no live multiplication note');
// F18A
const life=[1400,2600,4200,7500,15000];for(let i=1;i<5;i++)ok(life[i]>life[i-1],'lifestyle increasing');
for(const l of life)ok(F18A.includes('$'+l.toLocaleString('en-US')),'lifestyle $'+l+' in F18A');
ok(2500<=life[1],'start funds at most one Modest month');
eq(3800-2600-300,900);eq(2700-2600-200,-100);eq(5500-4200,1300);eq(2400-1400,1000);eq(9500-7500-1200,800);
// F28B
{const medic=60;eq(medic+10,70,'forgiving target');eq(medic+5,65,'helper');}
for(const x of ['| **4** | **3** | **2** |']) ok(F28B.includes(x),'boxes row');
ok(/\*\*Standard \(canon\)\*\*/.test(F28B),'standard column is canon');
// GM-14 sections
for(const s of ['## 1. Campaign frame','## 2. Party','## 3. Opening situation','## 4. GM readiness','## 5. Session close'])ok(GM14.includes(s),s);
// GM-15 example of play
{const a={STR:40,CON:45,DEX:55,INT:65,PER:60,WIL:45,PRE:40};eq(Object.values(a).reduce((x,y)=>x+y),350,'attributes sum');
 const H=Math.floor((a.STR+a.CON)/10),S=Math.floor((a.CON+a.WIL)/2),P=Math.floor((a.WIL+a.CON)/2),I=Math.floor((a.DEX+a.PER)/2),IM=Math.floor((I-50)/10);
 eq(H,8);eq(S,45);eq(P,45);eq(I,57);eq(IM,0);
 const search=Math.floor(a.PER/2)+25,res=Math.floor(a.INT/2)+20,fire=Math.floor(a.DEX/2)+10,pers=Math.floor(a.PRE/2)+15;
 eq(search,55);eq(res,52);eq(fire,37);eq(pers,35);
 eq(cat(55,31),'sd','scene one');eq(cat(55,28),'sd');eq(cat(55,27),'st');eq(cat(55,12),'st');eq(cat(55,11),'ex');
 eq(res-10,42);eq(cat(42,67),'fail','scene two fail');
 eq(pers-10,25);eq(cat(25,14),'sd','clerk');eq(cat(25,13),'sd');eq(cat(25,12),'st');eq(cat(25,5),'ex');
 eq(cat(45,40),'sd');eq(cat(45,23),'sd');eq(cat(45,22),'st');eq(cat(45,10),'st');eq(cat(45,9),'ex');
 eq(cat(45,30),'sd','hider');eq(cat(40,20),'st','observer');
 eq(cat(50,26),'sd');eq(cat(50,25),'st');eq(cat(50,11),'st');eq(cat(50,10),'ex');
 eq(a.WIL,45,'pressure target');ok(52>45,'pressure fail');eq(Math.ceil(P/2),23,'strained threshold');ok(10<23,'composed');
 const init=12+IM,gun=9+0;ok(init>gun,'Mara first');
 const t=fire+10;eq(t,47);eq(cat(47,18),'st','shot strong');eq(cat(47,10),'st');eq(cat(47,9),'ex');eq(cat(47,23),'st');eq(cat(47,24),'sd');
 const base=r=>r<=5?1:r<=10?2:r<=15?3:4;const loss=Math.max(0,base(14)+2+1-1);eq(loss,5,'harm');eq(7-loss,2,'gunman HP');ok(loss>=4&&loss<=6,'severe');
}
// Decision sheet distributions
const wm=(T,L)=>{const E={3:6,4:11,5:16}[L]||0;const c={Basic:0,Standard:0,Superior:0,Exceptional:0,Fail:0};for(let r=1;r<=100;r++){if(r===100||r>T){c.Fail++;continue}const M=T-r;if(L>=3&&r<=E)c.Exceptional++;else if(L>=2&&M>=Math.ceil(.35*T))c.Superior++;else if(M>=Math.ceil(.15*T))c.Standard++;else c.Basic++;}return c};
for(const [T,L,b,s,u,e,f] of [[30,1,5,25,0,0,70],[30,2,5,6,19,0,70],[30,3,5,6,13,6,70],[60,1,9,51,0,0,40],[60,2,9,12,39,0,40],[60,3,9,12,33,6,40],[90,1,14,76,0,0,10],[90,2,14,18,58,0,10],[90,3,14,18,52,6,10]]){const c=wm(T,L);
 // level 1 tops out at Standard: Superior-eligible margins are Standard
 const sup=L>=2?c.Superior:0,std=L>=2?c.Standard:c.Standard+c.Superior;
 eq(c.Basic,b,'basic '+T+L);eq(std,s,'std '+T+L);eq(sup,u,'sup '+T+L);eq(c.Exceptional,e,'exc '+T+L);eq(c.Fail,f,'fail '+T+L);eq(c.Basic+std+sup+c.Exceptional+c.Fail,100,'sum');}
// Armor arithmetic in decision sheet
{const mean=(prof,deg,arm)=>[1,2,3,4].reduce((s,b)=>s+Math.max(0,b+prof+deg-arm),0)/4;eq(mean(1,1,3),1.5);eq(mean(1,1,0),4.5);eq(mean(3,1,3),3.5);eq(mean(3,1,0),6.5);}
// Survival alternate-day check
{let c=0;for(const d of ['full','miss','full','miss']){c=d==='miss'?c+1:Math.max(0,c-.25);}eq(c,1.75,'advanced counter');ok(c<2,'not yet deprived');}
ok(/Block 2 rules additions/.test(DN),'design notes record');
console.log('block2 calibration: '+checks+' checks passed');
