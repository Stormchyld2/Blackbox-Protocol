import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=n=>JSON.parse(readFileSync('data/dead-zone/'+n+'.json','utf8'));
test('Dead Zone consolidated catalogue preserves supplier references and proposal status',()=>{
 const d=read('DEAD-ZONE-CATALOGUE'),b=read('supplier-branches'),m=read('supplier-master-inventories'),e=read('equipment-catalogue.proposed'),p=read('settlement-pricing.proposed'),c=read('commerce-channels.proposed'),o=read('supplier-operations.proposed');
 const unique=(rows,key)=>{const map=new Map(rows.map(x=>[key(x),x]));assert.equal(map.size,rows.length);return map};
 assert.equal(d.era,'dead-zone');assert.deepEqual(d.chains,b.chains);assert.deepEqual(d.settlements,b.settlements);assert.deepEqual(d.inventories,m.inventories);
 const products=unique(d.products,x=>x.id),locals=unique(d.localItems,x=>x.id),masters=unique(d.inventories,x=>x.inventoryId),chains=unique(d.chains,x=>x.id);
 assert.equal(products.size,631);assert.equal(locals.size,176);assert.equal(chains.size,15);assert.equal(masters.size,15);
 const branches=unique(d.settlements.flatMap(s=>s.branches),x=>x.id);assert.equal(branches.size,283);assert.equal(d.settlements.length,78);
 for(const id of locals.keys())assert.ok(!products.has(id));
 for(const x of d.inventories){assert.equal(chains.get(x.chainId).masterInventoryId,x.inventoryId);unique(x.items,y=>y.sku);for(const y of x.items)assert.ok(products.has(y.sku));for(const id of x.localItemIds)assert.ok(locals.has(id));}
 for(const b of branches.values())assert.equal(chains.get(b.chainId).masterInventoryId,b.masterInventoryId);
 for(const x of e.legacyItems)assert.deepEqual(products.get(x.id).deadZoneEquipment,x);
 for(const x of e.localItems)assert.deepEqual(locals.get(x.id).deadZoneEquipment,x);
 for(const x of m.localItems)for(const [k,v] of Object.entries(x))assert.deepEqual(locals.get(x.id)[k],v);
 for(const x of p.items)assert.deepEqual((products.get(x.itemId)??locals.get(x.itemId)).pricing,x);
 for(const x of c.items){assert.deepEqual((products.get(x.itemId)??locals.get(x.itemId)).commerceChannel,x);assert.equal(x.stockGuaranteed,false);}
 assert.deepEqual(d.settlementPricingProfiles,p.settlementProfiles);assert.deepEqual(d.pricingCoverage,p.coverage);assert.deepEqual(d.negotiatedBarterHolds,p.negotiatedBarterHolds);
 assert.deepEqual(d.commerceCoverage,c.coverage);assert.deepEqual(d.supplierOperations,o.branches);assert.ok(d.supplierOperations.every(x=>x.stock.quantity===null));
 assert.deepEqual(d.settlementPayments,read('settlement-payments.proposed').settlements);
 assert.deepEqual(d.proprietorIdentities,read('proprietor-identities.proposed').proprietors);
 assert.ok(d.products.every(x=>!Object.hasOwn(x,'price_cents')&&!Object.hasOwn(x,'stock_default')));
 assert.equal(d.sourceMetadata['equipment-catalogue.proposed.json'].status,'proposed');
});
