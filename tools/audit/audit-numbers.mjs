// Exact enumeration for the lock/security grade and force-clash audit (2026-12-01).
// Usage: node tools/audit/audit-numbers.mjs   (prints markdown tables)
export const clamp=(t)=>Math.max(1,Math.min(99,t));
export const cat=(t,r)=>{t=clamp(t);if(r===1)return 'cs';if(r===100)return 'cf';if(r<=Math.floor(t/5))return 'ex';if(r<=Math.floor(t/2))return 'st';if(r<=t)return 'sd';return 'f'};
const PROG={cs:4,ex:3,st:2,sd:1,f:0,cf:0};
export const catDist=(t)=>{const d={cs:0,ex:0,st:0,sd:0,f:0,cf:0};for(let r=1;r<=100;r++)d[cat(t,r)]++;return d};
// Expected intervals to reach target N, critical failure loses 1 progress (R02 default), no overflow benefit
export function expectedIntervals(t,N,cfLoss=1){
  const d=catDist(t);const E=new Array(N+1).fill(0);
  for(let it=0;it<20000;it++){for(let p=N-1;p>=0;p--){let s=1;for(const k of Object.keys(d)){const q=d[k]/100;if(k==='cf')s+=q*E[Math.max(0,p-cfLoss)];else s+=q*(p+PROG[k]>=N?0:E[p+PROG[k]]);}E[p]=s;}}
  return E[0];
}
export const rank={cs:5,ex:4,st:3,sd:2,f:1,cf:0};
// One clash round: returns per-round probabilities that A inflicts loss (1 or 2), B inflicts loss, or neither
export function clashRound(tA,tB){
  let a=0,b=0,n=0,a2=0,b2=0;
  for(let ra=1;ra<=100;ra++)for(let rb=1;rb<=100;rb++){
    const ca=cat(tA,ra),cb=cat(tB,rb);const ma=clamp(tA)-ra,mb=clamp(tB)-rb;
    let w=null;
    if(rank[ca]!==rank[cb])w=rank[ca]>rank[cb]?'A':'B';else if(ma!==mb&&rank[ca]>=2)w=ma>mb?'A':'B';
    if(!w){n++;continue}
    const wc=w==='A'?ca:cb;const margin=Math.abs(ma-mb);
    let loss=0;if(wc==='cs'||wc==='cf')loss=wc==='cs'?2:0;else if(wc==='ex'||wc==='st')loss=1;else if(wc==='sd')loss=margin>=20?1:0;
    if(loss===0){n++;continue}
    if(w==='A'){a++;if(loss===2)a2++}else{b++;if(loss===2)b2++}
  }
  const T=10000;return {aWins:a/T,bWins:b/T,none:n/T,aCrit:a2/T,bCrit:b2/T};
}
export function roundsToRout(rA,rB,tA,tB){ // expected rounds until a side reaches 0 (losses to a side from the other's win)
  const q=clashRound(tA,tB);const memo=new Map();
  const f=(x,y,depth=0)=>{if(x<=0||y<=0)return 0;const k=x+','+y;if(memo.has(k))return memo.get(k);
    // A wins: B loses 1 (or 2 with crit); B wins: A loses
    const pa1=q.aWins-q.aCrit,pa2=q.aCrit,pb1=q.bWins-q.bCrit,pb2=q.bCrit,pn=q.none;
    // solve E = 1 + pn*E + sum(...) => E = (1 + sum)/(1-pn)
    const s=pa1*f(x,y-1)+pa2*f(x,y-2)+pb1*f(x-1,y)+pb2*f(x-2,y);
    const v=(1+s)/(1-pn);memo.set(k,v);return v};
  return f(rA,rB);
}
if(process.argv[1]&&process.argv[1].endsWith('audit-numbers.mjs')){
  console.log('Lock pace: expected intervals to open (R02 default setback), by skill and grade');
  const grades=[[1,0,3],[2,-10,6],[3,-20,6],[4,-30,10]];
  console.log('| Skill target (before grade) | G1 (0, 3) | G2 (−10, 6) | G3 (−20, 6) | G4 (−30, 10) |');
  for(const s of [30,45,60,75]){console.log('| '+s+' | '+grades.map(([g,m,N])=>expectedIntervals(s+m,N).toFixed(1)).join(' | ')+' |')}
  console.log('Force clash (leader skill 50 each):');
  for(const d of [0,1,2,3,4]){const m=Math.min(30,10*d);const q=clashRound(50+m,50);console.log(d,JSON.stringify(q));}
  for(const [rA,rB] of [[3,3],[4,3],[5,3],[2,3]]){const d=Math.max(-3,Math.min(3,rA-rB));const tA=50+(d>0?10*Math.min(3,d):0),tB=50+(d<0?10*Math.min(3,-d):0);console.log(rA,rB,roundsToRout(rA,rB,tA,tB).toFixed(1));}
}
export function winProb(rA,rB,tA,tB){
  const q=clashRound(tA,tB);const memo=new Map();
  const pa1=q.aWins-q.aCrit,pa2=q.aCrit,pb1=q.bWins-q.bCrit,pb2=q.bCrit,pn=q.none;
  const f=(x,y)=>{if(y<=0)return 1;if(x<=0)return 0;const k=x+','+y;if(memo.has(k))return memo.get(k);
    const v=(pa1*f(x,y-1)+pa2*f(x,y-2)+pb1*f(x-1,y)+pb2*f(x-2,y))/(1-pn);memo.set(k,v);return v};
  return f(rA,rB);
}
if(process.argv[1]&&process.argv[1].endsWith('audit-numbers.mjs')){
  console.log('P(larger force routs the smaller first), equal leaders (50):');
  for(const [a,b] of [[2,1],[3,2],[4,3],[3,1],[5,3],[5,1]]){const d=Math.min(3,a-b);console.log(a,'v',b,winProb(a,b,50+10*d,50).toFixed(3));}
  console.log('Same-rating, leader 60 vs 40:',winProb(3,3,60,40).toFixed(3),' +10 surprise round only effects skipped');
}
