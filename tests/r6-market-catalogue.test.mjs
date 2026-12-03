import test from 'node:test';
import {execFileSync} from 'node:child_process';
test('R6 canonical catalogue matches validated source inputs',()=>{execFileSync(process.execPath,['scripts/build-market-catalogue-r6.mjs','--check'],{stdio:'inherit'});});

import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
test('R8 catalogue identity, package and unit consistency',()=>{
 const d=JSON.parse(readFileSync('World/Equipment-and-Commerce/MARKET-CATALOGUE-R6.json','utf8'));
 const exp=d.products.filter(x=>x.id.startsWith('EXP-'));
 const normalize=s=>s.normalize('NFKC').toLowerCase().replace(/[–—]/g,'-').replace(/\s+/g,' ').trim();
 assert.equal(exp.length,1329);
 assert.equal(new Set(d.products.map(x=>x.id)).size,2274);
 assert.equal(new Set(d.products.map(x=>normalize(x.name))).size,2274);
 assert.equal(new Set(d.listings.map(x=>x.retailer_id+'|'+x.product_id)).size,2360);
 for(const x of exp){assert.ok(Number.isSafeInteger(x.price_cents)&&x.price_cents>0,x.id);assert.ok(Number.isSafeInteger(x.weight_oz)&&x.weight_oz>0,x.id);assert.ok(x.package&&x.package!=='One named retail unit or stated package',x.id);assert.equal(x.weight_display,Math.floor(x.weight_oz/16)+' lb '+x.weight_oz%16+' oz',x.id);}
 for(const id of ['EXP-1146','EXP-1147'])assert.equal(exp.find(x=>x.id===id).archetype,null,id);
});
test('R7 reconciliation overlay matches integrated catalogue',()=>{execFileSync(process.execPath,['scripts/build-market-reconciliation-r7.mjs','--check'],{stdio:'inherit'});});


test('R8 explicit package mass and comparable product review',()=>{
 const d=JSON.parse(readFileSync('World/Equipment-and-Commerce/RETAIL-EXPANSION-DRAFT.json','utf8'));
 const groups=new Map();
 for(const x of d.products){
  const m=x.package.match(/(\d+).*?(\d+(?:\.\d+)?)\s*oz net each/i);
  if(m) assert.ok(x.weight_oz>=Number(m[1])*Number(m[2]),x.id+' gross weight below net content');
  if(x.inventory_class==='vehicle_asset') continue;
  const v=x.name.match(/^(.*?)\s+[—–-]\s+(\d+(?:\.\d+)?)\s*(lb|oz|pack|count|piece|inch|ft|wh|ah|gal|gallon|liter|ml)\b/i);
  if(!v)continue;
  const k=[v[1].toLowerCase(),v[3].toLowerCase(),x.department,x.manufacturer].join('|');
  if(!groups.has(k))groups.set(k,[]);
  groups.get(k).push({id:x.id,n:Number(v[2]),price:x.price_cents,weight:x.weight_oz});
 }
 const flags=[];
 for(const g of groups.values()){
  g.sort((a,b)=>a.n-b.n);
  for(let i=1;i<g.length;i++){const a=g[i-1],b=g[i];if(b.n>a.n&&(b.price<a.price||b.weight<a.weight))flags.push([a.id,b.id]);}
 }
 console.log('R8 comparable variant review flags (not automatic failures):',JSON.stringify(flags));
});

test('R9 vehicle reconciliation matches approved profile references',()=>{execFileSync(process.execPath,['scripts/build-market-vehicles-r9.mjs','--check'],{stdio:'inherit'});});

test('R10 retail access preserves canonical listings and unresolved stock',()=>{execFileSync(process.execPath,['scripts/build-market-retail-access-r10.mjs','--check'],{stdio:'inherit'});});
