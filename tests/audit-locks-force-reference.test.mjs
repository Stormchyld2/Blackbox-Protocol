import {catDist,expectedIntervals,clashRound,winProb} from '../tools/audit/audit-numbers.mjs';
let checks=0;const eq=(a,b,m)=>{if(a!==b)throw Error((m||'')+' expected '+b+' got '+a);checks++};const near=(a,b,t,m)=>{if(Math.abs(a-b)>t)throw Error((m||'')+' expected ~'+b+' got '+a);checks++};
for(let t=1;t<=99;t++){const d=catDist(t);eq(Object.values(d).reduce((a,b)=>a+b,0),100,'dist '+t);eq(d.cs,1);eq(d.cf,1);eq(d.cs+d.ex+d.st+d.sd,t,'success count '+t);}
// lock pace (R02 default setback), documented in Development/Audits/AUDIT-LOCKS-FORCE-PREGENS-2026-12-01.md
const grades=[[0,3],[-10,6],[-20,6],[-30,10]];
const table={30:[6.9,19.2,38.6,339.7],45:[4.6,11.1,15.6,42.2],60:[3.4,7.7,9.6,20.7],75:[2.8,5.9,7.0,13.9]};
for(const [s,row] of Object.entries(table))grades.forEach(([m,N],i)=>near(expectedIntervals(Number(s)+m,N),row[i],0.06,'lock '+s+' g'+(i+1)));
// force clash: equal sides are symmetric, larger force favoured
const q=clashRound(50,50);near(q.aWins,q.bWins,1e-9,'symmetry');near(q.aWins,0.325,0.0005);near(q.none,0.35,0.0005);
for(const [a,b,p] of [[2,1,0.827],[3,2,0.805],[4,3,0.803],[3,1,0.958],[5,3,0.949],[5,1,0.998]])near(winProb(a,b,50+10*Math.min(3,a-b),50),p,0.002,a+'v'+b);
near(winProb(3,3,50,50),0.5,1e-9,'equal');
console.log(checks+' lock/force audit assertions passed');
