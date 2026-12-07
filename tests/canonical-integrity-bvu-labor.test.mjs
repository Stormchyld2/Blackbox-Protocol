import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const run = (f) => JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/bvu_labor.py', f], { encoding: 'utf8' }));
const doc = readFileSync('Development/Audits/D13-LABOR-DAY-MODEL-2026-12-06.md', 'utf8');
const f18 = readFileSync('Rules/World-Systems/F18-Economics-and-Trade.md', 'utf8');

test('approved rates are exactly 2 / 3 / 5 / 8 / 12 BVU per labor day, mapped to competency levels I-V', () => {
  const r = run('--rates');
  assert.deepEqual(r.map((x) => x.perDay), ['2.00', '3.00', '5.00', '8.00', '12.00']);
  assert.deepEqual(r.map((x) => x.level), [1, 2, 3, 4, 5]);
  assert.deepEqual(r.map((x) => x.perHourExact), ['0.25', '0.375', '0.625', '1', '1.5']);
  for (const x of r) assert.ok(doc.includes(`| ${x.tier} | ${x.perDay} |`), x.tier);
});

test('hourly sub-transactions inflate pay; one engagement is one transaction', () => {
  const x = run('--exploits');
  assert.equal(x.hourlyGeneralPerHourTransactions, '4.00');
  assert.equal(x.hourlyGeneralOneEngagement, '3.00');
  assert.ok(Number(x.skilledHourlyPerHourTransactions) > Number(x.skilledOneEngagement));
  assert.equal(x.bundleOfThreeTiersOneTransaction, '3.50');
  assert.match(doc, /4\.00 BVU for eight single-hour payments against 3\.00/);
});

test('validation table matches the arithmetic and concerns are reported without changing rates', () => {
  const v = run('--validate');
  assert.equal(v.affordabilityDays['Long gun (hunting)']['Skilled trade'], '20.0');
  assert.equal(v.affordabilityDays['Handgun']['Unskilled labor'], '31.2');
  assert.equal(v.startingFunds100['Unskilled labor'], '50.0');
  assert.equal(v.merchantCapacityInLaborDays['40']['Unskilled labor'], '20.0');
  assert.ok(doc.includes('| Hunting long gun (100.00) | 50.0 | 33.3 | 20.0 | 12.5 | 8.3 |'));
  assert.match(doc, /Contradictions and balance concerns \(reported; rates unchanged\)/);
  assert.match(doc, /No rate has been changed/);
});

test('labor model is Dead Zone only and F18 states the rule', () => {
  assert.match(doc, /\*\*Dead Zone only\.\*\*/);
  assert.match(doc, /Labor is never added to the price of a finished catalogue item/);
  assert.match(f18, /Dead Zone labor valuation \(creator-approved baselines, 2026-12-06; level mapping, eight-active-hour accounting unit and rounding approved 2026-12-07\)/);
  const sl = f18.slice(f18.indexOf('Signal Lost:'), f18.indexOf('Dead Zone: **100 BVU**'));
  assert.doesNotMatch(sl, /BVU/);
});

test('mapping, eight-hour unit and rounding are recorded as creator-approved; classification follows the work; monthly finances stay unresolved', () => {
  assert.match(doc, /creator-approved \(rates 2026-12-06; mapping, unit and rounding 2026-12-07\)/);
  assert.doesNotMatch(doc, /\(P\)/);
  assert.match(doc, /not the worker's job title or highest qualification/);
  assert.match(doc, /monthly finances and living-expense procedures/);
  assert.match(f18, /not the worker's highest qualification/);
});
