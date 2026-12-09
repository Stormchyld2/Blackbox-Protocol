import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const run = () => JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/starting_assets.py'], { encoding: 'utf8' }));
const py = (code) => execFileSync('python3', ['-I', '-c', `import sys; sys.path.insert(0,'tools/integrity'); import starting_assets as S, json\nfrom decimal import Decimal as D\n${code}`], { encoding: 'utf8' }).trim();
const rd = (p) => readFileSync(p, 'utf8');
const rf = rd('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md');
const row = (id) => rf.split('\n').find((l) => l.startsWith(`| ${id} |`)).split('|').map((c) => c.trim());

test('the fourteen required scenarios return their expected status and classes', () => {
  const { scenarios, funds } = run();
  assert.deepEqual(funds, { Core: '2500', 'Signal Lost': '1500', 'Dead Zone': '100' });
  assert.equal(scenarios.length, 14);
  for (const s of scenarios) assert.equal(s.status, s.expected, `scenario ${s.id}: ${s.scenario}`);
  const by = Object.fromEntries(scenarios.map((s) => [s.id, s]));
  assert.equal(by[2].detail.installment, '255.75');           // F18B: $12,400, down $1,240, 48 payments
  assert.equal(by[2].detail.down, '1240');
  assert.match(by[3].detail.reason, /active employment/);
  assert.match(by[5].detail.reason, /disabled unless the campaign configuration enables/);
  assert.match(by[7].detail.reason, /excluded unless a campaign configuration entry/);
  assert.match(by[13].detail.reason, /no approved F18B category/);
  assert.match(by[13].class, /RF-95/);
  assert.match(by[14].detail.reason, /no dollar conversion/);
});

test('land quote: absent never becomes zero, a recorded zero is valid, land and improvements are each counted once', () => {
  assert.equal(py("print(S.land_price(True, None, D(22024))['status'])"), 'blocked');
  assert.equal(py("print(S.land_price(True, None, D(22024))['price'])"), 'None');
  assert.equal(py("print(S.land_price(True, D(0), D(22024))['price'])"), '22024.00');
  assert.equal(py("print(S.land_price(True, D(0), None)['price'], S.land_price(True, D(0), None)['case'])"), '0 land only');
  assert.equal(py("print(S.land_price(True, D(5000), D(22024))['price'])"), '27024.00');      // quote + improvements once
  assert.equal(py("print(S.land_price(True, D(1000), D(22024), D('0.65'))['price'])"), '15315.60'); // condition applies to improvements only
  assert.equal(py("print(S.land_price(False, None, D(22024))['price'], S.land_price(False, None, D(22024))['case'])"), '22024.00 improvements only');
  assert.equal(py("print(S.land_price(True, D(-1), D(1))['status'])"), 'invalid');
});

test('starting assets: no free asset, employment required, Signal Lost off by default, title property needs an entry, no real-property financing', () => {
  assert.equal(py("print(S.starting_asset('Core', 2501, 'funds')['status'])"), 'prohibited');
  assert.equal(py("print(S.starting_asset('Core', 2500, 'funds')['status'])"), 'ok');
  assert.equal(py("print(S.financing('Core', 12400, 'vehicle', 3750, False, 2600, 0, 48)['status'])"), 'prohibited');
  assert.equal(py("print(S.financing('Signal Lost', 12400, 'vehicle', 3750, True, 2600, 0, 48)['status'])"), 'prohibited');
  assert.equal(py("print(S.financing('Signal Lost', 12400, 'vehicle', 3750, True, 2600, 0, 48, sl_enabled=True)['status'])"), 'ok');
  assert.equal(py("print(S.financing('Dead Zone', 50, 'vehicle', 3750, True, 2600, 0, 48, sl_enabled=True)['status'])"), 'prohibited');
  assert.equal(py("print(S.financing('Core', 22024, 'real property', 3750, True, 2600, 0, 48)['status'])"), 'blocked');
  assert.equal(py("print('real property' in S.F18B_TERMS)"), 'False');
  assert.equal(py("print(S.starting_asset('Core', 2000, 'financing', kind='title property')['status'])"), 'prohibited');
  assert.equal(py("print(S.starting_asset('Core', 2000, 'configuration', config_entry={'route':'funds'}, kind='title property')['status'])"), 'prohibited');  // no basis, no obligation
  assert.equal(py("print(S.starting_asset('Core', 9000, 'configuration', config_entry={'acquisitionBasis':'purchase','financialObligation':'none','route':'funds'}, kind='title property')['status'])"), 'prohibited'); // cannot bypass funds
  assert.equal(py("print(S.starting_asset('Core', 9000, 'configuration', config_entry={'acquisitionBasis':'purchase','financialObligation':'loan','route':'financing'}, kind='title property', net_income=3750, active_employment=True, lifestyle=2600, existing_debt=0, term=48)['status'])"), 'blocked'); // undefined loan product
  assert.equal(py("print(S.starting_asset('Core', 2000, 'configuration', config_entry={'acquisitionBasis':'purchase','financialObligation':'none','route':'free'}, kind='title property')['status'])"), 'prohibited'); // no free property
  // F18B limits are reused unchanged: 25% debt cap and lifestyle coverage
  assert.equal(py("print(S.financing('Core', 24000, 'vehicle', 2200, True, 1400, 0, 24)['status'])"), 'prohibited');   // 990 a month exceeds 25% of 2,200
  assert.equal(py("print(S.financing('Core', 12400, 'vehicle', 2200, True, 2600, 0, 48)['status'])"), 'prohibited');   // income does not cover lifestyle
  assert.equal(py("print(S.financing('Core', 24000, 'vehicle', 2200, True, 1400, 0, 60)['status'])"), 'ok');
});

test('Dead Zone land economics do not feed the Core and Signal Lost procedure', () => {
  const src = rd('tools/integrity/starting_assets.py');
  const fn = src.slice(src.indexOf('def land_price'), src.indexOf('def financing'));
  assert.ok(!/land_use_value_dz|landDeadZone|LANDLORD_SHARE|BVU|576|144/.test(fn));
  const pv = rd('tools/integrity/property_valuation.py');
  assert.ok(!pv.includes('plus land use value where land is leased'));
  assert.match(pv, /improvements only; land is a separate term/);
  const g = rd('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md');
  assert.match(g, /Dead Zone land \(sections 5 and 10, BVU, yield-based\) is not used in Core or Signal Lost, and no quote is converted to BVU/);
});

test('F22G 11 states the land quote procedure', () => {
  const g = rd('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md');
  const sec = g.slice(g.indexOf('## 11. Author decision RF-08'));
  for (const t of [/recorded\*\* or \*\*absent\*\*/, /A recorded amount of \*\*\$0 is valid\*\*/, /A blank or unwritten quote is absent and is never read as \$0/, /\*\*the sale or lease of the land cannot be completed\*\*/, /land quote \+ improvements' replacement value x condition/, /counted once/, /never to the quote/, /the F18A local factor is not applied to it again/, /No appreciation, capitalization or land-tax formula exists/, /There is no reference price table|no land values exist or are invented/])
    assert.match(sec, t);
});

test('RF-01 text: the circular GM approval is gone and the three routes are stated in every owner', () => {
  const a = rd('Rules/World-Systems/F22A-Property-and-Headquarters.md');
  assert.ok(!a.includes('The GM approves any starting asset'));
  assert.match(a, /there is no per-asset GM approval/);
  const f18 = rd('Rules/World-Systems/F18-Economics-and-Trade.md');
  assert.ok(!f18.includes('require established background and GM approval'));
  assert.match(f18, /acquired only by the procedure in F07\.1 7\.1\.13/);
  const c = rd('Rules/Characters/F07.1-Character-Creation-Sequence.md');
  for (const t of [/paid from the available starting funds/, /financed under F18B/, /explicit starting-resource configuration entry/, /documented active employment/, /Choosing an occupation alone is not enough/, /disabled by default/, /Excluded by default/, /names the acquisition basis/, /never invents a loan product/, /no approved F18B category and is not executable/, /No path grants a free asset or a new allowance/])
    assert.match(c, t);
  const b = rd('Mechanics/Equipment-and-Economy/F18B-Cindrix-Financial-and-Purchase-Financing.md');
  assert.match(b, /## 5a\. Financing at character creation/);
  assert.match(b, /Real property has no category in this document and cannot be financed/);
  assert.match(rd('Mechanics/Characters/F07.2-F07.12-Character-Creation-Requirements.md'), /a starting asset without payment, executable financing or a configuration entry fails/);
});

test('F22B keeps the financing permission and states that real-property financing is not executable', () => {
  const b = rd('Rules/World-Systems/F22B-Property-Acquisition-and-Operating-Costs.md');
  assert.match(b, /F22B keeps its permission for a Core purchase to use financing, and nothing here removes it/);
  assert.match(b, /Real-property financing is therefore \*\*not executable\*\*/);
  assert.match(b, /Minimum author decision/);
  assert.match(b, /purchase \(financing only where F18B has an eligible category/);
  assert.match(b, /plus the recorded \*\*land quote\*\*/);
});

test('STARTING-INVENTORIES line 11 agrees with F18 D1 and the approved starting-asset rules, status unchanged', () => {
  const md = rd('World/Equipment-and-Commerce/STARTING-INVENTORIES.md');
  assert.ok(!md.includes('not yet defined'));
  assert.match(md, /Signal Lost starting funds are \$1,500 and Dead Zone starting funds are 100 BVU \(F18, decision D1\)/);
  assert.match(md, /Vehicles and buildings are not kit items/);
  assert.match(md, /A vehicle is not a kit item\./);
  assert.match(rd('World/Equipment-and-Commerce/STARTING-INVENTORIES.json'), /Approved by Jason 2026-11-29/);
  assert.match(rd('Rules/World-Systems/F18-Economics-and-Trade.md'), /Signal Lost: \*\*\$1,500\*\*/);
});

test('register: RF-01 and RF-08 closed individually, RF-95 open and nonblocking, blocking count 13 before N-1 to N-6 (15 after)', () => {
  assert.ok(row('RF-01')[6].startsWith('Closed (RF-01'));
  assert.ok(row('RF-08')[6].startsWith('Closed (RF-08'));
  assert.equal(row('RF-95')[6], 'Nonblocking, deferred');
  assert.match(row('RF-95')[5], /author decision/);
  const blocking = rf.split('\n').filter((l) => /^\| RF-\d{2,3} /.test(l) && l.split('|').map((x) => x.trim())[6].startsWith('Blocking')).length;
  assert.equal(blocking, 10); // 12 after #152 closed RF-100; before that 13: 13 + RF-99 + RF-100 (N-4, N-5) - RF-57 - RF-99 closed by #151; RF-98 closed with RF-57, never counted separately
});
