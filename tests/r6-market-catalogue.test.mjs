import test from 'node:test';
import {execFileSync} from 'node:child_process';
test('R6 canonical catalogue matches validated source inputs',()=>{execFileSync(process.execPath,['scripts/build-market-catalogue-r6.mjs','--check'],{stdio:'inherit'});});

import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
test('R8 catalogue identity, package and unit consistency',()=>{
 const d=JSON.parse(readFileSync('notes/MARKET-CATALOGUE-R6.json','utf8'));
 const exp=d.products.filter(x=>x.id.startsWith('EXP-'));
 const normalize=s=>s.normalize('NFKC').toLowerCase().replace(/[–—]/g,'-').replace(/\s+/g,' ').trim();
 assert.equal(exp.length,1329);
 assert.equal(new Set(d.products.map(x=>x.id)).size,2274);
 assert.equal(new Set(d.products.map(x=>normalize(x.name))).size,2274);
 assert.equal(new Set(d.listings.map(x=>x.retailer_id+'|'+x.product_id)).size,2376);
 for(const x of exp){assert.ok(Number.isSafeInteger(x.price_cents)&&x.price_cents>0,x.id);assert.ok(Number.isSafeInteger(x.weight_oz)&&x.weight_oz>0,x.id);assert.ok(x.package&&x.package!=='One named retail unit or stated package',x.id);assert.equal(x.weight_display,Math.floor(x.weight_oz/16)+' lb '+x.weight_oz%16+' oz',x.id);}
 for(const id of ['EXP-1146','EXP-1147'])assert.equal(exp.find(x=>x.id===id).archetype,null,id);
});
test('R7 reconciliation overlay matches integrated catalogue',()=>{execFileSync(process.execPath,['scripts/build-market-reconciliation-r7.mjs','--check'],{stdio:'inherit'});});
