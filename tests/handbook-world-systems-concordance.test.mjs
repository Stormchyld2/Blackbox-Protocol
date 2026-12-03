import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const read=p=>readFileSync(new URL('../'+(p==='F17A-Carry-Capacity-and-Encumbrance'?'Mechanics/Equipment-and-Economy/':'Rules/World-Systems/')+p+'.md',import.meta.url),'utf8');
const cases=[
 ['F15A-Physical-Security-and-Entry',[/Stage 1 task scope and retention of existing skills and competencies are owner-approved/,/granular procedures remain proposed/,/EQ-052 alternative-skill concordance remains unresolved/]],
 ['F15B-Technology-Intrusion',[/three-state alert scope and fictional causality are owner-approved/,/granular procedures remain proposed/,/Quiet, Noticed and Locked down/,/failed check alone does not establish detection/]],
 ['F15C-Infiltration-and-Heist',[/optional working procedure, proposed and playtest required/,/alert-state causality are owner-approved/]],
 ['F17-Equipment-and-Inventory',[/F17A owns the approved carrying capacity, Athletics adjustment and four encumbrance bands/,/Standard uses item counts and GM feasibility judgments/,/One canonical SKU per product across retailers/]],
 ['F17A-Carry-Capacity-and-Encumbrance',[/F17 derived travel load classes \(retained in the approved F17A rules\)/,/Athletics capacity bonus approved: \+5\/10\/15\/20%/]],
 ['F18-Economics-and-Trade',[/Historical verification snapshot: schema v4 contained 945/,/not current catalogue totals/,/count unique product IDs separately from retailer offers/,/Numerical defaults in F18B remain proposed/]],
 ['F19-Travel-and-Environment',[/F19B calibration approved 2026-11-30/,/burdened speed ×0\.75, heavily burdened ×0\.5, normal ×1/,/cumulative fractional-hour exertion accounting/,/F19C's detailed environmental hazard procedure remains proposed/]],
 ['F19A-Mounts-and-Animal-Travel',[/horses-only riding-animal restriction owner-approved/,/detailed mounted and animal travel mechanics remain proposed/]],
 ['F22A-Property-and-Headquarters',[/scope and optional business demand generation \(2026-11-30\) approved/,/other working procedures remain proposed/]],
 ['F24-Persistent-World-Simulation',[/three independent collapse scenario concepts and the modular overlay framework are approved directions/,/no universal collapse cause is mandatory/,/Era thresholds establish eligibility only/]]
];
for(const [p,patterns] of cases)test(p+' preserves approval and authority boundaries',()=>{const s=read(p);for(const re of patterns)assert.match(s,re);});
