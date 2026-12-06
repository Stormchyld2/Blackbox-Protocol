import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=p=>readFileSync(new URL('../'+p,import.meta.url),'utf8');
const json=p=>JSON.parse(read('Mechanics/Crafting-and-Construction/'+p+'.json'));
test('F21 distinguishes approved roll-under rules from historical roll-high calibration',()=>{
 const s=read('Mechanics/Crafting-and-Construction/F21-Crafting-and-Manufacturing.md');
 // Block 5b (2026-12-06): the superseded roll-high table moved verbatim to the archive; it must not be in active rule text.
 assert.doesNotMatch(s,/Historical D100 roll-high quality table/);
 assert.match(s,/F21-CRAFTING-AMENDMENT-HISTORY-2026-11-25\.md/);
 const h=read('Development/Archives/F21-CRAFTING-AMENDMENT-HISTORY-2026-11-25.md');
 assert.match(h,/Historical D100 roll-high quality table \(not operational\)/);
 assert.match(s,/Approved roll-under workmanship thresholds/);
 assert.match(s,/35% and 15% margin boundaries were owner-approved/);
 assert.match(s,/Natural 100 is always critical failure and never Exceptional/);
 assert.match(s,/guaranteed Standard with no roll/);
 assert.match(s,/current R8–R10 seller\/stock and released catalogue data prevail/);
});
test('Recovered crafting data retains proposed status and consistent material references',()=>{
 const m=json('CRAFTING-MATERIALS-AND-DISCIPLINES');
 const p=json('CRAFTING-PURCHASE-REFERENCES');
 const c=json('CRAFTING-MARKETPLACE-CROSSWALK');
 const r=json('CRAFTING-RECIPES-CORE');
 assert.equal(m.disciplines.length,17);
 assert.equal(m.materials.length,85);
 assert.equal(p.material_packages.length,85);
 assert.equal(p.specialist_tool_candidates.length,16);
 assert.equal(r.recipes.length,50);
 assert.equal(r.output_definitions.length,33);
 assert.equal(c.source_count,945);
 assert.equal(c.unconditional_consumable_conversions.length,0);
 for(const d of [m,p,c,r])assert.match(d.status,/proposed/i);
 const ids=new Set(m.materials.map(v=>v.id));
 assert.equal(ids.size,85);
 for(const v of p.material_packages) assert.ok(ids.has(v.material_id),v.material_id);
 const disciplines=new Set(m.disciplines.map(v=>v.id));
 for(const v of r.recipes) assert.ok(disciplines.has(v.discipline_id),v.id);
 assert.equal(new Set(r.recipes.map(v=>v.id)).size,50);
});
