import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const m = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/wage_mapping_review.py'], { encoding: 'utf8' }));
const v = JSON.parse(execFileSync('python3', ['-I', 'tools/integrity/property_valuation.py'], { encoding: 'utf8' }));
const doc = readFileSync('Rules/World-Systems/F22G-Property-Valuation-and-Rental-Reference.md', 'utf8');
const f18a = readFileSync('Mechanics/Equipment-and-Economy/F18A-Lifestyle-and-Income-Calibration.md', 'utf8');
const f18c = readFileSync('Rules/World-Systems/F18C-Signal-Lost-Market-Procedure.md', 'utf8');
const reg = readFileSync('Development/Audits/CONSOLIDATED-DECISION-REGISTER-2026-12-08.md', 'utf8');
const rf = readFileSync('Development/Audits/REMAINING-FINDINGS-REGISTER-2026-12-08.md', 'utf8');
const sec = doc.split('## 9.')[1];

// independent expectations, written without the tools: [band, monthly income, mapped daily wage]
const EXPECT = { 1: ['Entry', 2200, 101.38], 2: ['Entry', 2600, 119.82], 3: ['Skilled', 3750, 172.81], 4: ['Experienced', 5750, 264.98], 5: ['Senior', 9000, 414.75] };
const BANDS = { Entry: [2200, 3000], Skilled: [3000, 4500], Experienced: [4500, 7000], Senior: [7000, 11000] };

test('F18A bands are read from the canonical file and the monthly figures follow the stated rule', () => {
  for (const [name, [lo, hi]] of Object.entries(BANDS)) assert.ok(f18a.includes(`| **${name}** | $${lo.toLocaleString('en-US')} – $${hi.toLocaleString('en-US')} |`), name);
  for (const [lvl, [band, monthly]] of Object.entries(EXPECT)) {
    const r = m.table[lvl - 1];
    const [lo, hi] = BANDS[band];
    assert.equal(r.band, band);
    assert.equal(Number(r.monthly), monthly);
    assert.equal(r.ruleReproducesMonthly, true);
    assert.equal(Number(lvl) === 1 ? lo : (lo + hi) / 2, monthly);
  }
});

test('every mapped wage is reproduced exactly from monthly income and the 21.7 divisor', () => {
  assert.equal(m.formulaUnchanged, 'daily wage = F18A monthly take-home income / 21.7 working days');
  for (const [lvl, [, monthly, wage]] of Object.entries(EXPECT)) {
    const r = m.table[lvl - 1];
    assert.equal(r.divisor, '21.7');
    assert.equal(Number(r.mappedWage), wage);
    assert.equal(Math.round(monthly / 21.7 * 100) / 100, wage);
    assert.equal(Math.abs(Number(r.difference)) < 0.005, true);
    assert.equal(Math.abs(Number(r.calculatedUnrounded) - monthly / 21.7) < 0.00006, true);
    assert.equal(v.wagesPerDay.Core[lvl], r.mappedWage);
    assert.ok(sec.includes(`| ${lvl} | ${r.band} ${r.bandRange} | $${monthly.toLocaleString('en-US')} (${r.rule}) | 21.7 | ${r.calculatedUnrounded} | ${r.mappedWage} |`), lvl);
  }
  assert.equal(m.level1And2ShareBand, true);
  assert.equal(m.level2MinusLevel1, '18.44');
  assert.equal(m.level2OverLevel1Percent, '18.2');
});

test('rounding is cents, halves up (F22G 9a, 2026-12-09) and does not affect any value', () => {
  assert.equal(m.roundingConventionStatedInSource, true);
  assert.match(m.roundingModeInTool, /ROUND_HALF_UP/);
  assert.equal(m.anyHalfCentBoundary, false);
  assert.equal(m.bothRoundingModesAgree, true);
  assert.match(sec, /section 9a \(2026-12-09\) adopts cents, halves up/);
  assert.ok(!/round/i.test(f18a.split('## 2.')[1].split('## 3.')[0]));
});

test('the working-day comparison is verified independently and no construction value changes', () => {
  assert.equal(Math.round(21.7 * 12 * 10) / 10, 260.4);
  assert.equal(Number((266 / 12).toFixed(4)), 22.1667);
  assert.equal(Number((266 - 260.4).toFixed(1)), 5.6);
  assert.equal((365 * 6 / 7 * 0.85).toFixed(2), m.dayBasis.usableDaysUnrounded);
  assert.equal(m.dayBasis.differenceDays, '5.6');
  assert.equal(m.dayBasis.differencePercent, '2.15');
  assert.equal(m.dayBasis.level3AnnualAtDivisorDays, '45000');
  assert.equal(m.dayBasis.level3AnnualAtUsableDays, '45967');
  // construction labor cost uses hours / 8 x daily wage, with no day count: the Core family house stays 22,024 and the rent 3,193
  assert.equal(Math.round(820 / 8 * 214.87), 22024);
  assert.equal(m.familyHouseCoreCostRent, '991');
  assert.deepEqual(m.blendedCore, { 1: '110.60', 2: '113.37', 3: '127.77', 4: '160.14', 5: '214.87' });
  assert.match(sec, /260 ÷ 12 = 21\.67/);
  assert.match(sec, /Neither divisor is replaced/);
});

test('source facts for the competency-level and Signal Lost questions hold in the canonical text', () => {
  assert.match(f18a, /Use the row that matches the occupation, experience and place, not the occupation title alone/);
  assert.match(f18a, /\*\*Entry\*\* \| \$2,200 – \$3,000 \| Apprentice, trainee, junior staff, part-time or gig work/);
  assert.match(f18c, /Prices, funds, wages and purchases stay in dollars \(cents\) as in F18/);
  assert.match(f18a, /\*\*Signal Lost and Dead Zone\.\*\* There is no automatic grant and no fixed lifestyle cost\. For Signal Lost the daily reference wage table of F22G 9a applies in nominal dollars \(the GM's recorded wage overrides it\), and prices use the market states and price factors in/);
  assert.match(f18a, /Multiply the lifestyle costs and the income ladder by one local factor the GM sets once for the campaign/);
  assert.ok(!/\b21\.7\b/.test(f18a));
  assert.match(sec, /No canonical rule authorizes converting an occupational band into the wage of a competency level/);
  assert.match(sec, /No source sets Signal Lost wages independently of Core/);
  assert.match(sec, /It is a \*\*provisional wage reference\*\*, not a validated occupational or competency-based compensation system/);
});

test('DR-12 and RF-62 to RF-68 are recorded with their classes; RF-58 stays blocking', () => {
  assert.match(reg, /DR-12[^\n]*Author decision: approved provisionally 2026-12-09, Option B[^\n]*not validated, fully reconciled or publication-ready/);
  const B = /Closed \(RF-62, 2026-12-09\) \|$/, SB = /Closed \(RF-64, 2026-12-09\) \|$/, N = /Nonblocking, deferred \|$/;
  const M2 = /Closed \(M2, 2026-12-10\) \|$/;
  const cls = { 62: B, 63: N, 64: SB, 65: M2, 66: N, 67: M2, 68: N };
  for (const [n, re] of Object.entries(cls)) {
    const row = rf.split('\n').find((l) => l.startsWith(`| RF-${n} |`));
    assert.ok(row, n);
    assert.match(row, re);
    assert.match(row, /unresolved for final publication review/);
  }
  assert.match(rf.split('\n').find((l) => l.startsWith('| RF-58 |')), /Closed \(D5, 2026-12-09\) \|$/);
});
