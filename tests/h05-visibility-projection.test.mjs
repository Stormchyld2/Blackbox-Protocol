import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {project,deliverMailbox} from '../tools/visibility/projection.mjs';
const contract=JSON.parse(readFileSync(new URL('../data/visibility/h05-cross-application-contract.proposed.json',import.meta.url)));
const date='2051-01-01';
const field=(value,classification='public',knowledgeAvailableFrom=date)=>({value,classification,knowledgeAvailableFrom,approved:true});
const pub={trusted:true,consumerId:'website',audience:'public',date};
const player={trusted:true,consumerId:'blackbox_os',audience:'player',date,authenticated:true,campaignId:'A',recipientId:'P'};
const gm={...player,consumerId:'gm_command',audience:'gm',authorizedGM:true};
const record={id:'X',type:'supplier',status:'approved',classification:'public',knowledgeAvailableFrom:date,fields:{name:field('Example'),gmNotes:field('PRIVATE','gm_only'),unknown:field('SECRET')}};
const scoped={...record,type:'evidence',classification:'player_revealed',campaignId:'A',recipientIds:['P'],fields:{title:field('Revealed','player_revealed')}};
test('public projection contains allowed fields only',()=>assert.deepEqual(project(record,pub,contract),{id:'X',type:'supplier',fields:{name:'Example'}}));
for(const [name,rec,ctx] of [
 ['draft',{...record,status:'proposed'},pub],
 ['future record',{...record,knowledgeAvailableFrom:'2052-01-01'},pub],
 ['unknown date',{...record,knowledgeAvailableFrom:null},pub],
 ['invalid calendar date',{...record,knowledgeAvailableFrom:'2051-02-30'},pub],
 ['unknown type',{...record,type:'unknown'},pub],
 ['GM record public',{...record,classification:'gm_only'},pub],
 ['untrusted context',record,{...pub,trusted:false}],
 ['spoofed audience',record,{...pub,audience:'gm',authorizedGM:true}],
 ['wrong campaign',scoped,{...player,campaignId:'B'}],
 ['wrong recipient',scoped,{...player,recipientId:'Q'}],
 ['unauthenticated player',scoped,{...player,authenticated:false}],
 ['public campaign leak',scoped,pub],
 ['unauthorized GM',scoped,{...gm,authorizedGM:false}],
 ['GM wrong campaign',scoped,{...gm,campaignId:'B'}],
 ['unauthorized editorial',record,{...pub,consumerId:'gm_handbook',audience:'gm',authorizedGM:true}],
 ['unscoped evidence',{...scoped,campaignId:null},player],
 ['exceptional public',{...record,type:'item',fields:{name:field('Item'),commerceChannel:field('exceptional_acquisition')}},pub],
 ['exceptional player without authorization',{...scoped,type:'item',fields:{name:field('Item'),commerceChannel:field('exceptional_acquisition')}},player]
])test(name,()=>assert.equal(project(rec,ctx,contract),null));
test('authorized player evidence',()=>assert.equal(project(scoped,player,contract).fields.title,'Revealed'));
test('authorized GM evidence',()=>assert.equal(project(scoped,gm,contract).fields.title,'Revealed'));
test('future and nested fields withheld',()=>assert.equal(project({...record,fields:{name:field('future','public','2052-01-01'),specialty:field({secret:'PRIVATE'})}},pub,contract),null));
test('mailbox rejects recipient changes',()=>assert.equal(deliverMailbox(scoped,player,{...player,recipientId:'Q'},contract),null));
test('mailbox rechecks authorization',()=>assert.equal(deliverMailbox(scoped,player,{...player,authenticated:false},contract),null));
test('mailbox authorized delivery',()=>assert.equal(deliverMailbox(scoped,player,player,contract).fields.title,'Revealed'));
