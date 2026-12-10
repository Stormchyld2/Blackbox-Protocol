import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const py = (code) => JSON.parse(execFileSync('python3', ['-I', '-c', `import sys,json;sys.path.insert(0,'tools/integrity');import construction_pricing as C\nprint(json.dumps(${code}))`], { encoding: 'utf8' }));
const report = readFileSync('Development/Audits/RF05-RF07-CONSTRUCTION-PRICING-2026-12-10.md', 'utf8');
const f22h = readFileSync('Mechanics/Crafting-and-Construction/F22H-Construction-Materials-and-Equipment.md', 'utf8');
const reg = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const row = (id) => reg.split('\n').find((l) => l.startsWith(`| ${id} |`));
const forms = JSON.parse(readFileSync('Mechanics/Crafting-and-Construction/CONSTRUCTION-MATERIALS-FAMILIES.proposed.json', 'utf8')).forms;

test('the decision table in the report equals the tool output', () => {
  const fresh = execFileSync('python3', ['-I', 'tools/integrity/construction_pricing.py', '--table'], { encoding: 'utf8' }).trimEnd();
  assert.ok(report.includes(fresh));
  assert.equal(fresh.split('\n').filter((l) => /^\| MAT-/.test(l)).length, 17);
  assert.match(fresh, /Item \| Material \| Unit or lot \| Existing reference authority \| Recommended DZ BVU per unit \| Recommended Core dollar reference per unit \| Derivation \| Dependencies \| Mechanical consequence/);
});

test('wire and angle are applied by catalogue authority at K=4; the settlement factor applies once; one rounding', () => {
  assert.equal(py('C.validate()').errors.length, 0);
  assert.equal(py('str(C.reference_bvu("MAT-095")[0])'), '1');
  assert.equal(py('str(C.reference_bvu("MAT-102")[0])'), '3.9875');
  assert.equal(Number(forms.find((f) => f.id === 'MAT-102').dzBVUPerTradeUnit), 3.99);
  // DZ-SET-001 materials factor 85, DZ-SET-002 115
  assert.equal(py('C.price("MAT-095",100,"DZ-SET-001")').final, '85');
  assert.equal(py('C.price("MAT-095",100,"DZ-SET-002")').final, '115');
  assert.equal(py('C.price("MAT-102",100,"DZ-SET-001")').exact, '338.9375');
  assert.equal(py('C.price("MAT-102",100,"DZ-SET-001")').final, '339');
  assert.equal(py('C.price("MAT-102",100,"DZ-SET-002")').final, '458.5');
  assert.equal(py('C.price("MAT-095",100,"DZ-SET-001")').authorityApplied, true);
});

test('lots: whole packages are paid in full; units convert exactly; approved labor valuations retain exact precision', () => {
  assert.equal(py('C.whole_packages(45,40)'), 2);
  assert.equal(py('C.whole_packages(40,40)'), 1);
  assert.equal(py('C.price("MAT-100",45,"DZ-SET-001","bulk")').tradeUnitsPaid, '80');
  assert.equal(py('C.price("MAT-095",30,"DZ-SET-001","small")').tradeUnitsPaid, '50');
  const p = py('C.price("MAT-086",36,"DZ-SET-001")');
  assert.equal(p.authorityApplied, true); assert.equal(p.status, 'applied');
  assert.equal(py('str(C.reference_bvu("MAT-088")[0])'), '1.875');
  assert.equal(py('str(C.reference_bvu("MAT-094")[0])'), '0.1875');
  assert.equal(py('str(C.reference_bvu("MAT-098")[0])'), '1.875');
  assert.equal(Number(py('C.price("MAT-088",100,"DZ-SET-001")').exact), 159.375);
  assert.equal(py('C.reference_bvu("MAT-092")[2]'), true);
  assert.equal(py('str(C.reference_bvu("MAT-092")[0])'), '0.625');
  assert.equal(py('C.price("MAT-092",7,"DZ-SET-001")').tradeUnitsPaid, '12');
  assert.equal(py('C.price("MAT-092",1,"DZ-SET-001","small")').tradeUnitsPaid, '6');
  assert.equal(py('C.price("MAT-092",100,"DZ-SET-001","bulk")').tradeUnitsPaid, '102');
  assert.equal(py('C.price("MAT-092",103,"DZ-SET-001","bulk")').tradeUnitsPaid, '204');
  assert.equal(Number(py('C.price("MAT-092",7,"DZ-SET-001")').exact), 6.375);
  assert.equal(py('C.core_estimate("MAT-092",7)').status, 'GM quote required');
  assert.equal(py('C.core_estimate("MAT-092",7)').exactCents, null);
  assert.equal(py('C.core_estimate("MAT-092",7,100)').exactCents, '1200');
  assert.equal(py('C.core_estimate("MAT-093",1)').status, 'derived reference');
  assert.equal(Number(p.exact), 68.85);
});

test('merchant or GM quoted items carry the quote with no factor and no reference is invented', () => {
  assert.equal(py('C.merchant_quote("3.1",4)').final, '12.5');
  assert.match(py('C.merchant_quote("3.1",4)').basis, /no factor/);
  assert.equal(py('C.core_reference_cents("MAT-086")'), null);
  assert.equal(py('C.core_reference_cents("MAT-100")'), null);
  assert.equal(Math.round(py('float(C.core_reference_cents("MAT-102"))')), 1211);
  assert.equal(Math.round(py('float(C.core_reference_cents("MAT-098"))')), 2132);
});

test('register and rule text: RF-05 closed, RF-07 open with the decision table, F22H section 9', () => {
  assert.match(row('RF-05'), /\| Closed \(RF05, 2026-12-10\) \|$/);
  assert.match(row('RF-07'), /RF05-RF07-CONSTRUCTION-PRICING-2026-12-10\.md/);
  assert.match(row('RF-07'), /\| Nonblocking, deferred \|$/);
  assert.match(f22h, /## 9\. Pricing completion/);
  assert.match(f22h, /pricing class \*\*materials\*\*/);
  assert.match(report, /RF-05 closed/);
});
