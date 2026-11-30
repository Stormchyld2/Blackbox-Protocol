let checks=0;
const eq=(a,b)=>{if(a!==b)throw Error('expected '+b+' got '+a);checks++};
const armor=pieces=>Math.min(3,pieces.reduce((a,b)=>a+b,0));
const loss=(base,profile,degree,pieces)=>Math.max(0,base+profile+degree-armor(pieces));
eq(armor([]),0);eq(armor([1]),1);eq(armor([1,1]),2);eq(armor([2,1]),3);eq(armor([2,2]),3);eq(armor([3,3,3]),3);
for(let a=0;a<=3;a++)for(let b=0;b<=3;b++){eq(armor([a,b])>=0&&armor([a,b])<=3,true);}
// 12 -> base 3, Moderate +1, Strong +1: armor 2 -> 3 HP (matches GM-02 example); stacked 1+1 gives same
eq(loss(3,1,1,[2]),3);eq(loss(3,1,1,[1,1]),3);eq(loss(3,1,1,[2,2]),2);eq(loss(1,0,0,[2,2]),0);
console.log(checks+' F12 stacked armor reference assertions passed');
