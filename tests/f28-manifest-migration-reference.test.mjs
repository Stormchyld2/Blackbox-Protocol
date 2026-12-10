import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const manifest = JSON.parse(readFileSync(new URL('../Rules/Optional-and-Configuration/F28-module-manifest.v1.json', import.meta.url), 'utf8'));
const presetIds = ['quick-start','casual','standard','advanced','simulation','custom'];
const ruleMap = new Map(manifest.ruleSources.map(rule => [rule.ruleId, rule]));
const optionMap = new Map(manifest.configurationOptions.map(option => [option.id, option]));

function resolveOptions(selectedIds, { allowProposed = false, tableAgreement = false, context = {} } = {}, source = manifest) {
  const rules = new Map(source.ruleSources.map(rule => [rule.ruleId, rule]));
  const options = new Map(source.configurationOptions.map(option => [option.id, option]));
  const resolved = new Set();
  const visiting = new Set();
  function visit(id) {
    const option = options.get(id);
    assert.ok(option, `unknown configuration option: ${id}`);
    if (resolved.has(id)) return;
    assert.ok(!visiting.has(id), `configuration dependency cycle: ${id}`);
    if (option.status === 'proposed' || option.status === 'provisional') {
      assert.ok(allowProposed && tableAgreement, `unapproved option blocked: ${id}`);
    }
    visiting.add(id);
    for (const dependency of option.dependencies ?? []) {
      const rule = rules.get(dependency.ruleId);
      assert.ok(rule, `missing canonical dependency: ${dependency.ruleId}`);
      assert.ok(rule.sourceFiles.some(file => file.version === dependency.version), `canonical dependency version mismatch: ${dependency.ruleId}`);
    }
    for (const dependencyId of option.moduleDependencies ?? []) visit(dependencyId);
    for (const conflict of option.conflicts ?? []) {
      assert.notEqual(context[conflict.key], conflict.value, `configuration conflict: ${id} conflicts with ${conflict.key}=${conflict.value}`);
    }
    visiting.delete(id);
    resolved.add(id);
  }
  for (const id of selectedIds) visit(id);
  return resolved;
}

function transition(campaign, nextPreset, selectedIds, { approved, boundary, allowProposed = false, tableAgreement = false } = {}) {
  assert.ok(presetIds.includes(nextPreset), 'unknown preset');
  assert.ok(approved, 'GM approval required');
  assert.ok(boundary, 'meaningful campaign boundary required');
  const nextModules = resolveOptions(selectedIds, { allowProposed, tableAgreement, context: campaign.settings ?? {} });
  const disabled = campaign.configuration.activeOptionIds.filter(id => !nextModules.has(id));
  const snapshot = structuredClone(campaign);
  const next = structuredClone(campaign);
  next.configuration = { ...next.configuration, preset: nextPreset, activeOptionIds: [...nextModules], manifestVersion: manifest.manifestVersion, revision: next.configuration.revision + 1 };
  next.configurationHistory.push({ from: campaign.configuration.preset, to: nextPreset, revision: next.configuration.revision, snapshotId: `cfg-snapshot-${campaign.configuration.revision}` });
  next.moduleEvents = next.moduleEvents.map(event => disabled.includes(event.optionId) && event.status === 'scheduled'
    ? { ...event, status: 'suspended', suspendedAtDay: campaign.clock.day, suspendedByRevision: next.configuration.revision }
    : event);
  return { snapshot, next, disabled };
}

function recoverEvent(campaign, eventId, commandId, { approved, prerequisitesValid }) {
  assert.ok(approved, 'explicit GM recovery approval required');
  const event = campaign.moduleEvents.find(x => x.id === eventId);
  assert.ok(event, 'event not found');
  if (campaign.recoveryCommands.includes(commandId)) return { campaign, replay: true };
  assert.equal(event.status, 'suspended', 'only suspended events can be recovered');
  const next = structuredClone(campaign);
  const target = next.moduleEvents.find(x => x.id === eventId);
  if (!prerequisitesValid || target.dueDay <= next.clock.day) target.status = 'review-required';
  else target.status = 'scheduled';
  target.recoveredByCommand = commandId;
  next.recoveryCommands.push(commandId);
  return { campaign: next, replay: false };
}

function fixture() {
  const encumbrance = manifest.configurationOptions.find(x => x.label.startsWith('F17A encumbrance'));
  return {
    id: 'campaign-01',
    clock: { day: 12, date: 'Day 12' },
    settings: { accountingMode: 'cash' },
    configuration: { preset: 'advanced', activeOptionIds: [encumbrance.id], manifestVersion: manifest.manifestVersion, revision: 3 },
    configurationHistory: [],
    recoveryCommands: [],
    character: { attributes: { STR: 50, CON: 55, DEX: 60, INT: 65, PER: 50, WIL: 55, PRE: 45 }, skills: { athletics: 55 }, hp: 8, stress: 20, cdr: 14 },
    inventory: { stock: [{ sku: 'SKU-1', qty: 4 }], journal: ['txn-1'] },
    finance: { cash: 1250, entries: ['deposit-1'] },
    clockHistory: [{ id: 'clock-1', day: 12 }],
    moduleEvents: [
      { id: 'event-future', optionId: encumbrance.id, dueDay: 15, status: 'scheduled', visibility: 'gm', payload: { effect: 'maintenance-review' }, causalIds: ['event-root'] },
      { id: 'event-overdue', optionId: encumbrance.id, dueDay: 10, status: 'scheduled', visibility: 'gm', payload: { effect: 'maintenance-review' }, causalIds: ['event-root'] },
      { id: 'event-invalid', optionId: encumbrance.id, dueDay: 18, status: 'scheduled', visibility: 'gm', payload: { effect: 'maintenance-review' }, causalIds: ['event-root'] }
    ]
  };
}

test('F28-M01 manifest pins all six presets and a versioned canonical source', () => {
  assert.equal(manifest.manifestVersion, '1.0.3');
  assert.deepEqual(manifest.presets.map(x => x.id), presetIds);
  assert.equal(manifest.presets.filter(x => x.default).length, 1);
  assert.equal(manifest.presets.find(x => x.default).id, 'standard');
  assert.match(manifest.canonicalSource.commit, /^[a-f0-9]{40}$/);
  assert.match(manifest.canonicalSource.blobSha, /^[a-f0-9]{40}$/);
});

test('F28-M02 all 168 subsystem rows bind actual owner IDs and six exact preset values', () => {
  assert.equal(manifest.subsystemSettings.length, 168);
  for (const row of manifest.subsystemSettings) {
    assert.ok(row.ownerRuleIds.length, row.id);
    for (const id of row.ownerRuleIds) assert.ok(ruleMap.has(id), `${row.id} unresolved owner ${id}`);
    assert.deepEqual(Object.keys(row.presetValues).sort(), ['advanced','casual','custom','quickStart','simulation','standard']);
    for (const value of Object.values(row.presetValues)) assert.ok(typeof value === 'string' && value.length, row.id);
  }
});

test('F28-M02A F18A remains an approved lifestyle/income reference, not an itemized bills or tax module', () => {
  const row = manifest.subsystemSettings.find(item => item.ownerLabel.startsWith('F18A lifestyle costs and net-income bands'));
  assert.ok(row);
  assert.deepEqual(row.ownerRuleIds, ['F18A']);
  assert.equal(row.presetValues.standard, 'Reference costs and net-income bands');
  assert.equal(row.presetValues.advanced, 'Same');
  assert.equal(row.presetValues.simulation, 'Same');
  assert.match(row.presetValues.custom, /Means campaigns use Means only/);
  assert.ok(!manifest.configurationOptions.some(item => /F18A individual bills, tax and business detail/.test(item.label)));
});

test('F28-M03 canonical rule sources are unique, version-pinned and exclude test/audit substitutes', () => {
  assert.equal(ruleMap.size, manifest.ruleSources.length);
  for (const rule of manifest.ruleSources) {
    assert.ok(rule.sourceFiles.length, rule.ruleId);
    for (const file of rule.sourceFiles) {
      assert.match(file.blobSha, /^[a-f0-9]{40}$/);
      assert.equal(file.version, `git:${file.blobSha}`);
      assert.ok(!file.path.startsWith('tests/'));
      assert.ok(!file.path.startsWith('Development/Audits/'));
    }
  }
  assert.ok(ruleMap.has('R01') && ruleMap.has('R06'));
  assert.ok(ruleMap.has('F07') && ruleMap.has('F17A') && ruleMap.has('F25'));
});

test('F28-M04 every optional configuration dependency resolves to its exact canonical source version', () => {
  for (const option of manifest.configurationOptions) {
    assert.ok(option.ownerRuleIds.length, option.id);
    assert.ok(option.dependencies.length, option.id);
    for (const dependency of option.dependencies) {
      const owner = ruleMap.get(dependency.ruleId);
      assert.ok(owner, `${option.id} missing ${dependency.ruleId}`);
      assert.ok(owner.sourceFiles.some(file => file.version === dependency.version), `${option.id} stale pin for ${dependency.ruleId}`);
    }
  }
});

test('F28-M05 proposed and provisional procedures cannot be enabled without explicit playtest authorization', () => {
  const proposed = manifest.configurationOptions.filter(x => ['proposed','provisional'].includes(x.status));
  assert.ok(proposed.length > 0);
  for (const option of proposed) {
    assert.throws(() => resolveOptions([option.id]), /unapproved option blocked/);
    assert.doesNotThrow(() => resolveOptions([option.id], { allowProposed: true, tableAgreement: true }));
  }
});

test('F28-M06 F27 dependency closure rejects missing canonical references and cycles before activation', () => {
  const valid = manifest.configurationOptions.find(x => x.label.startsWith('F17A encumbrance'));
  assert.ok(resolveOptions([valid.id]).has(valid.id));
  const missing = structuredClone(manifest);
  missing.configurationOptions.find(x => x.id === valid.id).dependencies.push({ ruleId: 'F99', version: 'git:missing' });
  assert.throws(() => resolveOptions([valid.id], {}, missing), /missing canonical dependency/);
  const cyclic = structuredClone(manifest);
  const a = cyclic.configurationOptions.find(x => x.id === valid.id);
  a.moduleDependencies = ['blackbox:f28:option:cycle-b'];
  cyclic.configurationOptions.push({ id: 'blackbox:f28:option:cycle-b', status: 'approved', dependencies: [], moduleDependencies: [valid.id], conflicts: [] });
  assert.throws(() => resolveOptions([valid.id], {}, cyclic), /dependency cycle/);
});

test('F28-M07 F27 conflict constraints reject mutually exclusive cash and Means accounting', () => {
  const means = manifest.configurationOptions.find(x => x.label.startsWith('F18 Means 0–6'));
  assert.ok(means);
  assert.throws(() => resolveOptions([means.id], { context: { accountingMode: 'cash' } }), /configuration conflict/);
  assert.doesNotThrow(() => resolveOptions([means.id], { context: { accountingMode: 'means' } }));
});

test('F28-M08 Custom is independent and does not auto-enable unrelated options', () => {
  const chosen = manifest.configurationOptions.find(x => x.label.startsWith('F17A encumbrance'));
  const resolved = resolveOptions([chosen.id]);
  assert.deepEqual([...resolved], [chosen.id]);
  assert.equal(manifest.presets.find(x => x.id === 'custom').default, false);
});

test('F28-M09 migration preserves authoritative character, clock, inventory, finance and historical state', () => {
  const before = fixture();
  const means = manifest.configurationOptions.find(x => x.label.startsWith('F18 Means 0–6'));
  const after = transition(before, 'standard', [], { approved: true, boundary: true }).next;
  assert.equal(after.configuration.preset, 'standard');
  assert.deepEqual(after.character, before.character);
  assert.deepEqual(after.inventory, before.inventory);
  assert.deepEqual(after.finance, before.finance);
  assert.deepEqual(after.clock, before.clock);
  assert.deepEqual(after.clockHistory, before.clockHistory);
  assert.deepEqual(after.moduleEvents.map(x => x.id), before.moduleEvents.map(x => x.id));
  assert.ok(after.configurationHistory.length === 1);
  assert.ok(!after.configuration.activeOptionIds.includes(means.id));
});

test('F28-M10 disabling a module suspends its future and overdue events without deleting provenance', () => {
  const before = fixture();
  const result = transition(before, 'standard', [], { approved: true, boundary: true });
  assert.deepEqual(result.disabled, before.configuration.activeOptionIds);
  for (const event of result.next.moduleEvents) {
    assert.equal(event.status, 'suspended');
    assert.equal(event.visibility, 'gm');
    assert.deepEqual(event.payload, { effect: 'maintenance-review' });
    assert.deepEqual(event.causalIds, ['event-root']);
  }
});

test('F28-M11 recovery requires GM approval, validates prerequisites and never silently catches up overdue events', () => {
  const before = fixture();
  const suspended = transition(before, 'standard', [], { approved: true, boundary: true }).next;
  assert.throws(() => recoverEvent(suspended, 'event-future', 'cmd-1', { approved: false, prerequisitesValid: true }), /approval/);
  const future = recoverEvent(suspended, 'event-future', 'cmd-1', { approved: true, prerequisitesValid: true });
  assert.equal(future.campaign.moduleEvents.find(x => x.id === 'event-future').status, 'scheduled');
  const overdue = recoverEvent(future.campaign, 'event-overdue', 'cmd-2', { approved: true, prerequisitesValid: true });
  assert.equal(overdue.campaign.moduleEvents.find(x => x.id === 'event-overdue').status, 'review-required');
  const invalid = recoverEvent(overdue.campaign, 'event-invalid', 'cmd-3', { approved: true, prerequisitesValid: false });
  assert.equal(invalid.campaign.moduleEvents.find(x => x.id === 'event-invalid').status, 'review-required');
});

test('F28-M12 recovery command IDs are idempotent and cannot duplicate an event', () => {
  const before = fixture();
  const suspended = transition(before, 'standard', [], { approved: true, boundary: true }).next;
  const once = recoverEvent(suspended, 'event-future', 'cmd-recover', { approved: true, prerequisitesValid: true });
  const replay = recoverEvent(once.campaign, 'event-future', 'cmd-recover', { approved: true, prerequisitesValid: true });
  assert.equal(replay.replay, true);
  assert.deepEqual(replay.campaign, once.campaign);
});

test('F28-M13 failed persistence leaves live campaign untouched and the prechange snapshot can restore it', () => {
  const live = fixture();
  const before = structuredClone(live);
  const plan = transition(live, 'standard', [], { approved: true, boundary: true });
  const persist = ok => { if (!ok) throw new Error('persist failed'); return plan.next; };
  assert.throws(() => persist(false), /persist failed/);
  assert.deepEqual(live, before);
  const committed = persist(true);
  assert.equal(committed.configuration.preset, 'standard');
  const restored = plan.snapshot;
  assert.deepEqual(restored, before);
});

test('F28-M14 migration rejects unapproved and mid-scene changes without side effects', () => {
  const live = fixture();
  const before = structuredClone(live);
  assert.throws(() => transition(live, 'casual', [], { approved: false, boundary: true }), /approval/);
  assert.throws(() => transition(live, 'casual', [], { approved: true, boundary: false }), /boundary/);
  assert.deepEqual(live, before);
});
