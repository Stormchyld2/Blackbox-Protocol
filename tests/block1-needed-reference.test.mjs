import fs from 'node:fs';
let checks=0;
const eq=(a,b,m)=>{if(a!==b)throw Error('failure '+(m||'')+' got '+a+' want '+b);checks++};
const ok=(c,m)=>{if(!c)throw Error('failure '+m);checks++};
const rd=p=>fs.readFileSync(new URL('../'+p,import.meta.url),'utf8');
const F11A=rd('docs/rules/core-rules/F11A-Standard-Actions.md');
const F14A=rd('docs/rules/core-rules/F14A-Fear-and-Pressure-Examples.md');
const F28A=rd('docs/rules/publishing-and-tools/F28A-Hero-Resource-and-Shared-Resolve.md');
const F15A=rd('docs/rules/world-systems/F15A-Physical-Security-and-Entry.md');
const F15B=rd('docs/rules/world-systems/F15B-Technology-Intrusion.md');
for(const [n,t] of Object.entries({F11A,F14A,F28A,F15A,F15B})){
  ok(n==='F15A'?/Stage 1 task scope and retention of existing skills and competencies are owner-approved/.test(t)&&/granular procedures remain proposed/.test(t):n==='F15B'?/three-state alert scope and fictional causality are owner-approved/.test(t)&&/granular procedures remain proposed/.test(t):/Proposed/.test(t),n+' approval boundary');
  ok(/judgment-call register/i.test(t),n+' has a judgment-call register');
  ok(/\(P\)/.test(t),n+' marks judgment calls');
}
// R06 categories for a D100 target T (1..99)
const cats=T=>{const ex=Math.max(0,Math.floor(T/5)-1),st=Math.max(0,Math.floor(T/2)-Math.max(1,Math.floor(T/5))),sd=T-Math.max(1,Math.floor(T/2));return {crit:1,ex,st,sd,succ:1+ex+st+sd,fail:99-T,cf:1}};
for(let T=1;T<=99;T++){const c=cats(T);eq(c.crit+c.ex+c.st+c.sd+c.fail+c.cf,100,'R06 total '+T);}
// Edge: +10 clamped to 99
const edge=T=>Math.min(99,T+10);
for(const [T,gain] of [[30,10],[50,10],[70,10],[90,9]]){eq(edge(T)-T,gain,'edge '+T);}
for(let T=1;T<=99;T++){eq(edge(T)<=99,true,'clamp');ok(edge(T)>=T,'edge monotonic');}
// Steady halves, rounded down
for(const [s,h] of [[5,2],[10,5],[20,10],[25,12]])eq(Math.floor(s/2),h,'steady '+s);
ok(/approved by Jason 2026-11-30/i.test(F28A),'F28A approval recorded');
ok(/\*\*2\*\*/.test(F28A)&&/maximum held is \*\*3\*\*/.test(F28A),'resolve refresh and cap documented');
// Help cap equals R02 cap (+5 each, two helpers, +10 total)
eq(5*2,10,'help cap');ok(/never exceeds \+10/.test(F11A),'help cap text');
// Standard actions list has all new rows
for(const a of ['Aim','Help','Hide','Take cover','Use item','Operate or interact'])ok(F11A.includes('**'+a+'**'),a+' on list');
// F14 formulas for the worked table (P=50)
const P=50,strained=Math.max(1,Math.ceil(P/2)),pressured=Math.max(1,P),over=Math.max(1,Math.min(100,P+25));
const band=s=>s>=over?'Overwhelmed':s>=pressured?'Pressured':s>=strained?'Strained':'Composed';
const gain=(i,r)=>r==='crit'?0:r==='strong'?0:r==='success'?Math.floor(i/2):r==='fail'?i:i+5;
eq(gain(5,'fail'),5);eq(gain(10,'success'),5);eq(gain(10,'fail'),10);eq(gain(20,'fail'),20);eq(gain(20,'cfail'),25);
eq(band(0+gain(20,'cfail')),'Strained','crit fail band');eq(band(40+gain(20,'fail')),'Pressured','stacked band');
for(const t of ['Low pressure (intensity 5)','Moderate pressure (intensity 10)','High pressure (intensity 20)'])ok(F14A.includes(t),t);
const tier=(i,d)=>Math.min(20,Math.max(5,d>0?(i===5?10:20):(i===20?10:5)));
eq(tier(20,-1),10);eq(tier(10,-1),5);eq(tier(5,-1),5);eq(tier(5,1),10);eq(tier(10,1),20);eq(tier(20,1),20);
// Security grade tables
const table=(t,header)=>{const lines=t.split('\n');const i=lines.findIndex(l=>l.startsWith(header));let r=[];for(let k=i+2;k<lines.length&&lines[k].startsWith('|');k++)r.push(lines[k].split('|').map(c=>c.trim()));return r};
for(const [name,txt] of [['F15A',F15A],['F15B',F15B]]){
  const rows=table(txt,'| Grade |');
  eq(rows.length,5,name+' five grades');
  const targets=[],diffs=[];
  rows.forEach((c,i)=>{eq(parseInt(c[1]),i,name+' grade index');});
  rows.slice(1).forEach(c=>{targets.push(Number((c[4].match(/\d+/)||[0])[0]));});
  for(let i=1;i<targets.length;i++)ok(targets[i]>=targets[i-1],name+' targets nondecreasing');
  ok(/Standard \(0\)/.test(rows[1][3]),name+' grade 1 standard');ok(/\(−10\)/.test(rows[2][3]),name+' grade 2');ok(/\(−20\)/.test(rows[3][3]),name+' grade 3');ok(/\(−30\)/.test(rows[4][3]),name+' grade 4');
  ok(/Routine/.test(rows[0][3]),name+' grade 0 routine');
}
// R02 progress: worked examples
const prog={cs:4,ex:3,st:2,sd:1,f:0,cf:0};
eq([prog.st,prog.sd,prog.f,prog.sd,prog.st].reduce((a,b)=>a+b),6,'F15A example');
eq([prog.sd,prog.f,prog.st,prog.sd,prog.sd,prog.sd].reduce((a,b)=>a+b),6,'F15B example');
eq(60-10+5,55,'F15B example target');eq(55-10,45,'F15A example target');
// Alert state machine
const raise=(a,{fail,monitored,critfail,r04})=>{const up=(fail&&monitored)||critfail||r04;return up?Math.min(2,a+1):a};
eq(raise(0,{fail:true,monitored:false}),0,'unmonitored failure');eq(raise(0,{fail:true,monitored:true}),1,'monitored failure');
eq(raise(1,{critfail:true}),2,'critical failure');eq(raise(2,{critfail:true}),2,'cap');eq(raise(0,{r04:true}),1,'R04');eq(raise(1,{}),1,'success');
console.log('block1 needed: '+checks+' checks passed');
