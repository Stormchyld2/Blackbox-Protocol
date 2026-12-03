// Proposed H05 disclosure reference implementation. Context must originate
// from an authenticated server or authorized local GM process, not a client.
const validDate = s => typeof s === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(s) &&
  Number.isFinite(Date.parse(s+'T00:00:00Z')) &&
  new Date(s+'T00:00:00Z').toISOString().slice(0,10)===s;
const types = new Set(['public','player_revealed','gm_only']);
const denied = new Set(['__proto__','constructor','prototype','actualStock','stock','quantityOnHand','gmNotes','privateIdentity','politicalAffiliation','secretAffiliation','transactions','biography','basePoints','localScale','factors','sources','sourceBlob','unrevealedEvidence','negotiatedBarterHolds','privateAccessConditions','futureEvents']);
const fieldsByType = Object.freeze({
  history: ['title','description','claimStatus'],
  supplier: ['name','regionId','settlementId','chainId','specialty','publicAccessConditions'],
  item: ['name','saleUnit','description','commerceChannel','referenceQuote','quoteUnit','currencyId','quoteStatus'],
  payment: ['name','currencyId','currencyType','paymentMethods'],
  proprietor: ['name','role','branchId'],
  character: ['name','description','characterId'],
  evidence: ['title','description','evidenceId'],
  revealed_stock: ['itemId','observedQuantity','observationDate'],
  transaction: ['transactionId','description','amount','currencyId'],
  gm_record: ['title','description','gmNotes','actualStock','secretAffiliation']
});
const sessionOnly = new Set(['character','evidence','revealed_stock','transaction','gm_record']);
const safeValue = v => v===null || typeof v==='string' || typeof v==='boolean' ||
  (typeof v==='number' && Number.isFinite(v)) ||
  (Array.isArray(v) && v.every(x=>x===null || typeof x==='string' || typeof x==='boolean' || (typeof x==='number' && Number.isFinite(x))));
function eligible(classification, ctx, rec) {
  if(!types.has(classification))return false;
  if(classification==='public')return true;
  if(classification==='gm_only')return ctx.audience==='gm' && ctx.authorizedGM===true;
  return ctx.audience==='gm' ? ctx.authorizedGM===true :
    ctx.audience==='player' && rec.campaignId===ctx.campaignId &&
    Array.isArray(rec.recipientIds) && rec.recipientIds.includes(ctx.recipientId);
}
export function project(rec,ctx,contract) {
  if(!rec || !ctx || !contract || ctx.trusted!==true || !validDate(ctx.date))return null;
  const consumer=contract.consumers.find(c=>c.id===ctx.consumerId);
  if(!consumer || consumer.audience!==ctx.audience)return null;
  if(ctx.audience==='gm' && ctx.authorizedGM!==true)return null;
  if(ctx.audience==='gm' && !consumer.sessionRequired && ctx.authorizedEditorial!==true)return null;
  if(consumer.sessionRequired && (ctx.authenticated!==true || typeof ctx.campaignId!=='string' || !ctx.campaignId))return null;
  if(ctx.audience==='player' && (typeof ctx.recipientId!=='string'||!ctx.recipientId))return null;
  if(!Object.hasOwn(fieldsByType,rec.type) || typeof rec.id!=='string' || !rec.id ||
    rec.status!=='approved' || !validDate(rec.knowledgeAvailableFrom) || rec.knowledgeAvailableFrom>ctx.date)return null;
  if(sessionOnly.has(rec.type) && !rec.campaignId)return null;
  if(rec.campaignId!=null && (!consumer.campaignState || rec.campaignId!==ctx.campaignId))return null;
  if(rec.classification==='player_revealed' && (!rec.campaignId || !Array.isArray(rec.recipientIds)))return null;
  if(!eligible(rec.classification,ctx,rec))return null;
  if(rec.type==='gm_record' && ctx.audience!=='gm')return null;
  if(ctx.audience!=='gm' && rec.type==='item' && rec.fields?.commerceChannel?.value==='exceptional_acquisition' &&
    (ctx.audience!=='player' || rec.classification!=='player_revealed' || rec.exceptionalAuthorized!==true))return null;
  const output={};
  for(const key of fieldsByType[rec.type]) {
    if(ctx.audience!=='gm' && denied.has(key))continue;
    if(!rec.fields || !Object.hasOwn(rec.fields,key))continue;
    const f=rec.fields[key];
    if(!f || f.approved!==true || !validDate(f.knowledgeAvailableFrom) || f.knowledgeAvailableFrom>ctx.date ||
      !eligible(f.classification,ctx,rec) || !safeValue(f.value))continue;
    output[key]=Array.isArray(f.value)?[...f.value]:f.value;
  }
  return Object.keys(output).length ? {id:rec.id,type:rec.type,fields:output} : null;
}
export function deliverMailbox(record,enqueueContext,deliveryContext,contract) {
  if(enqueueContext?.consumerId!=='blackbox_os'||deliveryContext?.consumerId!=='blackbox_os'||
    enqueueContext.campaignId!==deliveryContext.campaignId||enqueueContext.recipientId!==deliveryContext.recipientId)return null;
  return project(record,enqueueContext,contract) && project(record,deliveryContext,contract);
}
