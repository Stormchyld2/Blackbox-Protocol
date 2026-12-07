import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=name=>JSON.parse(readFileSync('World/Equipment-and-Commerce/'+name+'.json','utf8'));
test('Core inventory preserves canonical product and seller identities and reconciled data',()=>{
 const d=read('CORE-INVENTORY-CATALOGUE'),r6=read('MARKET-CATALOGUE-R6'),r7=read('MARKET-RECONCILIATION-R7'),r9=read('MARKET-VEHICLES-R9'),r10=read('MARKET-RETAIL-ACCESS-R10');
 const pair=x=>JSON.stringify([x.retailer_id,x.product_id]);
 const products=new Map(d.products.map(p=>[p.id,p])),listings=new Map(d.listings.map(l=>[pair(l),l]));
 assert.deepEqual(d.eras,['core','signal-lost']);
 assert.equal(d.products.length,2274);assert.equal(products.size,2274);
 assert.equal(d.listings.length,2360);assert.equal(listings.size,2360);
 assert.deepEqual(d.retailers,r6.retailers);
 const a=new Map(r7.records.map(x=>[x.id,x])),b=new Map(r9.records.map(x=>[x.id,x])),c=new Map(r10.records.map(x=>[pair(x),x]));
 for(const p of r6.products){
  const x=a.get(p.id),y=b.get(p.id),expected={...p,...x};
  if(x)expected.availability=x.era_availability;
  if(y)Object.assign(expected,{...y,vehicle_profile_candidate:y.profile_candidate,vehicle_profile_status:y.profile_status});
  const got={...products.get(p.id)};
  if(!expected.availability){ // expansion product: creator-approved category default, Proposed (2026-12-07)
   assert.equal(got.availability_status,'proposed',p.id);assert.ok(got.availability_category&&got.availability_rule,p.id);
   expected.availability=got.availability;
  }
  delete got.availability_status;delete got.availability_category;delete got.availability_rule;
  assert.deepEqual(got,expected,p.id);
 }
 for(const l of r6.listings){
  const access=c.get(pair(l));assert.ok(access);
  const pl=products.get(l.product_id),want={...l,...access};
  if(!want.era_availability)want.era_availability=pl.availability;
  assert.deepEqual(listings.get(pair(l)),want);
  assert.equal(access.live_stock,null);assert.equal(access.public_checkout,false);assert.equal(access.brand_review,false);
  assert.ok(products.has(l.product_id));
 }
 assert.equal(d.products.filter(x=>x.inventory_kind==='vehicle_asset').length,130);
 assert.match(d.status,/not released/);
});
