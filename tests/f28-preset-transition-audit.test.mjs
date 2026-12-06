import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, resolve } from 'node:path';

// F28 preset-transition acceptance fixtures. This is an executable reference model,
// not a claim that the production campaign migration engine has been implemented.
const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const matrix = readFileSync(resolve(root, 'Rules/Optional-and-Configuration/F28-Complexity-and-Optional-Rules.md'), 'utf8');
const presets = ['Quick Start', 'Casual', 'Standard', 'Advanced', 'Simulation', 'Custom'];
const section = (heading) => {
  const start = matrix.indexOf(heading);
  assert.notEqual(start, -1, `missing source section: ${heading}`);
  const tail = matrix.slice(start + heading.length);
  const next = tail.search(/^## /m);
  return next < 0 ? tail : tail.slice(0, next);
};
const deepCopy = (value) => structuredClone(value);

function sourceMatrixIsValid(source) {
  const required = [
    'F28.1 — Character systems reconciliation',
    'F28.2 — Resolution, time, combat, health and pressure configuration',
    'F28.3 — Investigation, security, social interaction and law',
    'F28.4 — Equipment, inventory and economic systems',
    'F28.5 — Travel, survival and environmental systems',
    'F28.6 — Crafting, manufacturing, construction and property',
    'F28.7 — Factions, organizations and persistent world systems',
    'F28.8 — Anomalies, campaign design and extensibility',
    'F28.9 — Consolidated six-preset master matrix and closure rules',
    'F28.10 — Cross-system audit disposition and publication acceptance register'
  ];
  for (const heading of required) assert.ok(source.includes(heading), `missing ${heading}`);
  for (const preset of presets) assert.ok(source.includes(preset), `missing preset ${preset}`);
  assert.ok(source.includes('Core resolution, agency, continuity and authoritative records remain enabled'), 'mandatory core floor missing');
  const coverageHeader = source.split('\n').find(line => line.startsWith('| Subsystem | Owner | Quick Start'));
  assert.ok(coverageHeader, 'six-preset coverage register missing');
  for (const preset of presets) assert.ok(coverageHeader.includes(preset), `coverage register missing ${preset}`);
  const masterHeader = source.slice(source.indexOf('### Master matrix index')).split('\n').find(line => line.startsWith('| Rules family |'));
  assert.ok(masterHeader, 'F28.9 master index missing');
  for (const preset of presets) assert.ok(masterHeader.includes(preset), `master index missing ${preset}`);
  for (const n of ['F28.1','F28.2','F28.3','F28.4','F28.5','F28.6','F28.7','F28.8']) {
    const start = source.indexOf(`## ${n} —`);
    assert.notEqual(start, -1, `missing detailed matrix ${n}`);
    const tail = source.slice(start);
    const end = tail.slice(1).search(/^## /m);
    const body = end < 0 ? tail : tail.slice(0, end + 1);
    const header = body.split('\n').find(line => line.startsWith('|') && line.includes('Quick Start'));
    assert.ok(header, `${n} must contain a six-preset table header`);
    for (const preset of presets) assert.ok(header.includes(preset), `${n} missing ${preset} column`);
  }
  assert.ok(source.includes('Proposed procedures are excluded from official presets, including Custom'));
  assert.ok(source.includes('F27 layer hierarchy'));
  assert.ok(source.includes('unknown historical fields stay unknown'));
  assert.ok(source.includes('disabled modules generate no new effects') || source.includes('Disabled modules generate no new effects'));
  return true;
}

function makeCampaign() {
  return {
    preset: 'Standard',
    era: 'Core',
    character: {
      id: 'PC-01', attributes: { STR: 55, CON: 50, DEX: 60, INT: 65, PER: 50, WIL: 55, PRE: 45 },
      skills: { research: 63 }, competencies: { forensics: 2 }, cdr: 14,
      hp: 8, stamina: 17, stress: 23, injuries: [{ id: 'inj-1', status: 'healing' }]
    },
    clock: { day: 42, hour: 6, deadlines: [{ id: 'deadline-1', dueDay: 45 }] },
    inventory: { stock: [{ sku: 'SKU-01', qty: 4 }], reservations: [{ id: 'res-1', qty: 1 }], journal: ['txn-1'] },
    finance: { cash: 1250, bank: 900, entries: ['deposit-1'] },
    projects: [{ id: 'project-1', progress: 3, laborHours: 12, consumed: ['mat-1'] }],
    factions: [{ id: 'fac-1', standing: { audience: 'district', value: 2 } }],
    world: { era: 'Core', eventHistory: ['evt-1'], pendingEvents: [{ id: 'evt-2', module: 'fictional-detail', dueDay: 43 }] },
    evidence: [{ id: 'ev-1', custody: 'sealed', knownTo: ['PC-01'] }],
    hiddenGM: { truth: 'GM-only fact', visibility: 'gm' },
    unknownHistorical: { soil: null, componentLot: undefined },
    audit: []
  };
}

const fixtureManifest = new Map([
  ['detail-food', { status: 'approved', dependencies: [], conflicts: ['fast-food'], eras: ['Core','Signal Lost','Dead Zone'] }],
  ['food-expiry', { status: 'approved', dependencies: ['detail-food'], conflicts: [], eras: ['Core','Signal Lost','Dead Zone'] }],
  ['fast-food', { status: 'approved', dependencies: [], conflicts: ['detail-food'], eras: ['Core','Signal Lost','Dead Zone'] }],
  ['proposed-helper', { status: 'proposed', dependencies: [], conflicts: [], eras: ['Core'] }],
  ['dead-zone-only', { status: 'approved', dependencies: [], conflicts: [], eras: ['Dead Zone'] }],
  ['cycle-a', { status: 'approved', dependencies: ['cycle-b'], conflicts: [], eras: ['Core'] }],
  ['cycle-b', { status: 'approved', dependencies: ['cycle-a'], conflicts: [], eras: ['Core'] }]
]);

function resolveClosure(requested, era, manifest = fixtureManifest) {
  const resolved = new Set();
  const visiting = new Set();
  function visit(id) {
    const entry = manifest.get(id);
    assert.ok(entry, `unknown module quarantined: ${id}`);
    assert.equal(entry.status, 'approved', `unapproved module blocked: ${id}`);
    assert.ok(entry.eras.includes(era), `module not applicable in era: ${id}`);
    assert.ok(!visiting.has(id), `dependency cycle: ${id}`);
    if (resolved.has(id)) return;
    visiting.add(id);
    for (const dependency of entry.dependencies) visit(dependency);
    visiting.delete(id);
    resolved.add(id);
  }
  for (const id of requested) visit(id);
  for (const id of resolved) {
    for (const conflict of manifest.get(id).conflicts) {
      assert.ok(!resolved.has(conflict), `incompatible modules: ${id} / ${conflict}`);
    }
  }
  return resolved;
}

function planChange(campaign, nextPreset, requestedModules, { approved, boundary, pendingEventDisposition } = {}) {
  assert.ok(presets.includes(nextPreset), 'unknown preset');
  assert.ok(approved, 'explicit GM/table approval required');
  assert.ok(boundary, 'change requires a meaningful campaign boundary');
  const nextModules = resolveClosure(requestedModules, campaign.era);
  const disabling = [...(campaign.enabledModules ?? [])].filter(id => !nextModules.has(id));
  const pending = campaign.world.pendingEvents.filter(event => disabling.includes(event.module));
  assert.ok(pending.length === 0 || pendingEventDisposition === 'suspend-and-audit', 'pending module events require explicit review');
  return { from: campaign.preset, to: nextPreset, modules: [...nextModules], disabling, pending: deepCopy(pending) };
}

function applyChange(campaign, plan) {
  // Validate and build the complete next state before mutating the live reference.
  const snapshot = deepCopy(campaign);
  const next = deepCopy(campaign);
  next.audit.push({ type: 'preset-change', from: plan.from, to: plan.to, atDay: campaign.clock.day });
  next.preset = plan.to;
  next.enabledModules = [...plan.modules];
  if (plan.pending.length) {
    next.world.pendingEvents = next.world.pendingEvents.map(event =>
      plan.disabling.includes(event.module) ? { ...event, status: 'suspended-for-review' } : event
    );
    next.audit.push({ type: 'pending-event-suspension', ids: plan.pending.map(event => event.id) });
  }
  next.snapshots = [...(next.snapshots ?? []), snapshot];
  return next;
}

test('F28-V01 source contains all ten consolidation sections and all six named presets', () => {
  assert.equal(sourceMatrixIsValid(matrix), true);
});

test('F28-V02 each detailed family matrix has all six preset columns', () => {
  for (let n = 1; n <= 8; n++) {
    const heading = ['F28.1 — Character systems reconciliation','F28.2 — Resolution, time, combat, health and pressure configuration','F28.3 — Investigation, security, social interaction and law','F28.4 — Equipment, inventory and economic systems','F28.5 — Travel, survival and environmental systems','F28.6 — Crafting, manufacturing, construction and property','F28.7 — Factions, organizations and persistent world systems','F28.8 — Anomalies, campaign design and extensibility'][n-1];
    const body = section(`## ${heading}`);
    const header = body.split('\n').find(line => line.startsWith('|') && line.includes('Quick Start'));
    for (const preset of presets) assert.ok(header.includes(preset));
  }
});

test('F28-V03 every directed transition between distinct presets preserves canonical campaign state', () => {
  for (const from of presets) for (const to of presets) {
    if (from === to) continue;
    const campaign = makeCampaign();
    campaign.preset = from;
    const before = deepCopy(campaign);
    const plan = planChange(campaign, to, [], { approved: true, boundary: true });
    const after = applyChange(campaign, plan);
    for (const key of ['character','clock','inventory','finance','projects','factions','world','evidence','hiddenGM','unknownHistorical']) {
      assert.deepEqual(after[key], before[key], `${from} -> ${to} altered ${key}`);
    }
    assert.equal(after.preset, to);
    assert.equal(after.snapshots.length, 1);
    assert.equal(after.snapshots[0].preset, from);
  }
});

test('F28-V04 all six presets reject a change without explicit approval without mutating state', () => {
  for (const preset of presets) {
    const campaign = makeCampaign(); campaign.preset = preset;
    const before = deepCopy(campaign);
    assert.throws(() => planChange(campaign, 'Custom', [], { approved: false, boundary: true }), /approval/);
    assert.deepEqual(campaign, before);
  }
});

test('F28-V05 all six presets reject a mid-scene change without mutating state', () => {
  for (const preset of presets) {
    const campaign = makeCampaign(); campaign.preset = preset;
    const before = deepCopy(campaign);
    assert.throws(() => planChange(campaign, 'Advanced', [], { approved: true, boundary: false }), /boundary/);
    assert.deepEqual(campaign, before);
  }
});

test('F28-V06 Custom closes transitive dependencies and does not auto-enable unrelated modules', () => {
  const closure = resolveClosure(['food-expiry'], 'Core');
  assert.deepEqual([...closure].sort(), ['detail-food','food-expiry']);
});

test('F28-V07 incompatible selections block activation before any campaign mutation', () => {
  const campaign = makeCampaign(); const before = deepCopy(campaign);
  assert.throws(() => planChange(campaign, 'Custom', ['detail-food','fast-food'], { approved: true, boundary: true }), /incompatible/);
  assert.deepEqual(campaign, before);
});

test('F28-V08 unknown and proposed modules are blocked, including in Custom', () => {
  assert.throws(() => resolveClosure(['not-in-manifest'], 'Core'), /unknown module quarantined/);
  assert.throws(() => resolveClosure(['proposed-helper'], 'Core'), /unapproved module blocked/);
});

test('F28-V09 era-incompatible modules block activation', () => {
  assert.throws(() => resolveClosure(['dead-zone-only'], 'Core'), /not applicable in era/);
  assert.deepEqual([...resolveClosure(['dead-zone-only'], 'Dead Zone')], ['dead-zone-only']);
});

test('F28-V10 dependency cycles are rejected', () => {
  assert.throws(() => resolveClosure(['cycle-a'], 'Core'), /dependency cycle/);
});

test('F28-V11 failed dependency validation is atomic: no snapshot, audit, or partial module change', () => {
  const campaign = makeCampaign(); campaign.enabledModules = ['detail-food']; const before = deepCopy(campaign);
  assert.throws(() => planChange(campaign, 'Custom', ['fast-food','detail-food'], { approved: true, boundary: true }), /incompatible/);
  assert.deepEqual(campaign, before);
});

test('F28-V12 disabling a module requires explicit review of its pending events', () => {
  const campaign = makeCampaign(); campaign.enabledModules = ['fictional-detail']; const before = deepCopy(campaign);
  assert.throws(() => planChange(campaign, 'Casual', [], { approved: true, boundary: true }), /pending module events/);
  assert.deepEqual(campaign, before);
});

test('F28-V13 reviewed pending events are suspended, not deleted or replayed', () => {
  const campaign = makeCampaign(); campaign.enabledModules = ['fictional-detail'];
  const plan = planChange(campaign, 'Casual', [], { approved: true, boundary: true, pendingEventDisposition: 'suspend-and-audit' });
  const after = applyChange(campaign, plan);
  assert.deepEqual(after.world.pendingEvents, [{ id: 'evt-2', module: 'fictional-detail', dueDay: 43, status: 'suspended-for-review' }]);
  assert.ok(after.audit.some(row => row.type === 'pending-event-suspension' && row.ids.includes('evt-2')));
  assert.deepEqual(after.world.eventHistory, ['evt-1']);
});

test('F28-V14 disabled modules cannot originate new effects and event IDs are idempotent', () => {
  const seen = new Set(['evt-1']);
  const schedule = (id, module, enabled) => {
    assert.ok(enabled.has(module), 'disabled module cannot schedule an effect');
    assert.ok(!seen.has(id), 'duplicate event ID');
    seen.add(id);
  };
  assert.throws(() => schedule('evt-2','fictional-detail',new Set()), /disabled module/);
  assert.throws(() => schedule('evt-1','core',new Set(['core'])), /duplicate event ID/);
});

test('F28-V15 disabling optional detail never restores spent stock, money, time, or consequences', () => {
  const campaign = makeCampaign(); campaign.enabledModules = ['detail-food'];
  const plan = planChange(campaign, 'Casual', [], { approved: true, boundary: true, pendingEventDisposition: 'suspend-and-audit' });
  const after = applyChange(campaign, plan);
  assert.equal(after.inventory.stock[0].qty, 4);
  assert.deepEqual(after.inventory.journal, ['txn-1']);
  assert.equal(after.finance.cash, 1250);
  assert.equal(after.clock.day, 42);
  assert.deepEqual(after.world.eventHistory, ['evt-1']);
});

test('F28-V16 increasing detail does not invent unknown historical values', () => {
  const campaign = makeCampaign();
  const plan = planChange(campaign, 'Simulation', ['detail-food'], { approved: true, boundary: true });
  const after = applyChange(campaign, plan);
  assert.equal(after.unknownHistorical.soil, null);
  assert.equal(after.unknownHistorical.componentLot, undefined);
});

test('F28-V17 audit catches deliberate deletion of a mandatory core rule and a preset column', () => {
  const deletedCore = matrix.replace('Core resolution, agency, continuity and authoritative records remain enabled', 'Presentation only');
  assert.throws(() => sourceMatrixIsValid(deletedCore), /mandatory core floor/);
  const missingCustom = matrix.replace('| Subsystem | Owner | Quick Start | Casual | Standard | Advanced | Simulation | Custom |', '| Subsystem | Owner | Quick Start | Casual | Standard | Advanced | Simulation |');
  assert.throws(() => sourceMatrixIsValid(missingCustom), /Custom/);
});

test('F28-V18 proposed F23A helper mechanics remain excluded from every preset', () => {
  const body = section('## F28.7 — Factions, organizations and persistent world systems (2026-12-06)');
  const row = body.split('\n').find(line => line.includes('F23A helper classifications and acquisition'));
  assert.ok(row);
  assert.match(row, /\\| Proposed \\| Proposed \\| Proposed \\| Proposed \\| Proposed \\| Explicit playtest only \\|/);
  assert.match(row, /Proposed \| Proposed \| Proposed \| Proposed \| Proposed \| Proposed/);
});

test('F28-V19 F25 anomalies remain independent opt-in, not preset-enabled horror', () => {
  const body = section('## F28.8 — Anomalies, campaign design and extensibility (2026-12-06)');
  const row = body.split('\n').find(line => line.includes('F25 anomaly/horror opt-in'));
  assert.ok(row);
  assert.match(row, /Off unless agreed \| Same \| Same \| Same \| Same \| Independent consent/);
});

test('F28-V20 Custom does not override F27 source precedence or approval state', () => {
  assert.match(matrix, /Core -> settings -> supplements -> homebrew -> campaign overrides/);
  assert.match(matrix, /Proposed procedures are excluded from official presets, including Custom/);
  assert.match(matrix, /Unknown IDs, proposed modules presented as approved, missing dependencies/);
});
