# F13 — Damage, Injuries and Recovery

Fictional game mechanics only, not medical advice. Canonical DESIGN-NOTES Section3 derived stats and Section4.2–4.3; F11 clock, F12 harm, F14 stress. Preserve approved numerical defaults.

## Health and injury
Hmax=max(1,floor((effective STR+effective CON)/10)) for living characters. Integer current HP 0..Hmax. Max changes clamp current down, never refill. F12 supplies post-protection harm. Severity based on post-protection harm before current-HP clamp (excess may inform severity): 0 none, 1 minor, 2–3 moderate, 4–6 severe, 7+ critical. This interpretation reconciles the earlier excess-harm rule with severity independent of current HP; record both penetrating harm and actual pool decrement. GM may escalate for documented fictional circumstances. Minor no automatic penalty; moderate -10, severe -20, critical -30 or infeasible for directly affected tasks. Apply highest relevant injury penalty once; no duplicate effective-attribute impairment. Illness, exposure and fatigue retain distinct causes and records; F19/F20 own exposure and deprivation triggers, no arbitrary injury rolls.

## Zero HP and deterioration
Zero HP incapacitates, not automatic death. Severe/critical injury or established ongoing life-threatening condition makes character unstable; otherwise stable incapacitated. Three abstract deterioration boxes by default; F28B sets four for Forgiving or two for Unforgiving. Mark one at the end of each subsequent unresolved unstable round, not the initial depletion round. At the configured limit resolve the chosen F07A mortality alternative, or death under Standard mortality. Stabilization follows the single procedure in "Saving a fallen teammate" below (the authoritative statement; GM-02 and GM-03 only point to it). New actual harm can reopen instability; retain boxes until definitive care resolves episode. Campaign-agreed less lethal variant selected before play. No real medical timetable implied.


## Saving a fallen teammate (existing stabilization rules)
*Authoritative stabilization procedure.* Other documents point here and do not restate it.

When a character reaches zero HP, mark them incapacitated and determine whether they are stable or unstable using the injury and ongoing-threat criteria above. A teammate with applicable medical training (an appropriate Medicine check) and suitable available supplies may spend their **main action** attempting stabilization. Use the existing D100 Medicine resolution: success stabilizes; ordinary failure consumes the action and resources without stabilizing; critical failure also adds one deterioration box. Another eligible teammate may attempt care on a later turn if the patient remains alive and the circumstances permit. Other teammates can protect the patient, bring supplies or facilitate withdrawal through normal actions; these do not automatically stabilize the patient. Stabilization halts deterioration but does not restore HP, consciousness, or combat readiness. Routine and impossible attempts follow the shared dice rules. Do not add a rescue roll, bonus, free action or new die. Track the unstable round and deterioration boxes as usual.

## Falls and environmental harm (D20 conversion)

Falls use the **same single D20 harm roll** as other environmental hazards: D20 faces 1–5 = base 1, 6–10 = 2, 11–15 = 3, 16–20 = 4; add Low +0, Moderate +1, High +2 or Extreme +3. There is no success-degree bonus on environmental harm. Apply protection only if fictionally applicable; ordinary worn combat armor does not automatically mitigate impact from a fall. Classify injury using the resulting harm bands above.

For a simple reference: under 2 m generally no harm unless a hazardous landing is established; 2–4 m Moderate; 4–8 m High; 8–12 m Extreme; 12–20 m Extreme with **+2 situational harm**. These are game abstractions, not real-world fall-survival predictions. Aware characters with a feasible means to affect the landing may attempt one ordinary D100 Athletics check; success reduces severity by one profile band (Extreme to High, High to Moderate, Moderate to Low); failure leaves the hazard unchanged. Soft landing surfaces or genuine fall protection may mitigate or prevent harm as the fiction establishes. Do not stack the same mitigation twice.

**Exact fall bands (2026-12-06 boundary reconciliation; no harm values changed).** Measure the vertical drop in metres; metres govern and the feet column is a reference only. Every distance falls in exactly one row. A band includes its lower distance and excludes its upper distance, except the 12–20 m band, which includes 20 m (the ruling below applies only to drops of **more than** 20 m).

| Vertical drop | Approx. feet | Harm profile | Situational harm |
|---|---|---|---|
| 0 m up to but not including 2 m | 0–6.6 ft | None unless a hazardous landing is established | None |
| 2 m up to but not including 4 m | 6.6–13 ft | Moderate | None |
| 4 m up to but not including 8 m | 13–26 ft | High | None |
| 8 m up to but not including 12 m | 26–39 ft | Extreme | None |
| 12 m up to and including 20 m | 39–66 ft | Extreme | +2 situational harm |
| More than 20 m | Over 66 ft | Exceptional-fall ruling below | See ruling |

Examples: exactly 4 m is High; exactly 8 m is Extreme; exactly 12 m is Extreme with +2; exactly 20 m is Extreme with +2; 20.1 m uses the exceptional-fall ruling; 1.9 m is under the 2 m threshold.

For a fall over 20 m, resolve the fictional circumstances before rolling. If there is no credible mitigating circumstance, treat it as a life-threatening event causing zero HP and instability under the existing deterioration rules, **not automatic death**. If substantial mitigation is established, use the Extreme D20 profile and existing situational adjustments instead. This is an exceptional hazard ruling, not a general override of the D20 harm procedure.

## Poison, toxins, and illness (D100 resistance; D20 harm)

Define an exposure by its route, onset, potency (Low/Moderate/High/Extreme), duration or number of intervals, and available treatment. Give meaningful warning or discovery opportunities when fictionally plausible. At each consequential interval, make **one D100 CON resistance check** using the ordinary attribute-check procedure. On strong or better success, no harm; on standard success, take half of the **single D20 environmental harm result** rounded down; on failure, take the full result. A critical failure can establish a serious fictional complication but does **not** automatically add an extra damage interval. No extra dice or separate resistance ladder.

Use the D20 base and profile adjustments above, with **no degree bonus**; armor applies only if it genuinely protects against the specific exposure. A toxin may instead cause a defined functional condition or noninjurious stamina effect, not both by default. The GM sets intervals and duration according to the fictional exposure; do not add automatic daily damage or a universal poison counter. A qualified Medicine check with suitable supplies may stop or reduce further effects when treatment is feasible; success does not automatically restore lost HP. Extreme or explicitly life-threatening exposure at zero HP causes instability under the ordinary rules. Persistent illness uses the existing condition, reassessment and recovery framework rather than an independent injury system.

*Optional:* F13A (proposed) lists lingering injuries and how they clear; F20A (approved twelve-profile catalogue; unreviewed granular values remain proposed) lists illnesses that use the poison and illness procedure.

## Recovery
R=floor((2 effective CON+effective WIL)/3). Stable eligible rest per24h restores1 HP if R<60, otherwise2. One qualified care assessment per24h can add1 on strong or better with adequate resources; ordinary success/failure no bonus; critical failure declared fictional setback, not automatic harm. Max3 per interval, clamp Hmax. No recovery while unstable/deteriorating. No duplicate helpers or assessments. Minimum eligible rest intervals for reassessment: minor1, moderate3, severe7, critical14 days; not automatic clearance. **Ending an injury penalty (author decision A-7):** an injury penalty ends only when **both** conditions hold: (1) current HP has returned to maximum, and (2) the minimum eligible rest period for that injury's severity has elapsed. Neither alone ends it; HP at maximum before the rest period elapses leaves the penalty in place, and a completed rest period with HP below maximum does the same. Persistent conditions that reassessment finds unresolved continue to apply their own effects. This adds no recovery rate: HP recovery and the rest period run together (a critical injury needs 14 eligible days regardless of how quickly HP returns). Persistent conditions require appropriate reassessment and may last longer. Track eligible intervals separately from calendar elapsed; interruptions do not grant unearned rest. F11 governs time and resources.

## Stamina and fatigue
Smax=floor((effective CON+effective WIL)/2). Quiet eligible rest restores max(1,floor(Smax/4)) per hour capped at Smax; adequate eight-hour sleep restores remaining stamina if eligible, instead of hourly recovery for same interval. Zero stamina blocks strenuous actions, no automatic HP loss. F19/F20 own exertion and deprivation costs. Stress is separate F14 pool; no duplicate impairment penalties.

## Modes and records
Standard HP and most consequential unresolved condition; Advanced individual injury IDs, cause, severity, affected functions, stability, boxes, care and eligible rest; Simulation adds provider capacity, supplies and time ledger. Same outcome rules. Record consciousness separately. Care availability varies by actual setting conditions, not era label. Injury record fields: ID, character, source event, penetrating harm, actual HP decrement, severity, affected tasks, stability, deterioration episode, care assessment ID, eligible rest, reassessment and resolution. No automatic recovery from a change of mode or transition.

## Analytical validation and dependencies
Boundary tests cover HP3/8/16/20, severity thresholds, deterioration, stabilization and retained boxes, recovery caps, stamina and sleep. Low HP can reach zero from a single abstract harm event; severity is not reduced merely by low remaining HP. F36 must test mortality pacing, care access, participation during recovery and rest availability. F17 equipment, F19/F20 environment and F14 psychology remain separate. No source numerical changes or real clinical claims.

## Optional less-lethal table (approved 2026-12-01; playtest required)
At Session Zero, a table may choose a less-lethal campaign (the Gentle and No death variants in F07A section 3.1, approved as optional rules on 2026-12-01) and record it alongside the F28B lethality dial. Favor feasible noninjurious objectives, restraint, surrender and withdrawal under F12; genuinely noninjurious effects use stamina, not HP. For mortality alternatives use F07A's optional Gentle or No death choices only by explicit table agreement; these alternatives were approved on 2026-12-01 and remain subject to playtest. The F28B dial governs instability settings, and the chosen F07A alternative governs the outcome where enabled. Neither intent nor a label converts a harmful act into safe harm. Default F13 harm, recovery and mortality remain unchanged.

**Judgment-call register:** (P) Cross-reference and explicit agreement procedure only; no new mechanic or number. **Acceptance:** `tests/block3-reference.test.mjs` checks the owner pointers. Not playtested; F36 must test whether the variant supports the agreed tone without removing meaningful consequences.
