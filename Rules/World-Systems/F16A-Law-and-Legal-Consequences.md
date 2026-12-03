# F16A — Law and Legal Consequences

Fictional tabletop reference. Companion to F16 (authority and standing), F18 (obligations and fines), F23 (factions), F15 (evidence) and F11 (clock). **Status: six-step fictional legal procedure and era adaptation owner-approved (Block 4, decision 7); granular numeric subproposals not expressly reviewed remain proposed; playtest required.** F16 covers *authority* (who may do or order what). It has no answer to "what happens when a character breaks a rule or is accused of it". This file gives a generic, fictional procedure. It describes no real law, court or statute and gives no legal guidance.

It adds no die or track. Consequences use F16 standing, F23 clocks and F18 obligations. **Marking.** *(P)* marks a new number or judgment call; section 8 lists them.

## 1. Principles

- **The law is a setting, not a referee.** The GM sets who enforces what, where, and how reliably. The procedure here tells the table how a consequence arises and grows; it does not decide what is right.
- **Consequences follow evidence.** Nobody is arrested for an act no one saw and nothing recorded (F15). Evidence, witnesses and a motivated enforcer are all needed.
- **Never a dead end.** Arrest, fines and rumors create stories, never end the game. Characters can always negotiate, flee, appeal, make a deal or take the consequence.
- **Player control.** Players decide what their characters do. The law reacts to the act.

## 2. Three questions

After an act that might break a rule, ask in order:

1. **Is there an enforcer who cares?** Police, a guard, a faction with authority (F23), a landlord, a community council. If no enforcer has jurisdiction or interest, no formal consequence follows; reputation and F16 standing may still move.
2. **Is there evidence?** A witness, a camera, a record, a trace (F15, F15A, F15B). Without any, the act is suspicion only.
3. **How serious is it?** Use the severity scale below.

## 3. Severity *(P)*

| Severity | What it covers (generic) | Typical formal response |
|---|---|---|
| **Minor** | Trespass, a small damage, a petty breach, a noise or permit violation | Warning, fine, an order to leave |
| **Serious** | Breaking and entering, theft, assault, serious fraud, endangering others | Detention, charges, a larger fine, a ban from a place or trade |
| **Grave** | Armed violence, abduction, killing, major sabotage, treason against a community | Arrest, trial or exile, loss of freedom or standing for a long time |

The GM may raise or lower severity by one step for context (self-defense, necessity, provocation, harm done to a vulnerable person). Severity describes the offence, not the character.

## 4. The ladder *(P)*

When an enforcer with evidence acts, ordinarily move one step at a time. The GM chooses the applicable step from severity and the enforcer's stance; the existing Signal Lost exception permits skipped or delayed steps where institutions are disrupted. No automatic escalation.

| Step | What happens | Standing and time |
|---|---|---|
| **1. Notice** | The enforcer is aware and records it | Standing with that enforcer toward the character: −1 |
| **2. Contact** | A warning, a question, a summons | −1 more if the character is uncooperative or evasive |
| **3. Penalty** | A fine, confiscation or a restriction | A fine as an F18 obligation; confiscation per F17 custody |
| **4. Detention** | The character is held, questioned or bailed | Hours to days of F11 time; evidence of any other crime may surface |
| **5. Charge or judgment** | Formal accusation, hearing, community judgment | An F23 clock (4 segments, minor; 6, significant; 8, major) tracks the process |
| **6. Sanction** | A sentence, exile, forfeiture or banishment | A major standing change (−3) and any F10 or F24 consequences |

Each step is an event that changes F16 standing by the usual ±1, ±2 or ±3 only once. A character is not automatically pushed up the ladder: a good defense, a settlement or a change of circumstances can end it at any step.

**Which steps apply:**

| Severity | Typical highest step reached with solid evidence |
|---|---|
| Minor | 3 (penalty) |
| Serious | 5 (charge or judgment) |
| Grave | 6 (sanction) |

## 5. Defense and resolution

Uncertain steps use existing checks; routine ones need none.

| Move | Check |
|---|---|
| **Talk it down** (warning, summons) | Persuasion or Deception (F16), against the enforcer's standing and evidence |
| **Show it is lawful or justified** | Research (for the rules) or Leadership (for authority), opposed or standard |
| **Hold a hearing** | One opposed check per consequential session, advocate's skill (Persuasion) against the accuser's; extended task (R02) if the hearing is long |
| **Pay or settle** | F18; a payment moves standing by +1 at most |
| **Escape** | F12 chase, F15A, or a hidden route; escaping creates new offences |
| **Clear a record** | F23 clock; evidence, a witness or an appeal |

A **lawyer, advocate or legal adviser** is an ally or hireling (F23A). They add the R02 helper bonus (+5) to advocacy checks and know the setting's procedures.

## 6. Era and setting

| Setting | How law behaves |
|---|---|
| **Core (Blackbox Protocol, 2026)** | Formal institutions work: police, courts, fines, licensing. The ladder runs as written. Enforcement is slow but reliable. |
| **Signal Lost** | Institutions are strained or inconsistent. Steps may be skipped or delayed; local authorities and communities improvise. The clock for charge and judgment runs slower or never. |
| **Dead Zone** | There is usually no state. Law is the rules of a settlement or faction (F23) and the ladder is its internal process; consequences are community responses (restitution, work, exile). |

## 7. Table safety

Questions of justice, punishment and policing can be sensitive. Session Zero (CANON-AND-SESSION-ZERO) asks the table what to avoid. Detention and violence by enforcers can be abstracted or handled off-screen, and no scene needs to depict harm to a captive. Nothing here is legal or real-world advice.

## 8. Judgment-call register

1. Three severity levels and the GM's one-step adjustment.
2. The six-step ladder, with standing effects (−1 per notice or uncooperative contact, −3 at sanction) and clocks (4, 6, 8) from F23.
3. Typical highest step by severity (3, 5, 6).
4. Defense checks and the lawyer's R02 helper bonus.
5. Era behavior (Core strict, Signal Lost inconsistent, Dead Zone local).

## 9. Acceptance

`tests/block1-nice-reference.test.mjs` checks the ladder's six steps, the standing bounds after consecutive events (clamped to −10 and +10) and the clock sizes. Not playtested; F36 must test whether legal consequences are interesting rather than punishing.
