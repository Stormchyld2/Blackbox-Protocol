let checks=0;
const eq=(a,b)=>{if(a!==b)throw Error('expected '+b+' got '+a);checks++};
const im=i=>Math.floor((i-50)/10);
const table={15:-4,19:-4,20:-3,29:-3,30:-2,39:-2,40:-1,49:-1,50:0,59:0,60:1,69:1,70:2,79:2,80:3};
for(const [i,v] of Object.entries(table))eq(im(+i),v);
for(let dex=15;dex<=80;dex++)for(let per=15;per<=80;per++){const i=Math.floor((dex+per)/2);eq(im(i)>=-4&&im(i)<=3,true);}
// order: score desc, then initiative stat, then PER; remaining ties are simultaneous
const order=ps=>[...ps].sort((a,b)=>b.score-a.score||b.init-a.init||b.per-a.per);
const sim=(a,b)=>a.score===b.score&&a.init===b.init&&a.per===b.per;
const A={id:'A',score:14,init:52,per:50},B={id:'B',score:14,init:55,per:55},C={id:'C',score:14,init:52,per:50},D={id:'D',score:18,init:30,per:30};
eq(order([A,B,C,D]).map(p=>p.id).join(''),'DBAC');eq(sim(A,C),true);eq(sim(A,B),false);
// head-to-head odds for a 2-point gap
let w=0,t=0;for(let a=1;a<=20;a++)for(let b=1;b<=20;b++){if(a+2>b)w++;else if(a+2===b)t++;}
eq(w,229);eq(t,18);
// surprise: round 1 budget
const budget=(surprised,round)=>surprised&&round===1?{main:0,move:0,reaction:0}:{main:1,move:1,reaction:1};
eq(budget(true,1).main+budget(true,1).move+budget(true,1).reaction,0);
eq(budget(true,2).main,1);eq(budget(false,1).reaction,1);
const effect=(flags)=>flags.some(f=>f)&&!flags.every(f=>f);
eq(effect([true,false]),true);eq(effect([true,true]),false);eq(effect([false,false]),false);
// joiner: acts this round only if score places them after the current turn
const joinRound=(score,current)=>score<current?'this':'next';
eq(joinRound(8,12),'this');eq(joinRound(15,12),'next');
// delay: new score just below the slot; ready: main action, reaction spent, expires
const delay=(slot)=>slot-0.5;eq(delay(10)<10&&delay(10)>9,true);
const ready=(main,reaction)=>main===1&&reaction===1?{main:0,reaction:0}:null;eq(ready(1,1).reaction,0);eq(ready(0,1),null);
console.log(checks+' F11 initiative reference assertions passed');
