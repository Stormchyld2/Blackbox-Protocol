import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=p=>readFileSync(new URL('../'+p,import.meta.url),'utf8');
const creation=read('Mechanics/Characters/F07.2-F07.12-Character-Creation-Requirements.md');
const age=read('Rules/Characters/F07A-Personal-Identity-Age-and-Succession.md');
const skills=read('Mechanics/Characters/F09-Skills-and-Specializations.md');
const injury=read('Mechanics/Combat-and-Health/F13-Damage-Injuries-and-Recovery.md');
const dial=read('Rules/Optional-and-Configuration/F28B-Tone-and-Lethality-Dials.md');
const gm=read('Resources/GM-Support/GM-03-INJURY-AND-RECOVERY-REFERENCE.md');
const npc=read('Resources/GM-Support/GM-05-NPC-QUICK-BUILD-AND-ARCHETYPE-REFERENCE.md');
const load=read('Mechanics/Equipment-and-Economy/F17A-Carry-Capacity-and-Encumbrance.md');
test('Creation uses current competency eligibility and age exception',()=>{
 assert.match(skills,/there is no global cumulative CDR minimum for any competency level/);
 assert.match(creation,/No global cumulative CDR entry threshold applies/);
 assert.doesNotMatch(creation,/applicable CDR entry thresholds/);
 assert.match(creation,/Personal general pool 100, maximum 20 per skill except one skill may receive up to 25 for a character aged 50\+/);
 assert.match(age,/pool still 100, creation ceiling still 85/);
});
test('Configured deterioration and optional mortality have one authority',()=>{
 assert.match(injury,/four for Forgiving or two for Unforgiving/);
 assert.match(injury,/At the configured limit resolve the chosen F07A mortality alternative/);
 assert.match(age,/At the configured deterioration limit the GM may offer/);
 assert.match(gm,/Forgiving four, Unforgiving two/);
 assert.match(gm,/Configured box limit reached/);
 assert.match(dial,/dial governs the box count and stabilization modifier/);
 assert.match(dial,/do not independently ratify F28A Resolve or F13A lingering-injury procedures/);
});
test('Carrying capacity examples and adjusted load authority',()=>{
 const ounces=(str,bonus=0)=>Math.floor(str*1.10231*(1+bonus)*16);
 assert.equal(ounces(20),352);
 assert.equal(ounces(55),970);
 assert.equal(ounces(50,0.15),1014);
 assert.match(creation,/base carrying22 lb 0 oz/);
 assert.match(npc,/base carry60 lb 10 oz/);
 assert.match(load,/Ratio R = L \/ C′/);
 assert.match(load,/same recorded total capacity for all load classifications/);
});
